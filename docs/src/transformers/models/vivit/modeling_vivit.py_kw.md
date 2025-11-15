# Keywords: modeling_vivit.py

**File**: `src/transformers/models/vivit/modeling_vivit.py`
**Keywords extracted**: 180

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_vivit.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_vivit.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutpu...

[View in documentation](modeling_vivit.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_vivit.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...orch ViViT model."""  from collections.abc import Callable from typing import Optional  import torch from to...

[View in documentation](modeling_vivit.py_docs.md)

### `EncoderBlock`

Occurrences: 1

Context: ...eckpointingLayer):     """This corresponds to the EncoderBlock class in the scenic/vivit implementation."""     ...

[View in documentation](modeling_vivit.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...       self,         pixel_values: Optional[torch.FloatTensor] = None,         interpolate_pos_encoding: bool =...

[View in documentation](modeling_vivit.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_vivit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 Google AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vivit.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...port BaseModelOutput, BaseModelOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_vivit.py_docs.md)

### `InputContainer`

Occurrences: 2

Context: ...       ...         container (`av.container.input.InputContainer`): PyAV container.         ...         indices (`...

[View in documentation](modeling_vivit.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_vivit.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         interpolate_pos_encoding: bool =...

[View in documentation](modeling_vivit.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([VivitLayer(config) for _ in range(config.num_hid...

[View in documentation](modeling_vivit.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...ollections.abc import Callable from typing import Optional  import torch from torch import nn  from ... impo...

[View in documentation](modeling_vivit.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_vivit.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ViViT model."""  from collections.abc import Call...

[View in documentation](modeling_vivit.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging, torch_int from ...utils...

[View in documentation](modeling_vivit.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_vivit.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...e or width != self.image_size):             raise ValueError(                 f"Image image size ({height}*{wi...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitAttention`

Occurrences: 2

Context: ...t.modeling_vit.ViTAttention with ViT->Vivit class VivitAttention(nn.Module):     def __init__(self, config: VivitC...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitConfig`

Occurrences: 14

Context: ...eck_model_inputs from .configuration_vivit import VivitConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitEmbeddings`

Occurrences: 3

Context: ...atten(2).transpose(1, 2)         return x   class VivitEmbeddings(nn.Module):     """     Vivit Embeddings.      Cr...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitEncoder`

Occurrences: 2

Context: ...dden_states)          return layer_output   class VivitEncoder(nn.Module):     def __init__(self, config: VivitC...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitForVideoClassification`

Occurrences: 4

Context: ...igher resolution.          </Tip>     """ ) class VivitForVideoClassification(VivitPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitImageProcessor`

Occurrences: 4

Context: ...numpy as np          >>> from transformers import VivitImageProcessor, VivitModel         >>> from huggingface_hub impo...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitIntermediate`

Occurrences: 2

Context: ...put, hidden_states)         return output   class VivitIntermediate(nn.Module):     def __init__(self, config: VivitC...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitLayer`

Occurrences: 4

Context: ...    """     The residual connection is defined in VivitLayer instead of here (as is the case with other models...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitModel`

Occurrences: 5

Context: ...dule.position_embeddings)   @auto_docstring class VivitModel(VivitPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitOutput`

Occurrences: 2

Context: ...den_states)          return hidden_states   class VivitOutput(nn.Module):     def __init__(self, config: VivitC...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitPooler`

Occurrences: 2

Context: ...elOutput(last_hidden_state=hidden_states)   class VivitPooler(nn.Module):     def __init__(self, config: VivitC...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitPreTrainedModel`

Occurrences: 4

Context: ...     return pooled_output   @auto_docstring class VivitPreTrainedModel(PreTrainedModel):     config: VivitConfig     bas...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitSelfAttention`

Occurrences: 3

Context: ...deling_vit.ViTSelfAttention with ViT->Vivit class VivitSelfAttention(nn.Module):     def __init__(self, config: VivitC...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitSelfOutput`

Occurrences: 2

Context: ....modeling_vit.ViTSelfOutput with ViT->Vivit class VivitSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_vivit.py_docs.md)

### `VivitTubeletEmbeddings`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class VivitTubeletEmbeddings(nn.Module):     """     Construct Vivit Tubelet e...

[View in documentation](modeling_vivit.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...     (width // tubelet_size[2]).     """      def __init__(self, config: VivitConfig):         super().__ini...

[View in documentation](modeling_vivit.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...elfAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_vivit.py_docs.md)

### `add_pooling_layer`

Occurrences: 4

Context: ...del):     def __init__(self, config: VivitConfig, add_pooling_layer: bool = True):         r"""         add_pooling_l...

[View in documentation](modeling_vivit.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_vivit.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_vivit.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_vivit.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...states).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_vivit.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_vivit.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...rm = self.layernorm_before(hidden_states)         attention_output = self.attention(hidden_states_norm)          # f...

[View in documentation](modeling_vivit.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_vivit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...tion_head_size         self.dropout_prob = config.attention_probs_dropout_prob         self.scaling = self.attention_head_size**...

[View in documentation](modeling_vivit.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_vivit.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_vivit.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import ...

[View in documentation](modeling_vivit.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: VivitConfig     base_model_prefix = "vivit"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_vivit.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...    This module turns a batch of videos of shape (batch_size, num_frames, num_channels, height, width) into a ...

[View in documentation](modeling_vivit.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ..., logging, torch_int from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_vivit imp...

[View in documentation](modeling_vivit.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...nt from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_vivit import VivitConfig   lo...

[View in documentation](modeling_vivit.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ...tConfig):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_vivit.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...         return self.position_embeddings          class_pos_embed = self.position_embeddings[:, :1]         patch_p...

[View in documentation](modeling_vivit.py_docs.md)

### `clip_len`

Occurrences: 10

Context: ...n frames])           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''...

[View in documentation](modeling_vivit.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...Config):         super().__init__()          self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_vivit.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...e_pos_encoding=interpolate_pos_encoding)          cls_tokens = self.cls_token.tile([batch_size, 1, 1])        ...

[View in documentation](modeling_vivit.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...der the License. """PyTorch ViViT model."""  from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modeling_vivit.py_docs.md)

### `configuration_vivit`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_vivit import VivitConfig   logger = logging.get_logger(...

[View in documentation](modeling_vivit.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_vivit.py_docs.md)

### `converted_len`

Occurrences: 6

Context: ...frame indices         ...     '''         ...     converted_len = int(clip_len * frame_sample_rate)         ...  ...

[View in documentation](modeling_vivit.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...oler_output=pooled_output)   @auto_docstring(     custom_intro="""         ViViT Transformer model with a video ...

[View in documentation](modeling_vivit.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...ion_heads * self.attention_head_size         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_vivit.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vivit.py_docs.md)

### `eating_spaghetti`

Occurrences: 2

Context: ...   ...     repo_id="nielsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset"         ... )         >...

[View in documentation](modeling_vivit.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...mes // self.patch_size[0])         )         self.embed_dim = config.hidden_size          self.projection = n...

[View in documentation](modeling_vivit.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output = self.embeddings(pixel_values, interpolate_pos_e...

[View in documentation](modeling_vivit.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_vivit.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...te_pos_encoding=interpolate_pos_encoding)         encoder_outputs: BaseModelOutput = self.encoder(embedding_output)...

[View in documentation](modeling_vivit.py_docs.md)

### `end_idx`

Occurrences: 8

Context: ...int(clip_len * frame_sample_rate)         ...     end_idx = np.random.randint(converted_len, seg_len)      ...

[View in documentation](modeling_vivit.py_docs.md)

### `end_index`

Occurrences: 4

Context: ... ...     start_index = indices[0]         ...     end_index = indices[-1]         ...     for i, frame in enu...

[View in documentation](modeling_vivit.py_docs.md)

### `file_path`

Occurrences: 4

Context: ... of 300 frames (10 seconds at 30 FPS)         >>> file_path = hf_hub_download(         ...     repo_id="niels...

[View in documentation](modeling_vivit.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_vivit.py_docs.md)

### `flat_tokens`

Occurrences: 1

Context: ... space dimensions, transposes to (out_batch_size, flat_tokens, out_num_channels)         x = x.flatten(2).trans...

[View in documentation](modeling_vivit.py_docs.md)

### `forward`

Occurrences: 14

Context: ...ze, stride=config.tubelet_size         )      def forward(self, pixel_values: torch.Tensor, interpolate_pos...

[View in documentation](modeling_vivit.py_docs.md)

### `frame_sample_rate`

Occurrences: 8

Context: ...           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''         ...     Sa...

[View in documentation](modeling_vivit.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...        >>> image_processor = VivitImageProcessor.from_pretrained("google/vivit-b-16x2-kinetics400")         >>> mo...

[View in documentation](modeling_vivit.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_vivit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_vivit import VivitConfig   logger = logging.get_logger(__name__)   class VivitTubeletEmbeddings(nn.Modul...

[View in documentation](modeling_vivit.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(self, hidden_states: tor...

[View in documentation](modeling_vivit.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...ivitModel         >>> from huggingface_hub import hf_hub_download          >>> np.random.seed(0)           >>> def ...

[View in documentation](modeling_vivit.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...hidden_dropout_prob)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_vivit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...       )         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.patch_size = config.tubelet_size[1:...

[View in documentation](modeling_vivit.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ... into a tensor of     shape (batch_size, seq_len, hidden_size) to be consumed by a Transformer encoder.      Th...

[View in documentation](modeling_vivit.py_docs.md)

### `hidden_states`

Occurrences: 45

Context: ...ize, bias=config.qkv_bias)      def forward(self, hidden_states: torch.Tensor) -> tuple[torch.Tensor, torch.Tenso...

[View in documentation](modeling_vivit.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         hidden_states_norm = self.layernorm_before(hidden_states)         at...

[View in documentation](modeling_vivit.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ... VivitImageProcessor, VivitModel         >>> from huggingface_hub import hf_hub_download          >>> np.random.see...

[View in documentation](modeling_vivit.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...ontainer=container, indices=indices)          >>> image_processor = VivitImageProcessor.from_pretrained("google/viv...

[View in documentation](modeling_vivit.py_docs.md)

### `image_size`

Occurrences: 8

Context: ... self.num_frames = config.num_frames         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_vivit.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_vivit.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "vivit"     main_input_name = "pixel_values"     input_modalities = "video"     supports_gradient_checkpointing = T...

[View in documentation](modeling_vivit.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_vivit.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_vivit.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_vivit.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 16

Context: ...    def forward(self, pixel_values: torch.Tensor, interpolate_pos_encoding: bool = False) -> torch.Tensor:         batch_siz...

[View in documentation](modeling_vivit.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False          self.query = nn.Linear(config.hi...

[View in documentation](modeling_vivit.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_vivit.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         config.num_channels, config.hidden_size, kernel_size=config.tubelet_size, stride=config.tubelet_size  ...

[View in documentation](modeling_vivit.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ttention_heads, self.attention_head_size          key_layer = self.key(hidden_states).view(*new_shape).transp...

[View in documentation](modeling_vivit.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...le(hidden_states)          return BaseModelOutput(last_hidden_state=hidden_states)   class VivitPooler(nn.Module):   ...

[View in documentation](modeling_vivit.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...        >>> outputs = model(**inputs)         >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_vivit.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... torch.Tensor) -> BaseModelOutput:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_vivit.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_vivit.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_vivit.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vivit.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...   self.output = VivitOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vivit.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config, **kwargs)          r...

[View in documentation](modeling_vivit.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...: VivitConfig     base_model_prefix = "vivit"     main_input_name = "pixel_values"     input_modalities = "video"  ...

[View in documentation](modeling_vivit.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_vivit.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_vivit.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_vivit.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lOutputWithPooling, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_vivit.py_docs.md)

### `modeling_vit`

Occurrences: 4

Context: ...onfig      # Adapted from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def in...

[View in documentation](modeling_vivit.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_vivit.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size[0]         new_width ...

[View in documentation](modeling_vivit.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ...      batch_size = hidden_states.shape[0]         new_shape = batch_size, -1, self.num_attention_heads, self....

[View in documentation](modeling_vivit.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...new_height = height // self.patch_size[0]         new_width = width // self.patch_size[1]          sqrt_num_p...

[View in documentation](modeling_vivit.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ttentions": VivitSelfAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_vivit.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_vivit.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...batch of videos of shape (batch_size, num_frames, num_channels, height, width) into a tensor of     shape (batch...

[View in documentation](modeling_vivit.py_docs.md)

### `num_frames`

Occurrences: 9

Context: ...ule turns a batch of videos of shape (batch_size, num_frames, num_channels, height, width) into a tensor of   ...

[View in documentation](modeling_vivit.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...uleList([VivitLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_vivit.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...):         super().__init__(config)          self.num_labels = config.num_labels         self.vivit = VivitMod...

[View in documentation](modeling_vivit.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...elf.patch_size = config.tubelet_size         self.num_patches = (             (self.image_size // self.patch_si...

[View in documentation](modeling_vivit.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...    num_patches = embeddings.shape[1] - 1         num_positions = self.position_embeddings.shape[1] - 1          ...

[View in documentation](modeling_vivit.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...``python         >>> import av         >>> import numpy as np          >>> from transformers import Vivit...

[View in documentation](modeling_vivit.py_docs.md)

### `out_batch_size`

Occurrences: 2

Context: ...      x = self.projection(pixel_values)         # out_batch_size, out_num_channels, out_num_frames, out_height, ou...

[View in documentation](modeling_vivit.py_docs.md)

### `out_height`

Occurrences: 1

Context: ...out_batch_size, out_num_channels, out_num_frames, out_height, out_width = x.shape         # flattens time and ...

[View in documentation](modeling_vivit.py_docs.md)

### `out_num_channels`

Occurrences: 2

Context: ...rojection(pixel_values)         # out_batch_size, out_num_channels, out_num_frames, out_height, out_width = x.shape ...

[View in documentation](modeling_vivit.py_docs.md)

### `out_num_frames`

Occurrences: 1

Context: ...lues)         # out_batch_size, out_num_channels, out_num_frames, out_height, out_width = x.shape         # flatte...

[View in documentation](modeling_vivit.py_docs.md)

### `out_width`

Occurrences: 1

Context: ...ze, out_num_channels, out_num_frames, out_height, out_width = x.shape         # flattens time and space dimen...

[View in documentation](modeling_vivit.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...rch.zeros(1, 1, config.hidden_size))         self.patch_embeddings = VivitTubeletEmbeddings(config)          self.po...

[View in documentation](modeling_vivit.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...s_embed = self.position_embeddings[:, :1]         patch_pos_embed = self.position_embeddings[:, 1:]          dim = ...

[View in documentation](modeling_vivit.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.tubelet_size         self.num_patches = ...

[View in documentation](modeling_vivit.py_docs.md)

### `pixel_values`

Occurrences: 15

Context: ...fig.tubelet_size         )      def forward(self, pixel_values: torch.Tensor, interpolate_pos_encoding: bool = F...

[View in documentation](modeling_vivit.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_vivit.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...putWithPooling(last_hidden_state=sequence_output, pooler_output=pooled_output)   @auto_docstring(     custom_intr...

[View in documentation](modeling_vivit.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ...gs = VivitTubeletEmbeddings(config)          self.position_embeddings = nn.Parameter(             torch.zeros(1, self.p...

[View in documentation](modeling_vivit.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_vivit.py_docs.md)

### `predicted_label`

Occurrences: 2

Context: ...s one of the 400 Kinetics-400 classes         >>> predicted_label = logits.argmax(-1).item()         >>> print(mode...

[View in documentation](modeling_vivit.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_vivit.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_vivit.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         query_layer = self.query(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_vivit.py_docs.md)

### `read_video_pyav`

Occurrences: 4

Context: ...          >>> np.random.seed(0)           >>> def read_video_pyav(container, indices):         ...     '''         ...

[View in documentation](modeling_vivit.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ... >>> file_path = hf_hub_download(         ...     repo_id="nielsr/video-demo", filename="eating_spaghetti.m...

[View in documentation](modeling_vivit.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...lsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset"         ... )         >>> container = a...

[View in documentation](modeling_vivit.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...        >>> inputs = image_processor(list(video), return_tensors="pt")          >>> # forward pass         >>> out...

[View in documentation](modeling_vivit.py_docs.md)

### `sample_frame_indices`

Occurrences: 4

Context: ...rmat="rgb24") for x in frames])           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         .....

[View in documentation](modeling_vivit.py_docs.md)

### `seg_len`

Occurrences: 8

Context: ...sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''         ...     Sample a gi...

[View in documentation](modeling_vivit.py_docs.md)

### `self_attn_output`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_attn_output, _ = self.attention(hidden_states)         output...

[View in documentation](modeling_vivit.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...t, width) into a tensor of     shape (batch_size, seq_len, hidden_size) to be consumed by a Transformer enc...

[View in documentation](modeling_vivit.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = VivitAttention(confi...

[View in documentation](modeling_vivit.py_docs.md)

### `sequence_output`

Occurrences: 7

Context: ...elOutput = self.encoder(embedding_output)         sequence_output = encoder_outputs.last_hidden_state         seque...

[View in documentation](modeling_vivit.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ... new_width = width // self.patch_size[1]          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_vivit.py_docs.md)

### `start_idx`

Occurrences: 6

Context: ...m.randint(converted_len, seg_len)         ...     start_idx = end_idx - converted_len         ...     indices...

[View in documentation](modeling_vivit.py_docs.md)

### `start_index`

Occurrences: 4

Context: ...        ...     container.seek(0)         ...     start_index = indices[0]         ...     end_index = indices[...

[View in documentation](modeling_vivit.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "video"     supports_gradient_checkpointing = True     _no_split_modules = []     _supports_s...

[View in documentation](modeling_vivit.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_vivit.py_docs.md)

### `to_ndarray`

Occurrences: 2

Context: ....append(frame)         ...     return np.stack([x.to_ndarray(format="rgb24") for x in frames])           >>> d...

[View in documentation](modeling_vivit.py_docs.md)

### `torch`

Occurrences: 45

Context: ...port Callable from typing import Optional  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_vivit.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...port TransformersKwargs, auto_docstring, logging, torch_int from ...utils.generic import can_return_tuple, ch...

[View in documentation](modeling_vivit.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...         self.config = config      # Adapted from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate...

[View in documentation](modeling_vivit.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...dings)          return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_vivit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTAttention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTAttention with ViT->Vivit class VivitAttention(nn.Module): ...

[View in documentation](modeling_vivit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding`

Occurrences: 1

Context: ...         self.config = config      # Adapted from transformers.models.vit.modeling_vit.ViTEmbeddings.interpolate_pos_encoding     def interpolate_pos_encoding(self, embeddings...

[View in documentation](modeling_vivit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->Vivit class VivitSelfAttention(nn.Modul...

[View in documentation](modeling_vivit.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfOutput`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->Vivit class VivitSelfOutput(nn.Module):...

[View in documentation](modeling_vivit.py_docs.md)

### `tubelet_size`

Occurrences: 7

Context: ...he number of patches) equals (number of frames // tubelet_size[0]) * (height // tubelet_size[1]) *     (width //...

[View in documentation](modeling_vivit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional  import torch from torch import n...

[View in documentation](modeling_vivit.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_vivit.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_vivit.py_docs.md)

