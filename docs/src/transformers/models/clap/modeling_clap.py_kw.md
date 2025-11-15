# Keywords: modeling_clap.py

**File**: `src/transformers/models/clap/modeling_clap.py`
**Keywords extracted**: 408

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_clap.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dCrossAttentions, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import app...

[View in documentation](modeling_clap.py_docs.md)

### `AlignTextAttention`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextAttention with Align->Clap class ClapTextAttention(nn.Modul...

[View in documentation](modeling_clap.py_docs.md)

### `AlignTextEncoder`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextEncoder with Align->Clap class ClapTextEncoder(nn.Module)...

[View in documentation](modeling_clap.py_docs.md)

### `AlignTextLayer`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextLayer with Align->Clap class ClapTextLayer(GradientChec...

[View in documentation](modeling_clap.py_docs.md)

### `AlignTextSelfAttention`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextSelfAttention with Align->Clap class ClapTextSelfAttention(nn.M...

[View in documentation](modeling_clap.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoFeatureExtractor, ClapModel          >>> model = ClapModel.from_pr...

[View in documentation](modeling_clap.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...load_dataset         >>> from transformers import AutoProcessor, ClapAudioModel          >>> dataset = load_datas...

[View in documentation](modeling_clap.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...import torch         >>> from transformers import AutoTokenizer, ClapModel          >>> model = ClapModel.from_pr...

[View in documentation](modeling_clap.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     BaseModelOut...

[View in documentation](modeling_clap.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 10

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_clap.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 2

Context: ...eModelOutput,     BaseModelOutputWithPooling,     BaseModelOutputWithPoolingAndCrossAttentions, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_clap.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class ClapTextIntermediate(nn.Module):     def __...

[View in documentation](modeling_clap.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput class ClapTextOutput(nn.Module):     def __init__...

[View in documentation](modeling_clap.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler class ClapTextPooler(nn.Module):     def __init__...

[View in documentation](modeling_clap.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput class ClapTextSelfOutput(nn.Module):     def __in...

[View in documentation](modeling_clap.py_docs.md)

### `BoolTensor`

Occurrences: 3

Context: ...Tensor] = None,         is_longer: Optional[torch.BoolTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_clap.py_docs.md)

### `CLAP`

Occurrences: 8

Context: ...s and # limitations under the License. """PyTorch CLAP model."""  import collections import math from co...

[View in documentation](modeling_clap.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...llections import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudio`

Occurrences: 9

Context: ...taclass @auto_docstring(     custom_intro="""     ClapAudio model output to mimic the output of the original ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioAFFBlock`

Occurrences: 2

Context: ...bed639/src/open_clip/feature_fusion.py#L133 class ClapAudioAFFBlock(nn.Module):     r"""     ATTENTIONAL FEATURE FUSI...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioAttention`

Occurrences: 2

Context: ...ing_swin.SwinAttention with Swin->ClapAudio class ClapAudioAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioConfig`

Occurrences: 10

Context: ...ogging, torch_int from .configuration_clap import ClapAudioConfig, ClapConfig, ClapTextConfig   logger = logging.ge...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioEncoder`

Occurrences: 2

Context: ...ut_feature)          return input_feature   class ClapAudioEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioIntermediate`

Occurrences: 2

Context: ..._swin.SwinIntermediate with Swin->ClapAudio class ClapAudioIntermediate(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioLayer`

Occurrences: 2

Context: ...SwinDropPath->ClapDropPath, Swin->ClapAudio class ClapAudioLayer(nn.Module):     def __init__(self, config, dim, i...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioModel`

Occurrences: 10

Context: ...ng the projection layer to the pooled output of [`ClapAudioModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioModelOutput`

Occurrences: 4

Context: ...t of the original implementation.     """ ) class ClapAudioModelOutput(ModelOutput):     r"""     audio_embeds (`torch.F...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioModelWithProjection`

Occurrences: 4

Context: ...uts.attentions,         )   @auto_docstring class ClapAudioModelWithProjection(ClapPreTrainedModel):     config: ClapAudioConfig...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioOutput`

Occurrences: 2

Context: ...deling_swin.SwinOutput with Swin->ClapAudio class ClapAudioOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioPatchEmbed`

Occurrences: 2

Context: ...fused_layer_output)         return output   class ClapAudioPatchEmbed(nn.Module):     """     This module converts the ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioPatchMerging`

Occurrences: 2

Context: ..._swin.SwinPatchMerging with Swin->ClapAudio class ClapAudioPatchMerging(nn.Module):     """     Patch Merging Layer.     ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioSelfAttention`

Occurrences: 3

Context: ...swin.SwinSelfAttention with Swin->ClapAudio class ClapAudioSelfAttention(nn.Module):     def __init__(self, config, dim, n...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioSelfOutput`

Occurrences: 2

Context: ...ng_swin.SwinSelfOutput with Swin->ClapAudio class ClapAudioSelfOutput(nn.Module):     def __init__(self, config, dim): ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapAudioStage`

Occurrences: 2

Context: ...odeling_swin.SwinStage with Swin->ClapAudio class ClapAudioStage(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_clap.py_docs.md)

### `ClapConfig`

Occurrences: 4

Context: ... from .configuration_clap import ClapAudioConfig, ClapConfig, ClapTextConfig   logger = logging.get_logger(__n...

[View in documentation](modeling_clap.py_docs.md)

### `ClapDropPath`

Occurrences: 3

Context: ...mers.models.swin.modeling_swin.SwinDropPath class ClapDropPath(nn.Module):     """     Drop paths (Stochastic De...

[View in documentation](modeling_clap.py_docs.md)

### `ClapFeatureExtractor`

Occurrences: 1

Context: ...the spectrogram. For more details, refer to the [`ClapFeatureExtractor`].         """         _, _, time_length, freq_le...

[View in documentation](modeling_clap.py_docs.md)

### `ClapModel`

Occurrences: 9

Context: ...td=factor * 0.02)         elif isinstance(module, ClapModel):             init.constant_(module.logit_scale_a...

[View in documentation](modeling_clap.py_docs.md)

### `ClapOutput`

Occurrences: 3

Context: ... vision->audio, Vision->Audio, image->audio class ClapOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_clap.py_docs.md)

### `ClapPreTrainedModel`

Occurrences: 7

Context: ...     return pooled_output   @auto_docstring class ClapPreTrainedModel(PreTrainedModel):     config: ClapConfig     base...

[View in documentation](modeling_clap.py_docs.md)

### `ClapProcessor`

Occurrences: 2

Context: ...transformers import ClapAudioModelWithProjection, ClapProcessor          >>> model = ClapAudioModelWithProjection...

[View in documentation](modeling_clap.py_docs.md)

### `ClapProjectionLayer`

Occurrences: 5

Context: ...attentions=all_self_attentions,         )   class ClapProjectionLayer(nn.Module):     def __init__(self, config: Union[...

[View in documentation](modeling_clap.py_docs.md)

### `ClapText`

Occurrences: 1

Context: ....modeling_roberta.RobertaEmbeddings with Roberta->ClapText, persistent=False->persistent=True class ClapText...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextAttention`

Occurrences: 2

Context: ...g_align.AlignTextAttention with Align->Clap class ClapTextAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextConfig`

Occurrences: 7

Context: ...guration_clap import ClapAudioConfig, ClapConfig, ClapTextConfig   logger = logging.get_logger(__name__)   # Adapt...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextEmbeddings`

Occurrences: 3

Context: ...ClapText, persistent=False->persistent=True class ClapTextEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextEncoder`

Occurrences: 2

Context: ...ing_align.AlignTextEncoder with Align->Clap class ClapTextEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextIntermediate`

Occurrences: 2

Context: ....models.bert.modeling_bert.BertIntermediate class ClapTextIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextLayer`

Occurrences: 2

Context: ...eling_align.AlignTextLayer with Align->Clap class ClapTextLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextModel`

Occurrences: 7

Context: ...ng the projection layer to the pooled output of [`ClapTextModel`].     audio_embeds (`torch.FloatTensor` of shape...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextModelOutput`

Occurrences: 3

Context: ...ng_clip.CLIPTextModelOutput with CLIP->Clap class ClapTextModelOutput(ModelOutput):     r"""     text_embeds (`torch.Fl...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextModelWithProjection`

Occurrences: 4

Context: ...=audio_outputs,         )   @auto_docstring class ClapTextModelWithProjection(ClapPreTrainedModel):     config: ClapTextConfig ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextOutput`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertOutput class ClapTextOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextPooler`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertPooler class ClapTextPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextSelfAttention`

Occurrences: 2

Context: ...ign.AlignTextSelfAttention with Align->Clap class ClapTextSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_clap.py_docs.md)

### `ClapTextSelfOutput`

Occurrences: 2

Context: ...rs.models.bert.modeling_bert.BertSelfOutput class ClapTextSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_clap.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...        # work with diff dim tensors, not just 2D ConvNets         shape = (hidden_states.shape[0],) + (1,) ...

[View in documentation](modeling_clap.py_docs.md)

### `FloatTensor`

Occurrences: 42

Context: ...f a CNN.      Args:         hidden_states (`torch.FloatTensor` of shape (batch_size, time_length, classes_num))...

[View in documentation](modeling_clap.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_clap.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2023 The LAION-AI Team and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_clap.py_docs.md)

### `LayerNorm`

Occurrences: 17

Context: ...adding=padding,         )          self.norm = nn.LayerNorm(config.patch_embeds_hidden_size) if config.enable...

[View in documentation](modeling_clap.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_clap.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...hunking_to_forward, meshgrid from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non...

[View in documentation](modeling_clap.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...g         self.dim = dim         self.blocks = nn.ModuleList(             [                 ClapAudioLayer(   ...

[View in documentation](modeling_clap.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_clap.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch CLAP model."""  import collections import math fr...

[View in documentation](modeling_clap.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaEmbeddings with Roberta->ClapText, persistent=False->persist...

[View in documentation](modeling_clap.py_docs.md)

### `SwinAttention`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinAttention with Swin->ClapAudio class ClapAudioAttention(nn....

[View in documentation](modeling_clap.py_docs.md)

### `SwinDropPath`

Occurrences: 3

Context: ...apted from transformers.models.swin.modeling_swin.SwinDropPath class ClapDropPath(nn.Module):     """     Drop p...

[View in documentation](modeling_clap.py_docs.md)

### `SwinIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinIntermediate with Swin->ClapAudio class ClapAudioIntermediate(...

[View in documentation](modeling_clap.py_docs.md)

### `SwinLayer`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinLayer with SwinDropPath->ClapDropPath, Swin->ClapAudio ...

[View in documentation](modeling_clap.py_docs.md)

### `SwinOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinOutput with Swin->ClapAudio class ClapAudioOutput(nn.Mod...

[View in documentation](modeling_clap.py_docs.md)

### `SwinPatchMerging`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinPatchMerging with Swin->ClapAudio class ClapAudioPatchMerging(...

[View in documentation](modeling_clap.py_docs.md)

### `SwinSelfAttention`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinSelfAttention with Swin->ClapAudio class ClapAudioSelfAttention...

[View in documentation](modeling_clap.py_docs.md)

### `SwinSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinSelfOutput with Swin->ClapAudio class ClapAudioSelfOutput(nn...

[View in documentation](modeling_clap.py_docs.md)

### `SwinStage`

Occurrences: 1

Context: ...opied from transformers.models.swin.modeling_swin.SwinStage with Swin->ClapAudio class ClapAudioStage(Gradien...

[View in documentation](modeling_clap.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...g.text_config, ClapTextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_clap.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ... width != self.img_size[1]:                 raise ValueError(                     f"Input audio size ({height}...

[View in documentation](modeling_clap.py_docs.md)

### `__init__`

Occurrences: 54

Context: ...e `SwinDropPath` implementation.     """      def __init__(self, drop_prob=None):         super().__init__()...

[View in documentation](modeling_clap.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...eckpointing = False      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_clap.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...tialized with both `is_decoder` argument and     `add_cross_attention` set to `True`; an `encoder_hidden_states` is the...

[View in documentation](modeling_clap.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...dalities = "text"      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_clap.py_docs.md)

### `aff_block_r`

Occurrences: 1

Context: ...mbeds_hidden_size         downsize_ratio = config.aff_block_r         inter_channels = int(channels // downsize...

[View in documentation](modeling_clap.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...tures, (spec_width, freq_length), mode="bicubic", align_corners=True             )         if freq_length < spec_...

[View in documentation](modeling_clap.py_docs.md)

### `all_head_size`

Occurrences: 12

Context: ...ion_head_size = int(dim / num_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_clap.py_docs.md)

### `all_hidden_states`

Occurrences: 10

Context: ...embed(hidden_states, is_longer_list_idx)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_clap.py_docs.md)

### `all_reshaped_hidden_states`

Occurrences: 6

Context: ...es = () if output_hidden_states else None         all_reshaped_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_clap.py_docs.md)

### `all_self_attentions`

Occurrences: 8

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          inpu...

[View in documentation](modeling_clap.py_docs.md)

### `always_partition`

Occurrences: 6

Context: ...utput_attentions: Optional[bool] = False,         always_partition: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_clap.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...ONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward, meshgrid from ...utils import ModelOutput, auto_...

[View in documentation](modeling_clap.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...config.attention_probs_dropout_prob)         self.attention_dropout = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_clap.py_docs.md)

### `attention_head_size`

Occurrences: 8

Context: ...self.num_attention_heads = num_heads         self.attention_head_size = int(dim / num_heads)         self.all_head_size...

[View in documentation](modeling_clap.py_docs.md)

### `attention_input`

Occurrences: 3

Context: ...f forward(self, hidden_states, residual):         attention_input = hidden_states + residual          fused_layer_o...

[View in documentation](modeling_clap.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ates).view(hidden_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_clap.py_docs.md)

### `attention_mask`

Occurrences: 36

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_clap.py_docs.md)

### `attention_output`

Occurrences: 11

Context: ...tates, attention_mask, output_attentions)         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_clap.py_docs.md)

### `attention_outputs`

Occurrences: 3

Context: ...e=hidden_states_windows.device         )          attention_outputs = self.attention(hidden_states_windows, attn_mask...

[View in documentation](modeling_clap.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_clap.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...v_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         hidden_s...

[View in documentation](modeling_clap.py_docs.md)

### `attention_scores`

Occurrences: 12

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_clap.py_docs.md)

### `attention_windows`

Occurrences: 9

Context: ... attention_output = attention_outputs[0]          attention_windows = attention_output.view(-1, self.window_size, sel...

[View in documentation](modeling_clap.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ... self.window_size * self.window_size)             attn_mask = mask_windows.unsqueeze(1) - mask_windows.unsque...

[View in documentation](modeling_clap.py_docs.md)

### `attn_output`

Occurrences: 9

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_clap.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_clap.py_docs.md)

### `audio_batch_size`

Occurrences: 2

Context: ... logits_per_audio (`torch.FloatTensor` of shape `(audio_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_clap.py_docs.md)

### `audio_config`

Occurrences: 7

Context: ..."             )          if not isinstance(config.audio_config, ClapAudioConfig):             raise TypeError(  ...

[View in documentation](modeling_clap.py_docs.md)

### `audio_embeds`

Occurrences: 21

Context: ...s ClapAudioModelOutput(ModelOutput):     r"""     audio_embeds (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_clap.py_docs.md)

### `audio_encoder`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.audio_encoder = ClapAudioEncoder(config)         # Initialize w...

[View in documentation](modeling_clap.py_docs.md)

### `audio_features`

Occurrences: 6

Context: ...      the features.          Returns:             audio_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_clap.py_docs.md)

### `audio_loss`

Occurrences: 2

Context: ...s = contrastive_loss(logits_per_text)             audio_loss = contrastive_loss(logits_per_audio.t())         ...

[View in documentation](modeling_clap.py_docs.md)

### `audio_model`

Occurrences: 6

Context: ... = ClapProjectionLayer(text_config)          self.audio_model = ClapAudioModel(audio_config)         self.audio...

[View in documentation](modeling_clap.py_docs.md)

### `audio_model_output`

Occurrences: 4

Context: ...         The output of the [`ClapTextModel`].     audio_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_clap.py_docs.md)

### `audio_outputs`

Occurrences: 12

Context: ...t_audio_features(**inputs)         ```"""         audio_outputs: BaseModelOutputWithPooling = self.audio_model(  ...

[View in documentation](modeling_clap.py_docs.md)

### `audio_projection`

Occurrences: 5

Context: ...model = ClapAudioModel(audio_config)         self.audio_projection = ClapProjectionLayer(audio_config)          # In...

[View in documentation](modeling_clap.py_docs.md)

### `audio_sample`

Occurrences: 6

Context: ...-testing/ashraq-esc50-1-dog-example")         >>> audio_sample = dataset["train"]["audio"][0]["array"]          ...

[View in documentation](modeling_clap.py_docs.md)

### `auto_docstring`

Occurrences: 16

Context: ...rward, meshgrid from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwarg...

[View in documentation](modeling_clap.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: ClapConfig     base_model_prefix = "clap"     input_modalities = ["audio", "text"]...

[View in documentation](modeling_clap.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...self.gradient_checkpointing = False          self.batch_norm = nn.BatchNorm2d(config.num_mel_bins)         sel...

[View in documentation](modeling_clap.py_docs.md)

### `batch_size`

Occurrences: 62

Context: ...     hidden_states (`torch.FloatTensor` of shape (batch_size, time_length, classes_num)):             Input hi...

[View in documentation](modeling_clap.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 6

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modeling_clap.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 2

Context: ...gs.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(batch_size, seq_...

[View in documentation](modeling_clap.py_docs.md)

### `c_freq_bin`

Occurrences: 4

Context: ...hidden_state.shape         # group 2D CNN         c_freq_bin = n_frequencies // self.freq_ratio         last_h...

[View in documentation](modeling_clap.py_docs.md)

### `can_return_tuple`

Occurrences: 6

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs, logging, torch_...

[View in documentation](modeling_clap.py_docs.md)

### `caption_loss`

Occurrences: 2

Context: ...  loss = None         if return_loss:             caption_loss = contrastive_loss(logits_per_text)             a...

[View in documentation](modeling_clap.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_clap.py_docs.md)

### `channel_map`

Occurrences: 1

Context: ... (self.enable_fusion) and (config.fusion_type == "channel_map") else 1          self.proj = nn.Conv2d(         ...

[View in documentation](modeling_clap.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 5

Context: ..._size=0):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.shi...

[View in documentation](modeling_clap.py_docs.md)

### `classes_num`

Occurrences: 3

Context: ...h.FloatTensor` of shape (batch_size, time_length, classes_num)):             Input hidden states         ratio ...

[View in documentation](modeling_clap.py_docs.md)

### `collections`

Occurrences: 3

Context: ...er the License. """PyTorch CLAP model."""  import collections import math from collections.abc import Callable ...

[View in documentation](modeling_clap.py_docs.md)

### `collections.abc`

Occurrences: 2

Context: ...AP model."""  import collections import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_clap.py_docs.md)

### `configuration_clap`

Occurrences: 1

Context: ...ut_non_signature_kwargs, logging, torch_int from .configuration_clap import ClapAudioConfig, ClapConfig, ClapTextConfi...

[View in documentation](modeling_clap.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_clap.py_docs.md)

### `contrastive_loss`

Occurrences: 3

Context: ...n/gpu/2021/03/07/CLIP.html#CLIP-loss-function def contrastive_loss(logits: torch.Tensor) -> torch.Tensor:     labels...

[View in documentation](modeling_clap.py_docs.md)

### `coords_flatten`

Occurrences: 3

Context: ...rid([coords_h, coords_w], indexing="ij"))         coords_flatten = torch.flatten(coords, 1)         relative_coord...

[View in documentation](modeling_clap.py_docs.md)

### `coords_h`

Occurrences: 2

Context: ...on index for each token inside the window         coords_h = torch.arange(self.window_size[0])         coord...

[View in documentation](modeling_clap.py_docs.md)

### `coords_w`

Occurrences: 2

Context: ...rds_h = torch.arange(self.window_size[0])         coords_w = torch.arange(self.window_size[1])         coord...

[View in documentation](modeling_clap.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...emain padded.                 position_ids = self.create_position_ids_from_input_ids(                     input_ids, self.padding_idx,...

[View in documentation](modeling_clap.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds, self.padding_idx)          if inpu...

[View in documentation](modeling_clap.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...), device=logits.device)     return nn.functional.cross_entropy(logits, labels)   @dataclass @auto_docstring(    ...

[View in documentation](modeling_clap.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...logits, labels)   @dataclass @auto_docstring(     custom_intro="""     Base class for text model's outputs that ...

[View in documentation](modeling_clap.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_clap.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_clap.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...    Examples:          ```python         >>> from datasets import load_dataset         >>> from transformers...

[View in documentation](modeling_clap.py_docs.md)

### `downsize_ratio`

Occurrences: 2

Context: ...hannels = config.patch_embeds_hidden_size         downsize_ratio = config.aff_block_r         inter_channels = int...

[View in documentation](modeling_clap.py_docs.md)

### `drop_path`

Occurrences: 5

Context: ...heads, window_size=self.window_size)         self.drop_path = ClapDropPath(drop_path_rate) if drop_path_rate ...

[View in documentation](modeling_clap.py_docs.md)

### `drop_path_rate`

Occurrences: 7

Context: ..._(self, config, dim, input_resolution, num_heads, drop_path_rate=0.0, shift_size=0):         super().__init__()   ...

[View in documentation](modeling_clap.py_docs.md)

### `drop_prob`

Occurrences: 5

Context: ...` implementation.     """      def __init__(self, drop_prob=None):         super().__init__()         self.dr...

[View in documentation](modeling_clap.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...ied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_clap.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ention_mask(attention_mask, input_shape)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_clap.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_clap.py_docs.md)

### `enable_fusion`

Occurrences: 8

Context: ...latten = config.flatten_patch_embeds         self.enable_fusion = config.enable_fusion          padding = ((patch...

[View in documentation](modeling_clap.py_docs.md)

### `enable_patch_layer_norm`

Occurrences: 1

Context: ...erNorm(config.patch_embeds_hidden_size) if config.enable_patch_layer_norm else nn.Identity()         if self.enable_fusion:...

[View in documentation](modeling_clap.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ... and     `add_cross_attention` set to `True`; an `encoder_hidden_states` is then expected as an input to the forward pass...

[View in documentation](modeling_clap.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...   inputs_embeds=inputs_embeds,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_clap.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_clap.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_clap.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...retrained("laion/clap-htsat-unfused")         >>> feature_extractor = AutoFeatureExtractor.from_pretrained("laion/cla...

[View in documentation](modeling_clap.py_docs.md)

### `feature_fusion`

Occurrences: 1

Context: ...a971ba0622f6acee8c41993e0d02bbed639/src/open_clip/feature_fusion.py#L133 class ClapAudioAFFBlock(nn.Module):     r...

[View in documentation](modeling_clap.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_clap.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...rt ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs, logging, torch_int from .configuration_clap impo...

[View in documentation](modeling_clap.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_clap.py_docs.md)

### `flatten_patch_embeds`

Occurrences: 1

Context: ... self.grid_size[1]          self.flatten = config.flatten_patch_embeds         self.enable_fusion = config.enable_fusion...

[View in documentation](modeling_clap.py_docs.md)

### `forward`

Occurrences: 29

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states):         if self.drop_prob =...

[View in documentation](modeling_clap.py_docs.md)

### `frames_num`

Occurrences: 3

Context: ...shape_mel2img(normalized_input_features)          frames_num = hidden_states.shape[2]          hidden_states =...

[View in documentation](modeling_clap.py_docs.md)

### `freq_length`

Occurrences: 4

Context: ...tractor`].         """         _, _, time_length, freq_length = normalized_input_features.shape          spec_w...

[View in documentation](modeling_clap.py_docs.md)

### `freq_ratio`

Occurrences: 10

Context: ...   self.spec_size = config.spec_size         self.freq_ratio = config.spec_size // config.num_mel_bins        ...

[View in documentation](modeling_clap.py_docs.md)

### `freq_shape`

Occurrences: 2

Context: ... _, n_channels = last_hidden_state.shape          freq_shape = frames_num // (2 ** (len(self.depths) - 1)) // ...

[View in documentation](modeling_clap.py_docs.md)

### `from`

Occurrences: 52

Context: ...ch CLAP model."""  import collections import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_clap.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...][0]["array"]          >>> model = ClapAudioModel.from_pretrained("laion/clap-htsat-fused")         >>> processor =...

[View in documentation](modeling_clap.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_clap.py_docs.md)

### `fused_layer_output`

Occurrences: 5

Context: ...tention_input = hidden_states + residual          fused_layer_output = self.local_att(attention_input) + self.global_a...

[View in documentation](modeling_clap.py_docs.md)

### `fusion_model`

Occurrences: 2

Context: ...)         if self.enable_fusion:             self.fusion_model = ClapAudioAFFBlock(config)             self.mel_...

[View in documentation](modeling_clap.py_docs.md)

### `fusion_type`

Occurrences: 1

Context: ...le_factor = 4 if (self.enable_fusion) and (config.fusion_type == "channel_map") else 1          self.proj = nn....

[View in documentation](modeling_clap.py_docs.md)

### `get_attn_mask`

Occurrences: 2

Context: ...else min(input_resolution)             )      def get_attn_mask(self, height, width, dtype, device):         if s...

[View in documentation](modeling_clap.py_docs.md)

### `get_audio_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_audio_features(         self,         input_features: torch.Tens...

[View in documentation](modeling_clap.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          embedding_o...

[View in documentation](modeling_clap.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.audio_enc...

[View in documentation](modeling_clap.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ig, ClapConfig, ClapTextConfig   logger = logging.get_logger(__name__)   # Adapted from: https://github.com/LA...

[View in documentation](modeling_clap.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_clap.py_docs.md)

### `global_att`

Occurrences: 2

Context: ... nn.BatchNorm2d(channels),         )         self.global_att = nn.Sequential(             nn.AdaptiveAvgPool2d...

[View in documentation](modeling_clap.py_docs.md)

### `global_hidden_states`

Occurrences: 8

Context: ...t mel as we have transposed the input             global_hidden_states = hidden_states[:, 0:1, :, :]              # glob...

[View in documentation](modeling_clap.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...num_layers)             ]         )          self.gradient_checkpointing = False          self.batch_norm = nn.BatchNorm2d...

[View in documentation](modeling_clap.py_docs.md)

### `grid_size`

Occurrences: 7

Context: ...   self.patch_stride = patch_stride          self.grid_size = (img_size[0] // patch_stride[0], img_size[1] //...

[View in documentation](modeling_clap.py_docs.md)

### `height_downsampled`

Occurrences: 2

Context: ...      if self.downsample is not None:             height_downsampled, width_downsampled = (height + 1) // 2, (width + ...

[View in documentation](modeling_clap.py_docs.md)

### `height_pad`

Occurrences: 3

Context: ...ybe_pad(hidden_states, height, width)          _, height_pad, width_pad, _ = hidden_states.shape         # cyc...

[View in documentation](modeling_clap.py_docs.md)

### `height_slice`

Occurrences: 2

Context: ...          )             count = 0             for height_slice in height_slices:                 for width_slice...

[View in documentation](modeling_clap.py_docs.md)

### `height_slices`

Occurrences: 2

Context: ...idth, 1), dtype=dtype, device=device)             height_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_clap.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...ig.mlp_ratio * dim))         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_clap.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...m), dim)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_clap.py_docs.md)

### `hidden_shape`

Occurrences: 8

Context: ..., dim, num_channels = hidden_states.shape         hidden_shape = (batch_size, dim, -1, self.attention_head_size)...

[View in documentation](modeling_clap.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         The Audio embeddings obtained by appl...

[View in documentation](modeling_clap.py_docs.md)

### `hidden_states`

Occurrences: 157

Context: ...ed639/src/open_clip/utils.py#L191 def interpolate(hidden_states, ratio):     """     Interpolate data in time dom...

[View in documentation](modeling_clap.py_docs.md)

### `hidden_states_before_downsampling`

Occurrences: 7

Context: ...        hidden_states = layer_outputs[0]          hidden_states_before_downsampling = hidden_states         if self.downsample is not...

[View in documentation](modeling_clap.py_docs.md)

### `hidden_states_windows`

Occurrences: 5

Context: ...idden_states          # partition windows         hidden_states_windows = window_partition(shifted_hidden_states, self.wi...

[View in documentation](modeling_clap.py_docs.md)

### `https`

Occurrences: 6

Context: ... = logging.get_logger(__name__)   # Adapted from: https://github.com/LAION-AI/CLAP/blob/6ad05a971ba0622f6...

[View in documentation](modeling_clap.py_docs.md)

### `i_layer`

Occurrences: 8

Context: ...     dim=int(config.patch_embeds_hidden_size * 2**i_layer),                     input_resolution=self.input...

[View in documentation](modeling_clap.py_docs.md)

### `img_mask`

Occurrences: 3

Context: ...# calculate attention mask for SW-MSA             img_mask = torch.zeros((1, height, width, 1), dtype=dtype,...

[View in documentation](modeling_clap.py_docs.md)

### `img_size`

Occurrences: 13

Context: ...pAudioConfig):         super().__init__()         img_size = (config.spec_size, config.spec_size) if isinsta...

[View in documentation](modeling_clap.py_docs.md)

### `in_proj_std`

Occurrences: 2

Context: ...ance(module, (nn.Conv2d, nn.Linear)):             in_proj_std = (self.config.hidden_size**-0.5) * ((2 * self.co...

[View in documentation](modeling_clap.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_clap.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...True, return_tensors="pt")         >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_clap.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_clap.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...alize the weights"""         factor = self.config.initializer_factor          if isinstance(module, ClapTextEmbeddings...

[View in documentation](modeling_clap.py_docs.md)

### `input_dimensions`

Occurrences: 15

Context: ...elf,         hidden_states: torch.Tensor,         input_dimensions: tuple[int, int],         output_attentions: Opti...

[View in documentation](modeling_clap.py_docs.md)

### `input_feature`

Occurrences: 22

Context: ...rm = norm_layer(4 * dim)      def maybe_pad(self, input_feature, height, width):         should_pad = (height % 2...

[View in documentation](modeling_clap.py_docs.md)

### `input_features`

Occurrences: 19

Context: ..._features      def forward(         self,         input_features,         is_longer: Optional[torch.FloatTensor] =...

[View in documentation](modeling_clap.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_clap.py_docs.md)

### `input_modalities`

Occurrences: 5

Context: ...ig: ClapConfig     base_model_prefix = "clap"     input_modalities = ["audio", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_clap.py_docs.md)

### `input_resolution`

Occurrences: 16

Context: ...r(nn.Module):     def __init__(self, config, dim, input_resolution, num_heads, drop_path_rate=0.0, shift_size=0):   ...

[View in documentation](modeling_clap.py_docs.md)

### `input_resolutions`

Occurrences: 4

Context: ...id_size = self.patch_embed.grid_size         self.input_resolutions = [(grid_size[0] // (2**i), grid_size[1] // (2**i...

[View in documentation](modeling_clap.py_docs.md)

### `input_shape`

Occurrences: 16

Context: ...x)          if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_clap.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_clap.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...etrained("laion/clap-htsat-unfused")          >>> input_text = ["Sound of a dog", "Sound of vacuum cleaner"]  ...

[View in documentation](modeling_clap.py_docs.md)

### `inputs_embeds`

Occurrences: 19

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_clap.py_docs.md)

### `inter_channels`

Occurrences: 7

Context: ...      downsize_ratio = config.aff_block_r         inter_channels = int(channels // downsize_ratio)          self.l...

[View in documentation](modeling_clap.py_docs.md)

### `intermediate_act_fn`

Occurrences: 6

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_clap.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_clap.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_clap.py_docs.md)

### `interpolate`

Occurrences: 3

Context: ...41993e0d02bbed639/src/open_clip/utils.py#L191 def interpolate(hidden_states, ratio):     """     Interpolate da...

[View in documentation](modeling_clap.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...coder the model needs to be initialized with the `is_decoder` argument of the configuration set     to `True`....

[View in documentation](modeling_clap.py_docs.md)

### `is_longer`

Occurrences: 18

Context: ...rd(         self,         input_features,         is_longer: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_clap.py_docs.md)

### `is_longer_idx`

Occurrences: 5

Context: ...          )      def forward(self, hidden_states, is_longer_idx=None):         if self.enable_fusion:            ...

[View in documentation](modeling_clap.py_docs.md)

### `is_longer_list`

Occurrences: 2

Context: ...= None         if self.enable_fusion:             is_longer_list = is_longer.to(input_features.device)            ...

[View in documentation](modeling_clap.py_docs.md)

### `is_longer_list_idx`

Occurrences: 3

Context: ...ormalized_input_features.transpose(1, 3)          is_longer_list_idx = None         if self.enable_fusion:            ...

[View in documentation](modeling_clap.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ....min(torch.tensor(input_resolution)) if torch.jit.is_tracing() else min(input_resolution)             )      d...

[View in documentation](modeling_clap.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ...aining:             return hidden_states          keep_prob = 1 - self.drop_prob         # work with diff dim...

[View in documentation](modeling_clap.py_docs.md)

### `kernel_size`

Occurrences: 6

Context: ...(             nn.Conv2d(channels, inter_channels, kernel_size=1, stride=1, padding=0),             nn.BatchNorm...

[View in documentation](modeling_clap.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(hidden_shape).tran...

[View in documentation](modeling_clap.py_docs.md)

### `key_states`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.key(hidden_states).view(hidden_shape).tran...

[View in documentation](modeling_clap.py_docs.md)

### `last_hidden_state`

Occurrences: 23

Context: ...xt_embeds: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_clap.py_docs.md)

### `latent_output`

Occurrences: 5

Context: ...ze, n_channels, c_freq_bin, -1)         )         latent_output = self.avgpool(torch.flatten(last_hidden_state, 2...

[View in documentation](modeling_clap.py_docs.md)

### `layer_module`

Occurrences: 6

Context: ...  height, width = input_dimensions         for i, layer_module in enumerate(self.blocks):             layer_outp...

[View in documentation](modeling_clap.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...f.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)         self.attention = ClapAudioAttention(conf...

[View in documentation](modeling_clap.py_docs.md)

### `layer_output`

Occurrences: 11

Context: ...tcut + self.drop_path(attention_windows)          layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_clap.py_docs.md)

### `layer_outputs`

Occurrences: 13

Context: ...idden_states + self.output(layer_output)          layer_outputs = (layer_output, attention_outputs[1]) if output_...

[View in documentation](modeling_clap.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...p_path_rate > 0.0 else nn.Identity()         self.layernorm_after = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_clap.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ....input_resolution = input_resolution         self.layernorm_before = nn.LayerNorm(dim, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_clap.py_docs.md)

### `load_dataset`

Occurrences: 6

Context: ...       ```python         >>> from datasets import load_dataset         >>> from transformers import AutoProcesso...

[View in documentation](modeling_clap.py_docs.md)

### `local_att`

Occurrences: 2

Context: ...s = int(channels // downsize_ratio)          self.local_att = nn.Sequential(             nn.Conv2d(channels, ...

[View in documentation](modeling_clap.py_docs.md)

### `local_hidden_states`

Occurrences: 15

Context: ...               # local processing                 local_hidden_states = hidden_states[is_longer_idx, 1:, :, :].contiguo...

[View in documentation](modeling_clap.py_docs.md)

### `local_width`

Occurrences: 2

Context: ..., 1, 4)).contiguous().flatten(3)                  local_width = local_hidden_states.size(-1)                 lo...

[View in documentation](modeling_clap.py_docs.md)

### `logit_scale_a`

Occurrences: 3

Context: ...le, ClapModel):             init.constant_(module.logit_scale_a, math.log(self.config.logit_scale_init_value))   ...

[View in documentation](modeling_clap.py_docs.md)

### `logit_scale_audio`

Occurrences: 2

Context: ...git_scale_text = self.logit_scale_t.exp()         logit_scale_audio = self.logit_scale_a.exp()         logits_per_tex...

[View in documentation](modeling_clap.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...stant_(module.logit_scale_a, math.log(self.config.logit_scale_init_value))             init.constant_(module.logit_scale_t...

[View in documentation](modeling_clap.py_docs.md)

### `logit_scale_t`

Occurrences: 3

Context: ...le_init_value))             init.constant_(module.logit_scale_t, math.log(self.config.logit_scale_init_value))   ...

[View in documentation](modeling_clap.py_docs.md)

### `logit_scale_text`

Occurrences: 2

Context: ...e)          # cosine similarity as logits         logit_scale_text = self.logit_scale_t.exp()         logit_scale_au...

[View in documentation](modeling_clap.py_docs.md)

### `logits_per_audio`

Occurrences: 9

Context: ...  Contrastive loss for audio-text similarity.     logits_per_audio (`torch.FloatTensor` of shape `(audio_batch_size,...

[View in documentation](modeling_clap.py_docs.md)

### `logits_per_text`

Occurrences: 6

Context: ...nts the audio-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_clap.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...PreTrainedModel):     config: ClapAudioConfig     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modeling_clap.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_clap.py_docs.md)

### `mask_shape`

Occurrences: 3

Context: ...in ClapAudioModel forward() function)             mask_shape = attention_mask.shape[0]             attention_s...

[View in documentation](modeling_clap.py_docs.md)

### `mask_windows`

Occurrences: 5

Context: ...count                     count += 1              mask_windows = window_partition(img_mask, self.window_size)   ...

[View in documentation](modeling_clap.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...ws.unsqueeze(2)             attn_mask = attn_mask.masked_fill(attn_mask != 0, -100.0).masked_fill(attn_mask == ...

[View in documentation](modeling_clap.py_docs.md)

### `math`

Occurrences: 6

Context: ...PyTorch CLAP model."""  import collections import math from collections.abc import Callable from datacla...

[View in documentation](modeling_clap.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...           Whether the audio clip is longer than `max_length`. If `True`, a feature fusion will be enabled to ...

[View in documentation](modeling_clap.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...(             "position_ids", torch.arange(config.max_position_embeddings).expand((1, -1)), persistent=True         )      ...

[View in documentation](modeling_clap.py_docs.md)

### `maybe_pad`

Occurrences: 4

Context: ...ttn_mask = None         return attn_mask      def maybe_pad(self, hidden_states, height, width):         pad_...

[View in documentation](modeling_clap.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...()         self.dense = nn.Linear(dim, int(config.mlp_ratio * dim))         if isinstance(config.hidden_act, ...

[View in documentation](modeling_clap.py_docs.md)

### `modeling_align`

Occurrences: 5

Context: ...ing_idx   # Copied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_clap.py_docs.md)

### `modeling_bert`

Occurrences: 4

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class ClapTextSelfOutput(nn.Module...

[View in documentation](modeling_clap.py_docs.md)

### `modeling_clip`

Occurrences: 2

Context: ...     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPTextModelOutput with CLIP->Clap class ClapTex...

[View in documentation](modeling_clap.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_clap.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_clap.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...tates   # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings with Roberta->ClapText, persist...

[View in documentation](modeling_clap.py_docs.md)

### `modeling_swin`

Occurrences: 9

Context: ...      )   # Adapted from transformers.models.swin.modeling_swin.SwinDropPath class ClapDropPath(nn.Module):     "...

[View in documentation](modeling_clap.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...delOutputWithPoolingAndCrossAttentions, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_clap.py_docs.md)

### `n_channels`

Occurrences: 5

Context: ... self.norm(hidden_states)          batch_size, _, n_channels = last_hidden_state.shape          freq_shape = f...

[View in documentation](modeling_clap.py_docs.md)

### `n_frequencies`

Occurrences: 3

Context: ...shape)         )          batch_size, n_channels, n_frequencies, n_temp = last_hidden_state.shape         # group...

[View in documentation](modeling_clap.py_docs.md)

### `n_temp`

Occurrences: 2

Context: ...)          batch_size, n_channels, n_frequencies, n_temp = last_hidden_state.shape         # group 2D CNN ...

[View in documentation](modeling_clap.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_clap.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...pports_gradient_checkpointing = False      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_clap.py_docs.md)

### `norm_layer`

Occurrences: 4

Context: ...ownsample = downsample(input_resolution, dim=dim, norm_layer=nn.LayerNorm)         else:             self.down...

[View in documentation](modeling_clap.py_docs.md)

### `normalized_input_features`

Occurrences: 18

Context: ...aptiveAvgPool1d(1)      def reshape_mel2img(self, normalized_input_features):         """         The input is 4 normalized l...

[View in documentation](modeling_clap.py_docs.md)

### `num_attention_heads`

Occurrences: 11

Context: ... heads ({num_heads})"             )          self.num_attention_heads = num_heads         self.attention_head_size = in...

[View in documentation](modeling_clap.py_docs.md)

### `num_channels`

Occurrences: 22

Context: ...size * num_windows, window_size, window_size,     num_channels)`      Args:         hidden_states (`torch.FloatT...

[View in documentation](modeling_clap.py_docs.md)

### `num_features`

Occurrences: 2

Context: ...ig.spec_size // config.num_mel_bins          self.num_features = int(config.patch_embeds_hidden_size * 2 ** (sel...

[View in documentation](modeling_clap.py_docs.md)

### `num_heads`

Occurrences: 14

Context: ...n(nn.Module):     def __init__(self, config, dim, num_heads, window_size):         super().__init__()        ...

[View in documentation](modeling_clap.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...List([ClapTextLayer(config) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_clap.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ... config):         super().__init__()         self.num_layers = len(config.depths)          self.config = confi...

[View in documentation](modeling_clap.py_docs.md)

### `num_mel_bins`

Occurrences: 2

Context: ...     self.freq_ratio = config.spec_size // config.num_mel_bins          self.num_features = int(config.patch_emb...

[View in documentation](modeling_clap.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...[0], img_size[1] // patch_stride[1])         self.num_patches = self.grid_size[0] * self.grid_size[1]          ...

[View in documentation](modeling_clap.py_docs.md)

### `num_windows`

Occurrences: 2

Context: ...states. The output shape should be `(batch_size * num_windows, window_size, window_size,     num_channels)`    ...

[View in documentation](modeling_clap.py_docs.md)

### `open_clip`

Occurrences: 4

Context: ...blob/6ad05a971ba0622f6acee8c41993e0d02bbed639/src/open_clip/utils.py#L191 def interpolate(hidden_states, rati...

[View in documentation](modeling_clap.py_docs.md)

### `output_attentions`

Occurrences: 61

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_clap.py_docs.md)

### `output_dim`

Occurrences: 5

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized w...

[View in documentation](modeling_clap.py_docs.md)

### `output_dimensions`

Occurrences: 8

Context: ...= (height + 1) // 2, (width + 1) // 2             output_dimensions = (height, width, height_downsampled, width_downs...

[View in documentation](modeling_clap.py_docs.md)

### `output_hidden_states`

Occurrences: 43

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         output_hidden_st...

[View in documentation](modeling_clap.py_docs.md)

### `output_hidden_states_before_downsampling`

Occurrences: 3

Context: ...ut_hidden_states: Optional[bool] = False,         output_hidden_states_before_downsampling: Optional[bool] = False,         always_partition...

[View in documentation](modeling_clap.py_docs.md)

### `output_width`

Occurrences: 2

Context: ...tes = self.proj(global_hidden_states)             output_width = global_hidden_states.size(-1)             if le...

[View in documentation](modeling_clap.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...th % self.window_size) % self.window_size         pad_bottom = (self.window_size - height % self.window_size) ...

[View in documentation](modeling_clap.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ..._pad(self, hidden_states, height, width):         pad_right = (self.window_size - width % self.window_size) %...

[View in documentation](modeling_clap.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embeddin...

[View in documentation](modeling_clap.py_docs.md)

### `pad_values`

Occurrences: 8

Context: ...ht % self.window_size) % self.window_size         pad_values = (0, 0, 0, pad_right, 0, pad_bottom)         hid...

[View in documentation](modeling_clap.py_docs.md)

### `padding_idx`

Occurrences: 13

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embe...

[View in documentation](modeling_clap.py_docs.md)

### `past_key_values_length`

Occurrences: 4

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if posit...

[View in documentation](modeling_clap.py_docs.md)

### `patch_embed`

Occurrences: 6

Context: ...epths)          self.config = config         self.patch_embed = ClapAudioPatchEmbed(config)         self.enable...

[View in documentation](modeling_clap.py_docs.md)

### `patch_embed_input_channels`

Occurrences: 2

Context: ...        self.proj = nn.Conv2d(             config.patch_embed_input_channels * scale_factor,             config.patch_embeds_h...

[View in documentation](modeling_clap.py_docs.md)

### `patch_embeds_hidden_size`

Occurrences: 6

Context: ...     super().__init__()         channels = config.patch_embeds_hidden_size         downsize_ratio = config.aff_block_r      ...

[View in documentation](modeling_clap.py_docs.md)

### `patch_size`

Occurrences: 10

Context: ...fig.spec_size, int) else config.spec_size         patch_size = (             (config.patch_size, config.patch_...

[View in documentation](modeling_clap.py_docs.md)

### `patch_stride`

Occurrences: 18

Context: ...ze, int) else config.patch_size         )         patch_stride = (             (config.patch_stride, config.patc...

[View in documentation](modeling_clap.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_clap.py_docs.md)

### `pooler_output`

Occurrences: 10

Context: ... obtained by applying the projection layer to the pooler_output.     """      text_embeds: Optional[torch.FloatTe...

[View in documentation](modeling_clap.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...lf.padding_idx = config.pad_token_id         self.position_embeddings = nn.Embedding(             config.max_position_e...

[View in documentation](modeling_clap.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_clap.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_clap.py_docs.md)

### `projection_dim`

Occurrences: 7

Context: ...         hidden_size = config.hidden_size         projection_dim = config.projection_dim          self.linear1 = n...

[View in documentation](modeling_clap.py_docs.md)

### `projection_hidden_act`

Occurrences: 1

Context: ...tion_dim)         self.activation = ACT2FN[config.projection_hidden_act]         self.linear2 = nn.Linear(projection_dim,...

[View in documentation](modeling_clap.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward, meshgrid from ....

[View in documentation](modeling_clap.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...lf.all_head_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(self.all_head_size,...

[View in documentation](modeling_clap.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, dim, -1, self.attention_head_size)          query_layer = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_clap.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...put_shape, -1, self.attention_head_size)          query_states = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_clap.py_docs.md)

### `random_audio`

Occurrences: 2

Context: ...retrained("laion/clap-htsat-unfused")         >>> random_audio = torch.rand((16_000))          >>> inputs = feat...

[View in documentation](modeling_clap.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...e[0],) + (1,) * (hidden_states.ndim - 1)          random_tensor = keep_prob + torch.rand(shape, dtype=hidden_stat...

[View in documentation](modeling_clap.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...tion_index = relative_coords.sum(-1)         self.register_buffer("relative_position_index", relative_position_inde...

[View in documentation](modeling_clap.py_docs.md)

### `relative_coords`

Occurrences: 7

Context: ...coords_flatten = torch.flatten(coords, 1)         relative_coords = coords_flatten[:, :, None] - coords_flatten[:, ...

[View in documentation](modeling_clap.py_docs.md)

### `relative_position_bias`

Occurrences: 6

Context: ...es / math.sqrt(self.attention_head_size)          relative_position_bias = self.relative_position_bias_table[self.relative...

[View in documentation](modeling_clap.py_docs.md)

### `relative_position_bias_table`

Occurrences: 3

Context: ...window_size, window_size)         )          self.relative_position_bias_table = nn.Parameter(             torch.zeros((2 * self...

[View in documentation](modeling_clap.py_docs.md)

### `relative_position_index`

Occurrences: 4

Context: ...s[:, :, 0] *= 2 * self.window_size[1] - 1         relative_position_index = relative_coords.sum(-1)         self.register_b...

[View in documentation](modeling_clap.py_docs.md)

### `reshape_mel2img`

Occurrences: 2

Context: ...  self.avgpool = nn.AdaptiveAvgPool1d(1)      def reshape_mel2img(self, normalized_input_features):         """    ...

[View in documentation](modeling_clap.py_docs.md)

### `reshaped_hidden_state`

Occurrences: 12

Context: ...ls -> batch_size channel height width             reshaped_hidden_state = hidden_states.view(batch_size, *input_dimension...

[View in documentation](modeling_clap.py_docs.md)

### `return_dict`

Occurrences: 34

Context: ...always_partition: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Cla...

[View in documentation](modeling_clap.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for audio-t...

[View in documentation](modeling_clap.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...       >>> inputs = processor(audio=audio_sample, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_clap.py_docs.md)

### `scale_factor`

Occurrences: 2

Context: ... (patch_size[1] - patch_stride[1]) // 2)          scale_factor = 4 if (self.enable_fusion) and (config.fusion_ty...

[View in documentation](modeling_clap.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...  **kwargs,     ) -> tuple[torch.Tensor]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_clap.py_docs.md)

### `self_outputs`

Occurrences: 6

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(hidden_states, attention_mask, output...

[View in documentation](modeling_clap.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = ClapTextAttention(co...

[View in documentation](modeling_clap.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          # Setting the token_type_i...

[View in documentation](modeling_clap.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_clap.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...,             return_dict=True,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_clap.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_clap.py_docs.md)

### `set_shift_and_window_size`

Occurrences: 2

Context: ...lf.output = ClapAudioOutput(config, dim)      def set_shift_and_window_size(self, input_resolution):         if min(input_res...

[View in documentation](modeling_clap.py_docs.md)

### `shift_size`

Occurrences: 16

Context: ... input_resolution, num_heads, drop_path_rate=0.0, shift_size=0):         super().__init__()         self.chunk...

[View in documentation](modeling_clap.py_docs.md)

### `shifted_hidden_states`

Occurrences: 3

Context: ...shift         if self.shift_size > 0:             shifted_hidden_states = torch.roll(hidden_states, shifts=(-self.shift_s...

[View in documentation](modeling_clap.py_docs.md)

### `shifted_windows`

Occurrences: 3

Context: ....window_size, self.window_size, channels)         shifted_windows = window_reverse(attention_windows, self.window_s...

[View in documentation](modeling_clap.py_docs.md)

### `should_pad`

Occurrences: 2

Context: ..._pad(self, input_feature, height, width):         should_pad = (height % 2 == 1) or (width % 2 == 1)         i...

[View in documentation](modeling_clap.py_docs.md)

### `spec_height`

Occurrences: 6

Context: ...h = int(self.spec_size * self.freq_ratio)         spec_height = self.spec_size // self.freq_ratio          if t...

[View in documentation](modeling_clap.py_docs.md)

### `spec_size`

Occurrences: 9

Context: ...    super().__init__()         img_size = (config.spec_size, config.spec_size) if isinstance(config.spec_size...

[View in documentation](modeling_clap.py_docs.md)

### `spec_width`

Occurrences: 6

Context: ...length = normalized_input_features.shape          spec_width = int(self.spec_size * self.freq_ratio)         s...

[View in documentation](modeling_clap.py_docs.md)

### `stage_outputs`

Occurrences: 3

Context: ...ensions = (height, width, height, width)          stage_outputs = (hidden_states, hidden_states_before_downsampli...

[View in documentation](modeling_clap.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...lap"     input_modalities = ["audio", "text"]     supports_gradient_checkpointing = False      @torch.no_grad()     def _init_weigh...

[View in documentation](modeling_clap.py_docs.md)

### `temporal_shape`

Occurrences: 2

Context: ...elf.depths) - 1)) // self.patch_stride[0]         temporal_shape = frames_num // (2 ** (len(self.depths) - 1)) // ...

[View in documentation](modeling_clap.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(audio_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_clap.py_docs.md)

### `text_config`

Occurrences: 7

Context: ..._init__(config)          if not isinstance(config.text_config, ClapTextConfig):             raise TypeError(   ...

[View in documentation](modeling_clap.py_docs.md)

### `text_embeds`

Occurrences: 21

Context: ...ss ClapTextModelOutput(ModelOutput):     r"""     text_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_clap.py_docs.md)

### `text_features`

Occurrences: 6

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_clap.py_docs.md)

### `text_model`

Occurrences: 7

Context: ...jection_dim = config.projection_dim          self.text_model = ClapTextModel(text_config)         self.text_pr...

[View in documentation](modeling_clap.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ...r to the pooled output of [`ClapAudioModel`].     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_clap.py_docs.md)

### `text_outputs`

Occurrences: 12

Context: ...et_text_features(**inputs)         ```"""         text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_clap.py_docs.md)

### `text_projection`

Occurrences: 5

Context: ...t_model = ClapTextModel(text_config)         self.text_projection = ClapProjectionLayer(text_config)          self....

[View in documentation](modeling_clap.py_docs.md)

### `time_length`

Occurrences: 7

Context: ...states (`torch.FloatTensor` of shape (batch_size, time_length, classes_num)):             Input hidden states  ...

[View in documentation](modeling_clap.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_clap.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...utput: BaseModelOutputWithPooling = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_clap.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_clap.py_docs.md)

### `token_type_embeddings`

Occurrences: 5

Context: ...ze, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_clap.py_docs.md)

### `token_type_ids`

Occurrences: 18

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_clap.py_docs.md)

### `torch`

Occurrences: 163

Context: ...s from typing import Any, Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_clap.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ... import Any, Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_clap.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ..._tuple, filter_out_non_signature_kwargs, logging, torch_int from .configuration_clap import ClapAudioConfig, ...

[View in documentation](modeling_clap.py_docs.md)

### `transformers`

Occurrences: 27

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPTextModelOutput wit...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextAttention`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.align.modeling_align.AlignTextAttention with Align->Clap class ClapTextAttention(nn.Modul...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextEncoder`

Occurrences: 1

Context: ...tput)         return layer_output   # Copied from transformers.models.align.modeling_align.AlignTextEncoder with Align->Clap class ClapTextEncoder(nn.Module)...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextLayer`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.align.modeling_align.AlignTextLayer with Align->Clap class ClapTextLayer(GradientChec...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.align.modeling_align.AlignTextSelfAttention with Align->Clap class ClapTextSelfAttention(nn.M...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.align.modeling_align.eager_attention_forward`

Occurrences: 1

Context: ...ntal_indices.long() + padding_idx   # Copied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class ClapTextIntermediate(nn.Module):     def __...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput class ClapTextOutput(nn.Module):     def __init__...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...ns=all_self_attentions,         )   # Copied from transformers.models.bert.modeling_bert.BertPooler class ClapTextPooler(nn.Module):     def __init__...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...n_output,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class ClapTextSelfOutput(nn.Module):     def __in...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPOutput`

Occurrences: 1

Context: ...= None   @dataclass @auto_docstring # Copied from transformers.models.clip.modeling_clip.CLIPOutput with CLIP->Clap, vision->audio, Vision->Audio, im...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPTextModelOutput`

Occurrences: 1

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPTextModelOutput with CLIP->Clap class ClapTextModelOutput(ModelOu...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEmbeddings`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings with Roberta->ClapText, persistent=False->persist...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinAttention`

Occurrences: 1

Context: ...es)          return hidden_states   # Copied from transformers.models.swin.modeling_swin.SwinAttention with Swin->ClapAudio class ClapAudioAttention(nn....

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinDropPath`

Occurrences: 1

Context: ...  for k in self.keys()         )   # Adapted from transformers.models.swin.modeling_swin.SwinDropPath class ClapDropPath(nn.Module):     """     Drop p...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.swin.modeling_swin.SwinIntermediate with Swin->ClapAudio class ClapAudioIntermediate(...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.swin.modeling_swin.SwinLayer with SwinDropPath->ClapDropPath, Swin->ClapAudio ...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.swin.modeling_swin.SwinOutput with Swin->ClapAudio class ClapAudioOutput(nn.Mod...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinPatchMerging`

Occurrences: 1

Context: ...[1:]         return stage_outputs   # Copied from transformers.models.swin.modeling_swin.SwinPatchMerging with Swin->ClapAudio class ClapAudioPatchMerging(...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinSelfAttention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.swin.modeling_swin.SwinSelfAttention with Swin->ClapAudio class ClapAudioSelfAttention...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.swin.modeling_swin.SwinSelfOutput with Swin->ClapAudio class ClapAudioSelfOutput(nn...

[View in documentation](modeling_clap.py_docs.md)

### `transformers.models.swin.modeling_swin.SwinStage`

Occurrences: 1

Context: ...ut,)         return layer_outputs   # Copied from transformers.models.swin.modeling_swin.SwinStage with Swin->ClapAudio class ClapAudioStage(Gradien...

[View in documentation](modeling_clap.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_clap.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_clap.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_clap.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_attentions = output_attentions if ...

[View in documentation](modeling_clap.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_clap.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.value(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_clap.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_clap.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_clap.py_docs.md)

### `was_padded`

Occurrences: 2

Context: ...     attention_windows = shifted_windows          was_padded = pad_values[3] > 0 or pad_values[5] > 0         ...

[View in documentation](modeling_clap.py_docs.md)

### `width_downsampled`

Occurrences: 2

Context: ...mple is not None:             height_downsampled, width_downsampled = (height + 1) // 2, (width + 1) // 2            ...

[View in documentation](modeling_clap.py_docs.md)

### `width_pad`

Occurrences: 3

Context: ...en_states, height, width)          _, height_pad, width_pad, _ = hidden_states.shape         # cyclic shift  ...

[View in documentation](modeling_clap.py_docs.md)

### `width_slice`

Occurrences: 2

Context: ...eight_slice in height_slices:                 for width_slice in width_slices:                     img_mask[:, ...

[View in documentation](modeling_clap.py_docs.md)

### `width_slices`

Occurrences: 2

Context: ...self.shift_size, None),             )             width_slices = (                 slice(0, -self.window_size), ...

[View in documentation](modeling_clap.py_docs.md)

### `window_partition`

Occurrences: 3

Context: ...41993e0d02bbed639/src/open_clip/htsat.py#L249 def window_partition(hidden_states, window_size):     """     Returns ...

[View in documentation](modeling_clap.py_docs.md)

### `window_reverse`

Occurrences: 2

Context: ...41993e0d02bbed639/src/open_clip/htsat.py#L263 def window_reverse(windows, window_size, height, width):     """    ...

[View in documentation](modeling_clap.py_docs.md)

### `window_size`

Occurrences: 63

Context: ...htsat.py#L249 def window_partition(hidden_states, window_size):     """     Returns the resized hidden states. ...

[View in documentation](modeling_clap.py_docs.md)

### `with_projection`

Occurrences: 1

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The text embeddings obtained by a...

[View in documentation](modeling_clap.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_clap.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_clap.py_docs.md)

