# Keywords: modeling_timesformer.py

**File**: `src/transformers/models/timesformer/modeling_timesformer.py`
**Keywords extracted**: 184

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_timesformer.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...numpy as np          >>> from transformers import AutoImageProcessor, TimesformerModel         >>> from huggingface_hu...

[View in documentation](modeling_timesformer.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...ctional from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_timesformer.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_timesformer.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->TimeSformer class TimeSformerDropPath(...

[View in documentation](modeling_timesformer.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_timesformer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_timesformer.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...orward(         self,         pixel_values: torch.FloatTensor,         output_attentions: Optional[bool] = None...

[View in documentation](modeling_timesformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_timesformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 Meta and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_timesformer.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_timesformer.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...nal hidden state     of the [CLS] token) e.g. for ImageNet.     """ ) class TimesformerForVideoClassificatio...

[View in documentation](modeling_timesformer.py_docs.md)

### `InputContainer`

Occurrences: 2

Context: ...       ...         container (`av.container.input.InputContainer`): PyAV container.         ...         indices (`...

[View in documentation](modeling_timesformer.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_timesformer.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...ifierOutput]:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_timesformer.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([TimesformerLayer(config, ind) for ind in range(c...

[View in documentation](modeling_timesformer.py_docs.md)

### `Optional`

Occurrences: 10

Context: ... model."""  import collections from typing import Optional, Union  import torch import torch.nn.functional f...

[View in documentation](modeling_timesformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ageClassifierOutput from ...modeling_utils import PreTrainedModel from ...utils import (     auto_docstring,     lo...

[View in documentation](modeling_timesformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch TimeSformer model."""  import collections from ty...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimeSformer`

Occurrences: 7

Context: ...s and # limitations under the License. """PyTorch TimeSformer model."""  import collections from typing import ...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimeSformerAttention`

Occurrences: 3

Context: ...den_states)          return hidden_states   class TimeSformerAttention(nn.Module):     def __init__(self, config: Timesf...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimeSformerDropPath`

Occurrences: 2

Context: ...ng_beit.BeitDropPath with Beit->TimeSformer class TimeSformerDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerConfig`

Occurrences: 9

Context: ...logging, ) from .configuration_timesformer import TimesformerConfig   logger = logging.get_logger(__name__)   # Adapt...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerEmbeddings`

Occurrences: 3

Context: ...eturn embeddings, num_frames, patch_width   class TimesformerEmbeddings(nn.Module):     """     Construct the patch and p...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerEncoder`

Occurrences: 2

Context: ...t,) + outputs              return outputs   class TimesformerEncoder(nn.Module):     def __init__(self, config: Timesf...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerForVideoClassification`

Occurrences: 4

Context: ...e [CLS] token) e.g. for ImageNet.     """ ) class TimesformerForVideoClassification(TimesformerPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerIntermediate`

Occurrences: 2

Context: ...6ac27de901133/timesformer/models/vit.py#L39 class TimesformerIntermediate(nn.Module):     def __init__(self, config: Timesf...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerLayer`

Occurrences: 4

Context: ...    """     The residual connection is defined in TimesformerLayer instead of here (as is the case with other models...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerModel`

Occurrences: 5

Context: ...config.initializer_range)   @auto_docstring class TimesformerModel(TimesformerPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerOutput`

Occurrences: 2

Context: ...den_states)          return hidden_states   class TimesformerOutput(nn.Module):     def __init__(self, config: Timesf...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerPatchEmbeddings`

Occurrences: 2

Context: ...ac27de901133/timesformer/models/vit.py#L155 class TimesformerPatchEmbeddings(nn.Module):     """Image to Patch Embedding"""   ...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerPreTrainedModel`

Occurrences: 4

Context: ...elf_attentions,         )   @auto_docstring class TimesformerPreTrainedModel(PreTrainedModel):     config: TimesformerConfig  ...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerSelfAttention`

Occurrences: 2

Context: ...6ac27de901133/timesformer/models/vit.py#L57 class TimesformerSelfAttention(nn.Module):     def __init__(self, config: Timesf...

[View in documentation](modeling_timesformer.py_docs.md)

### `TimesformerSelfOutput`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class TimesformerSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_timesformer.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ace_only", "joint_space_time"]:             raise ValueError(f"Unknown attention type: {attention_type}")     ...

[View in documentation](modeling_timesformer.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...ule):     """Image to Patch Embedding"""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_timesformer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..."TimesformerLayer"]      @torch.no_grad()     def _init_weights(self, module):         if isinstance(module, (nn....

[View in documentation](modeling_timesformer.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_timesformer.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_timesformer.py_docs.md)

### `attention_dropout_prob`

Occurrences: 2

Context: ..._heads         qkv_bias = config.qkv_bias         attention_dropout_prob = config.attention_probs_dropout_prob          se...

[View in documentation](modeling_timesformer.py_docs.md)

### `attention_output`

Occurrences: 8

Context: ...ention(hidden_states, output_attentions)          attention_output = self.output(self_outputs[0])          outputs =...

[View in documentation](modeling_timesformer.py_docs.md)

### `attention_probs`

Occurrences: 7

Context: ...ery, key, value = qkv[0], qkv[1], qkv[2]          attention_probs = (query @ key.transpose(-2, -1)) * self.scale   ...

[View in documentation](modeling_timesformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ....qkv_bias         attention_dropout_prob = config.attention_probs_dropout_prob          self.num_heads = num_heads         head_...

[View in documentation](modeling_timesformer.py_docs.md)

### `attention_type`

Occurrences: 15

Context: ...   drop_rate = config.hidden_dropout_prob         attention_type = config.attention_type          self.attention_t...

[View in documentation](modeling_timesformer.py_docs.md)

### `attn_drop`

Occurrences: 2

Context: ...nfig.hidden_size * 3, bias=qkv_bias)         self.attn_drop = nn.Dropout(attention_dropout_prob)      def for...

[View in documentation](modeling_timesformer.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...import PreTrainedModel from ...utils import (     auto_docstring,     logging, ) from .configuration_timesformer i...

[View in documentation](modeling_timesformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: TimesformerConfig     base_model_prefix = "timesformer"     main_input_name = "pixel_valu...

[View in documentation](modeling_timesformer.py_docs.md)

### `batch_size`

Occurrences: 23

Context: ...ze)      def forward(self, pixel_values):         batch_size, num_frames, num_channels, height, width = pixel_...

[View in documentation](modeling_timesformer.py_docs.md)

### `clip_len`

Occurrences: 10

Context: ...n frames])           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''...

[View in documentation](modeling_timesformer.py_docs.md)

### `cls_pos_embed`

Occurrences: 2

Context: ...embeddings = self.position_embeddings             cls_pos_embed = position_embeddings[0, 0, :].unsqueeze(0).unsqu...

[View in documentation](modeling_timesformer.py_docs.md)

### `cls_token`

Occurrences: 15

Context: ...hes          # Positional Embeddings         self.cls_token = nn.Parameter(torch.zeros(1, 1, embed_dim))     ...

[View in documentation](modeling_timesformer.py_docs.md)

### `cls_tokens`

Occurrences: 4

Context: ...th = self.patch_embeddings(pixel_values)          cls_tokens = self.cls_token.expand(embeddings.size(0), -1, -...

[View in documentation](modeling_timesformer.py_docs.md)

### `collections`

Occurrences: 3

Context: ...License. """PyTorch TimeSformer model."""  import collections from typing import Optional, Union  import torch ...

[View in documentation](modeling_timesformer.py_docs.md)

### `configuration_timesformer`

Occurrences: 1

Context: ...import (     auto_docstring,     logging, ) from .configuration_timesformer import TimesformerConfig   logger = logging.get_l...

[View in documentation](modeling_timesformer.py_docs.md)

### `context_layer`

Occurrences: 3

Context: ..._probs = self.attn_drop(attention_probs)          context_layer = (attention_probs @ value).transpose(1, 2).resha...

[View in documentation](modeling_timesformer.py_docs.md)

### `converted_len`

Occurrences: 6

Context: ...frame indices         ...     '''         ...     converted_len = int(clip_len * frame_sample_rate)         ...  ...

[View in documentation](modeling_timesformer.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""         TimeSformer Model transformer with a ...

[View in documentation](modeling_timesformer.py_docs.md)

### `divided_space_time`

Occurrences: 3

Context: ...attention_type         if attention_type not in ["divided_space_time", "space_only", "joint_space_time"]:             ...

[View in documentation](modeling_timesformer.py_docs.md)

### `drop_path`

Occurrences: 9

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_timesformer.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...       x.item() for x in torch.linspace(0, config.drop_path_rate, config.num_hidden_layers, device="cpu")         ...

[View in documentation](modeling_timesformer.py_docs.md)

### `drop_path_rates`

Occurrences: 2

Context: ...  attention_type = config.attention_type          drop_path_rates = [             x.item() for x in torch.linspace(...

[View in documentation](modeling_timesformer.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_timesformer.py_docs.md)

### `drop_rate`

Occurrences: 3

Context: ...ze         num_frames = config.num_frames         drop_rate = config.hidden_dropout_prob         attention_ty...

[View in documentation](modeling_timesformer.py_docs.md)

### `eating_spaghetti`

Occurrences: 2

Context: ...   ...     repo_id="nielsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset"         ... )         >...

[View in documentation](modeling_timesformer.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...elf, config):         super().__init__()          embed_dim = config.hidden_size         num_frames = config....

[View in documentation](modeling_timesformer.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ot None else self.config.use_return_dict          embedding_output = self.embeddings(pixel_values)          encoder_...

[View in documentation](modeling_timesformer.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...g_output = self.embeddings(pixel_values)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_timesformer.py_docs.md)

### `end_idx`

Occurrences: 8

Context: ...int(clip_len * frame_sample_rate)         ...     end_idx = np.random.randint(converted_len, seg_len)      ...

[View in documentation](modeling_timesformer.py_docs.md)

### `end_index`

Occurrences: 4

Context: ... ...     start_index = indices[0]         ...     end_index = indices[-1]         ...     for i, frame in enu...

[View in documentation](modeling_timesformer.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_timesformer.py_docs.md)

### `file_path`

Occurrences: 4

Context: ... of 300 frames (10 seconds at 30 FPS)         >>> file_path = hf_hub_download(         ...     repo_id="niels...

[View in documentation](modeling_timesformer.py_docs.md)

### `forward`

Occurrences: 13

Context: ...rnel_size=patch_size, stride=patch_size)      def forward(self, pixel_values):         batch_size, num_fram...

[View in documentation](modeling_timesformer.py_docs.md)

### `frame_sample_rate`

Occurrences: 8

Context: ...           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''         ...     Sa...

[View in documentation](modeling_timesformer.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("MCG-NJU/videomae-base")         >>> model = Time...

[View in documentation](modeling_timesformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_timesformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ormer import TimesformerConfig   logger = logging.get_logger(__name__)   # Adapted from https://github.com/fac...

[View in documentation](modeling_timesformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_timesformer.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ..._prob          self.num_heads = num_heads         head_dim = config.hidden_size // num_heads         self.sc...

[View in documentation](modeling_timesformer.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...rmerModel         >>> from huggingface_hub import hf_hub_download          >>> np.random.seed(0)           >>> def ...

[View in documentation](modeling_timesformer.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...idden_dropout_prob)          if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_timesformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...es = config.num_frames         drop_rate = config.hidden_dropout_prob         attention_type = config.attention_type   ...

[View in documentation](modeling_timesformer.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ...rojection = nn.Conv2d(config.num_channels, config.hidden_size, kernel_size=patch_size, stride=patch_size)      ...

[View in documentation](modeling_timesformer.py_docs.md)

### `hidden_states`

Occurrences: 55

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_timesformer.py_docs.md)

### `https`

Occurrences: 4

Context: ...r = logging.get_logger(__name__)   # Adapted from https://github.com/facebookresearch/TimeSformer/blob/a5...

[View in documentation](modeling_timesformer.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...ImageProcessor, TimesformerModel         >>> from huggingface_hub import hf_hub_download          >>> np.random.see...

[View in documentation](modeling_timesformer.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ... read_video_pyav(container, indices)          >>> image_processor = AutoImageProcessor.from_pretrained("MCG-NJU/vid...

[View in documentation](modeling_timesformer.py_docs.md)

### `image_size`

Occurrences: 12

Context: ...elf, config):         super().__init__()          image_size = config.image_size         patch_size = config.p...

[View in documentation](modeling_timesformer.py_docs.md)

### `init_cls_token`

Occurrences: 3

Context: ...idual_temporal              # Spatial             init_cls_token = hidden_states[:, 0, :].unsqueeze(1)            ...

[View in documentation](modeling_timesformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_timesformer.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...init.trunc_normal_(module.weight, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_timesformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...sformer"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_timesformer.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_timesformer.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_timesformer.py_docs.md)

### `joint_space_time`

Occurrences: 2

Context: ...type not in ["divided_space_time", "space_only", "joint_space_time"]:             raise ValueError(f"Unknown attenti...

[View in documentation](modeling_timesformer.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_timesformer.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...n.Conv2d(config.num_channels, config.hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_timesformer.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_timesformer.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...        >>> outputs = model(**inputs)         >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_timesformer.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...    def __init__(self, config: TimesformerConfig, layer_index: int) -> None:         super().__init__()        ...

[View in documentation](modeling_timesformer.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_timesformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_timesformer.py_docs.md)

### `layer_output`

Occurrences: 16

Context: ...s + self.drop_path(attention_output)              layer_output = self.layernorm_after(hidden_states)            ...

[View in documentation](modeling_timesformer.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, output_attentions) ...

[View in documentation](modeling_timesformer.py_docs.md)

### `layernorm_after`

Occurrences: 3

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_timesformer.py_docs.md)

### `layernorm_before`

Occurrences: 3

Context: ...f.output = TimesformerOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_timesformer.py_docs.md)

### `loss_fct`

Occurrences: 7

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_timesformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...rConfig     base_model_prefix = "timesformer"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_timesformer.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ...beddings   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_timesformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_timesformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput fro...

[View in documentation](modeling_timesformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...rt BaseModelOutput, ImageClassifierOutput from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_timesformer.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_timesformer.py_docs.md)

### `new_pos_embed`

Occurrences: 8

Context: ...ddings.size(2), patch_num, patch_num)             new_pos_embed = nn.functional.interpolate(                 othe...

[View in documentation](modeling_timesformer.py_docs.md)

### `new_time_embeddings`

Occurrences: 4

Context: ...f.time_embeddings.transpose(1, 2)                 new_time_embeddings = nn.functional.interpolate(time_embeddings, size...

[View in documentation](modeling_timesformer.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..._split_modules = ["TimesformerLayer"]      @torch.no_grad()     def _init_weights(self, module):         if...

[View in documentation](modeling_timesformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...   super().__init__()          num_heads = config.num_attention_heads         qkv_bias = config.qkv_bias         attent...

[View in documentation](modeling_timesformer.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...tches          self.projection = nn.Conv2d(config.num_channels, config.hidden_size, kernel_size=patch_size, stri...

[View in documentation](modeling_timesformer.py_docs.md)

### `num_frames`

Occurrences: 29

Context: ... forward(self, pixel_values):         batch_size, num_frames, num_channels, height, width = pixel_values.shape...

[View in documentation](modeling_timesformer.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...ormerConfig):         super().__init__()          num_heads = config.num_attention_heads         qkv_bias = c...

[View in documentation](modeling_timesformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...n torch.linspace(0, config.drop_path_rate, config.num_hidden_layers, device="cpu")         ]  # stochastic depth deca...

[View in documentation](modeling_timesformer.py_docs.md)

### `num_labels`

Occurrences: 11

Context: ...):         super().__init__(config)          self.num_labels = config.num_labels         self.timesformer = Ti...

[View in documentation](modeling_timesformer.py_docs.md)

### `num_patch_height`

Occurrences: 9

Context: ...(hidden_states.size(1) - 1) // num_frames         num_patch_height = num_spatial_tokens // num_patch_width          ...

[View in documentation](modeling_timesformer.py_docs.md)

### `num_patch_width`

Occurrences: 10

Context: ...      num_frames = self.config.num_frames         num_patch_width = self.config.image_size // self.config.patch_siz...

[View in documentation](modeling_timesformer.py_docs.md)

### `num_patches`

Occurrences: 6

Context: ....Iterable) else (patch_size, patch_size)          num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_timesformer.py_docs.md)

### `num_spatial_tokens`

Occurrences: 2

Context: ...      batch_size = hidden_states.shape[0]         num_spatial_tokens = (hidden_states.size(1) - 1) // num_frames      ...

[View in documentation](modeling_timesformer.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...``python         >>> import av         >>> import numpy as np          >>> from transformers import AutoI...

[View in documentation](modeling_timesformer.py_docs.md)

### `other_pos_embed`

Occurrences: 5

Context: ...gs[0, 0, :].unsqueeze(0).unsqueeze(1)             other_pos_embed = position_embeddings[0, 1:, :].unsqueeze(0).tran...

[View in documentation](modeling_timesformer.py_docs.md)

### `output_attentions`

Occurrences: 23

Context: ...opout_prob)      def forward(self, hidden_states, output_attentions: bool = False):         batch_size, hidden_size, ...

[View in documentation](modeling_timesformer.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_timesformer.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...self.attention_type = attention_type         self.patch_embeddings = TimesformerPatchEmbeddings(config)         self...

[View in documentation](modeling_timesformer.py_docs.md)

### `patch_height`

Occurrences: 7

Context: ...= int(other_pos_embed.size(2) ** 0.5)             patch_height = embeddings.size(1) // patch_width             o...

[View in documentation](modeling_timesformer.py_docs.md)

### `patch_num`

Occurrences: 3

Context: ..., 1:, :].unsqueeze(0).transpose(1, 2)             patch_num = int(other_pos_embed.size(2) ** 0.5)            ...

[View in documentation](modeling_timesformer.py_docs.md)

### `patch_size`

Occurrences: 14

Context: ...)          image_size = config.image_size         patch_size = config.patch_size          image_size = image_s...

[View in documentation](modeling_timesformer.py_docs.md)

### `patch_width`

Occurrences: 10

Context: ...mbeddings = self.projection(pixel_values)         patch_width = embeddings.size(-1)         embeddings = embedd...

[View in documentation](modeling_timesformer.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...h_size, stride=patch_size)      def forward(self, pixel_values):         batch_size, num_frames, num_channels, h...

[View in documentation](modeling_timesformer.py_docs.md)

### `pos_drop`

Occurrences: 2

Context: ...1, self.num_patches + 1, embed_dim))         self.pos_drop = nn.Dropout(p=drop_rate)         if attention_ty...

[View in documentation](modeling_timesformer.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...ameter(torch.zeros(1, 1, embed_dim))         self.position_embeddings = nn.Parameter(torch.zeros(1, self.num_patches + ...

[View in documentation](modeling_timesformer.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_timesformer.py_docs.md)

### `predicted_label`

Occurrences: 2

Context: ...s one of the 400 Kinetics-400 classes         >>> predicted_label = logits.argmax(-1).item()         >>> print(mode...

[View in documentation](modeling_timesformer.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_timesformer.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...   num_heads = config.num_attention_heads         qkv_bias = config.qkv_bias         attention_dropout_prob ...

[View in documentation](modeling_timesformer.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_timesformer.py_docs.md)

### `read_video_pyav`

Occurrences: 4

Context: ...          >>> np.random.seed(0)           >>> def read_video_pyav(container, indices):         ...     '''         ...

[View in documentation](modeling_timesformer.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... >>> file_path = hf_hub_download(         ...     repo_id="nielsr/video-demo", filename="eating_spaghetti.m...

[View in documentation](modeling_timesformer.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...lsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset"         ... )         >>> container = a...

[View in documentation](modeling_timesformer.py_docs.md)

### `residual_spatial`

Occurrences: 9

Context: ...tions if we output attention weights              residual_spatial = self.drop_path(attention_output)              #...

[View in documentation](modeling_timesformer.py_docs.md)

### `residual_temporal`

Occurrences: 8

Context: ...tput = temporal_attention_outputs[0]              residual_temporal = self.drop_path(attention_output)              r...

[View in documentation](modeling_timesformer.py_docs.md)

### `return_dict`

Occurrences: 16

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ) -> Union[tuple, BaseModelOutp...

[View in documentation](modeling_timesformer.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        >>> inputs = image_processor(list(video), return_tensors="pt")          >>> # forward pass         >>> out...

[View in documentation](modeling_timesformer.py_docs.md)

### `sample_frame_indices`

Occurrences: 4

Context: ...rmat="rgb24") for x in frames])           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         .....

[View in documentation](modeling_timesformer.py_docs.md)

### `seg_len`

Occurrences: 8

Context: ...sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''         ...     Sample a gi...

[View in documentation](modeling_timesformer.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...n ["space_only", "joint_space_time"]:             self_attention_outputs = self.attention(                 self.layernorm_...

[View in documentation](modeling_timesformer.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...sor, torch.Tensor], tuple[torch.Tensor]]:         self_outputs = self.attention(hidden_states, output_attentions...

[View in documentation](modeling_timesformer.py_docs.md)

### `sequence_output`

Occurrences: 7

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]         if self.layernorm is...

[View in documentation](modeling_timesformer.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_timesformer.py_docs.md)

### `space_only`

Occurrences: 4

Context: ...ropout(p=drop_rate)         if attention_type != "space_only":             self.time_embeddings = nn.Parameter...

[View in documentation](modeling_timesformer.py_docs.md)

### `spatial_attention_outputs`

Occurrences: 3

Context: ...t((cls_token, spatial_embedding), 1)              spatial_attention_outputs = self.attention(                 self.layernorm_...

[View in documentation](modeling_timesformer.py_docs.md)

### `spatial_embedding`

Occurrences: 8

Context: ... * num_frames, 1, cls_token.shape[2])             spatial_embedding = temporal_embedding             spatial_embeddin...

[View in documentation](modeling_timesformer.py_docs.md)

### `start_idx`

Occurrences: 6

Context: ...m.randint(converted_len, seg_len)         ...     start_idx = end_idx - converted_len         ...     indices...

[View in documentation](modeling_timesformer.py_docs.md)

### `start_index`

Occurrences: 4

Context: ...        ...     container.seek(0)         ...     start_index = indices[0]         ...     end_index = indices[...

[View in documentation](modeling_timesformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["TimesformerLayer...

[View in documentation](modeling_timesformer.py_docs.md)

### `temporal_attention`

Occurrences: 2

Context: ...size, eps=config.layer_norm_eps)             self.temporal_attention = TimeSformerAttention(config)             self.t...

[View in documentation](modeling_timesformer.py_docs.md)

### `temporal_attention_outputs`

Occurrences: 2

Context: ...frames, temporal_embedding.shape[2])              temporal_attention_outputs = self.temporal_attention(                 self.t...

[View in documentation](modeling_timesformer.py_docs.md)

### `temporal_dense`

Occurrences: 2

Context: ...n = TimeSformerAttention(config)             self.temporal_dense = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_timesformer.py_docs.md)

### `temporal_embedding`

Occurrences: 9

Context: ...d_space_time":             # Temporal             temporal_embedding = hidden_states[:, 1:, :]             temporal_em...

[View in documentation](modeling_timesformer.py_docs.md)

### `temporal_layernorm`

Occurrences: 2

Context: ...on_type == "divided_space_time":             self.temporal_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_timesformer.py_docs.md)

### `time_drop`

Occurrences: 2

Context: ...zeros(1, num_frames, embed_dim))             self.time_drop = nn.Dropout(p=drop_rate)      def forward(self, ...

[View in documentation](modeling_timesformer.py_docs.md)

### `time_embeddings`

Occurrences: 6

Context: ... attention_type != "space_only":             self.time_embeddings = nn.Parameter(torch.zeros(1, num_frames, embed_d...

[View in documentation](modeling_timesformer.py_docs.md)

### `to_ndarray`

Occurrences: 2

Context: ....append(frame)         ...     return np.stack([x.to_ndarray(format="rgb24") for x in frames])           >>> d...

[View in documentation](modeling_timesformer.py_docs.md)

### `torch`

Occurrences: 42

Context: ...ctions from typing import Optional, Union  import torch import torch.nn.functional from torch import nn f...

[View in documentation](modeling_timesformer.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn.functional from torch import nn from torch.nn imp...

[View in documentation](modeling_timesformer.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_timesformer.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...dim=1)          return embeddings   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path...

[View in documentation](modeling_timesformer.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->TimeSformer class TimeSformerDropPath(...

[View in documentation](modeling_timesformer.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...dim=1)          return embeddings   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_timesformer.py_docs.md)

### `trunc_normal_`

Occurrences: 3

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, std=self.config.initializer_range)...

[View in documentation](modeling_timesformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ch TimeSformer model."""  import collections from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_timesformer.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          embedding_output = self.embeddings(pixel...

[View in documentation](modeling_timesformer.py_docs.md)

