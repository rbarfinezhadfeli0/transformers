# Keywords: modeling_videomae.py

**File**: `src/transformers/models/videomae/modeling_videomae.py`
**Keywords extracted**: 201

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...rch.nn import MSELoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_videomae.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_videomae.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, VideoMAEForPreTraining         >>> import numpy ...

[View in documentation](modeling_videomae.py_docs.md)

### `BaseModelOutput`

Occurrences: 8

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_videomae.py_docs.md)

### `BoolTensor`

Occurrences: 4

Context: ...atTensor,         bool_masked_pos: Optional[torch.BoolTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modeling_videomae.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...mport collections.abc from collections.abc import Callable from copy import deepcopy from dataclasses import...

[View in documentation](modeling_videomae.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...rOutput(ModelOutput):     r"""     logits (`torch.FloatTensor` of shape `(batch_size, patch_size ** 2 * num_cha...

[View in documentation](modeling_videomae.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_videomae.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...media Computing Group, Nanjing University and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_videomae.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 2

Context: ...docstring, logging from ...utils.constants import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD from ...utils.generic impor...

[View in documentation](modeling_videomae.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_videomae.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ... pooled hidden     states of all tokens) e.g. for ImageNet.     """ ) class VideoMAEForVideoClassification(V...

[View in documentation](modeling_videomae.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_videomae.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...sifierOutput:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_videomae.py_docs.md)

### `MSELoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import MSELoss  from ...activations import ACT2FN from ...modeli...

[View in documentation](modeling_videomae.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from...

[View in documentation](modeling_videomae.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...     self.config = config         self.layer = nn.ModuleList([VideoMAELayer(config) for _ in range(config.num_...

[View in documentation](modeling_videomae.py_docs.md)

### `Optional`

Occurrences: 14

Context: ...m dataclasses import dataclass from typing import Optional  import numpy as np import torch from torch impor...

[View in documentation](modeling_videomae.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_videomae.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch VideoMAE (masked autoencoder) model."""  import c...

[View in documentation](modeling_videomae.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.constants ...

[View in documentation](modeling_videomae.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_videomae.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEAttention`

Occurrences: 2

Context: ...odeling_vit.ViTAttention with ViT->VideoMAE class VideoMAEAttention(nn.Module):     def __init__(self, config: VideoM...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEConfig`

Occurrences: 10

Context: ..._model_inputs from .configuration_videomae import VideoMAEConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEDecoder`

Occurrences: 3

Context: ...uto_docstring(     custom_intro="""     Class for VideoMAEDecoder's outputs, with potential hidden states and atten...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEDecoderOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class VideoMAEDecoderOutput(ModelOutput):     r"""     logits (`torch.FloatTe...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEEmbeddings`

Occurrences: 3

Context: ....FloatTensor(sinusoid_table).unsqueeze(0)   class VideoMAEEmbeddings(nn.Module):     """     Construct the patch and p...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEEncoder`

Occurrences: 2

Context: ....modeling_vit.ViTEncoder with ViT->VideoMAE class VideoMAEEncoder(nn.Module):     def __init__(self, config: VideoM...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEForPreTraining`

Occurrences: 5

Context: ...uto_docstring(     custom_intro="""     Class for VideoMAEForPreTraining's outputs, with potential hidden states and atten...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEForPreTrainingOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class VideoMAEForPreTrainingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEForVideoClassification`

Occurrences: 4

Context: ...of all tokens) e.g. for ImageNet.     """ ) class VideoMAEForVideoClassification(VideoMAEPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEIntermediate`

Occurrences: 2

Context: ....modeling_vit.ViTIntermediate ViT->VideoMAE class VideoMAEIntermediate(nn.Module):     def __init__(self, config: VideoM...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAELayer`

Occurrences: 6

Context: ...    """     The residual connection is defined in VideoMAELayer instead of here (as is the case with other models...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEModel`

Occurrences: 6

Context: ...eoMAESelfAttention,     }   @auto_docstring class VideoMAEModel(VideoMAEPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEOutput`

Occurrences: 2

Context: ...ls.vit.modeling_vit.ViTOutput ViT->VideoMAE class VideoMAEOutput(nn.Module):     def __init__(self, config: VideoM...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEPatchEmbeddings`

Occurrences: 2

Context: ...per().__init__()          self.patch_embeddings = VideoMAEPatchEmbeddings(config)         self.num_patches = self.patch_emb...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEPreTrainedModel`

Occurrences: 5

Context: ...dden_state=hidden_states)   @auto_docstring class VideoMAEPreTrainedModel(PreTrainedModel):     config: VideoMAEConfig     ...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAESelfAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class VideoMAESelfAttention(nn.Module):     def __init__(self, config: VideoM...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAESelfOutput`

Occurrences: 2

Context: ...deling_vit.ViTSelfOutput with ViT->VideoMAE class VideoMAESelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_videomae.py_docs.md)

### `VideoMAEVideoProcessor`

Occurrences: 4

Context: ...import torch         >>> from transformers import VideoMAEVideoProcessor, VideoMAEModel         >>> from huggingface_hub i...

[View in documentation](modeling_videomae.py_docs.md)

### `__init__`

Occurrences: 26

Context: ... patch and position embeddings.      """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_videomae.py_docs.md)

### `all_head_size`

Occurrences: 7

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_videomae.py_docs.md)

### `as_tensor`

Occurrences: 2

Context: ...= pixel_values.dtype                 mean = torch.as_tensor(IMAGENET_DEFAULT_MEAN).to(device=device, dtype=dt...

[View in documentation](modeling_videomae.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_videomae.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...elf.attention_head_size).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_videomae.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_videomae.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...rm = self.layernorm_before(hidden_states)         attention_output = self.attention(hidden_states_norm)          # f...

[View in documentation](modeling_videomae.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_videomae.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...tion_head_size         self.dropout_prob = config.attention_probs_dropout_prob         self.scaling = self.attention_head_size**...

[View in documentation](modeling_videomae.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_videomae.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_videomae.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.constants import IMAGENET_...

[View in documentation](modeling_videomae.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: VideoMAEConfig     base_model_prefix = "videomae"     main_input_name = "pixel_values"...

[View in documentation](modeling_videomae.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...  r"""     logits (`torch.FloatTensor` of shape `(batch_size, patch_size ** 2 * num_channels)`):         Pixel...

[View in documentation](modeling_videomae.py_docs.md)

### `bool_masked_pos`

Occurrences: 18

Context: ...fig = config      def forward(self, pixel_values, bool_masked_pos):         # create patch embeddings         embed...

[View in documentation](modeling_videomae.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...IMAGENET_DEFAULT_STD from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_videomae ...

[View in documentation](modeling_videomae.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...TD from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_videomae import VideoMAEConfi...

[View in documentation](modeling_videomae.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ...EConfig):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_videomae.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...h VideoMAE (masked autoencoder) model."""  import collections.abc from collections.abc import Callable from copy im...

[View in documentation](modeling_videomae.py_docs.md)

### `configuration_videomae`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_videomae import VideoMAEConfig   logger = logging.get_logg...

[View in documentation](modeling_videomae.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_videomae.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_videomae.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Class for VideoMAEDecoder's outputs, with...

[View in documentation](modeling_videomae.py_docs.md)

### `d_hid`

Occurrences: 3

Context: ...y#L31 def get_sinusoid_encoding_table(n_position, d_hid):     """Sinusoid position encoding table"""     ...

[View in documentation](modeling_videomae.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...from copy import deepcopy from dataclasses import dataclass from typing import Optional  import numpy as np i...

[View in documentation](modeling_videomae.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...bc import Callable from copy import deepcopy from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modeling_videomae.py_docs.md)

### `decoder_config`

Occurrences: 7

Context: ...nfig.tubelet_size * config.patch_size**2          decoder_config = deepcopy(config)         decoder_config.hidden_...

[View in documentation](modeling_videomae.py_docs.md)

### `decoder_hidden_size`

Occurrences: 8

Context: ...nfig)         decoder_config.hidden_size = config.decoder_hidden_size         decoder_config.num_hidden_layers = config...

[View in documentation](modeling_videomae.py_docs.md)

### `decoder_intermediate_size`

Occurrences: 1

Context: ...        decoder_config.intermediate_size = config.decoder_intermediate_size         self.decoder_layers = nn.ModuleList(     ...

[View in documentation](modeling_videomae.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ...e = config.decoder_intermediate_size         self.decoder_layers = nn.ModuleList(             [VideoMAELayer(decod...

[View in documentation](modeling_videomae.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 1

Context: ...      decoder_config.num_attention_heads = config.decoder_num_attention_heads         decoder_config.intermediate_size = config...

[View in documentation](modeling_videomae.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 2

Context: ...        decoder_config.num_hidden_layers = config.decoder_num_hidden_layers         decoder_config.num_attention_heads = conf...

[View in documentation](modeling_videomae.py_docs.md)

### `decoder_num_labels`

Occurrences: 3

Context: ...eoMAEConfig):         super().__init__()          decoder_num_labels = config.num_channels * config.tubelet_size * con...

[View in documentation](modeling_videomae.py_docs.md)

### `decoder_outputs`

Occurrences: 2

Context: ..., num_channels * patch_size * patch_size]         decoder_outputs: VideoMAEDecoderOutput = self.decoder(x_full, pos...

[View in documentation](modeling_videomae.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ... collections.abc import Callable from copy import deepcopy from dataclasses import dataclass from typing imp...

[View in documentation](modeling_videomae.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...ion_heads * self.attention_head_size         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_videomae.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_videomae.py_docs.md)

### `eating_spaghetti`

Occurrences: 2

Context: ...   ...     repo_id="nielsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset"         ... )          ...

[View in documentation](modeling_videomae.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...e)         [1, 1568, 768]         ```"""          embedding_output = self.embeddings(pixel_values, bool_masked_pos) ...

[View in documentation](modeling_videomae.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_videomae.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...mbeddings(pixel_values, bool_masked_pos)          encoder_outputs: BaseModelOutput = self.encoder(embedding_output)...

[View in documentation](modeling_videomae.py_docs.md)

### `encoder_to_decoder`

Occurrences: 2

Context: ...lf.videomae = VideoMAEModel(config)          self.encoder_to_decoder = nn.Linear(config.hidden_size, config.decoder_hi...

[View in documentation](modeling_videomae.py_docs.md)

### `expanded_position_embeddings`

Occurrences: 5

Context: ...ror("One must provided a boolean mask ")          expanded_position_embeddings = self.position_embeddings.expand(batch_size, -1,...

[View in documentation](modeling_videomae.py_docs.md)

### `fc_norm`

Occurrences: 3

Context: ...l(config)          # Classifier head         self.fc_norm = nn.LayerNorm(config.hidden_size) if config.use_...

[View in documentation](modeling_videomae.py_docs.md)

### `forward`

Occurrences: 14

Context: ...idden_size)         self.config = config      def forward(self, pixel_values, bool_masked_pos):         # c...

[View in documentation](modeling_videomae.py_docs.md)

### `frames_norm`

Occurrences: 2

Context: ...standard deviation is about 0.08.                 frames_norm = (frames - frames.mean(dim=-2, keepdim=True)) / ...

[View in documentation](modeling_videomae.py_docs.md)

### `from`

Occurrences: 27

Context: ...ed autoencoder) model."""  import collections.abc from collections.abc import Callable from copy import ...

[View in documentation](modeling_videomae.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...     >>> video_processor = VideoMAEVideoProcessor.from_pretrained("MCG-NJU/videomae-base")         >>> model = Vide...

[View in documentation](modeling_videomae.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_videomae.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...videomae import VideoMAEConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_videomae.py_docs.md)

### `get_position_angle_vec`

Occurrences: 2

Context: ...TODO: make it with torch instead of numpy     def get_position_angle_vec(position):         return [position / np.power(10...

[View in documentation](modeling_videomae.py_docs.md)

### `get_sinusoid_encoding_table`

Occurrences: 3

Context: ...pytorch/blob/master/transformer/Models.py#L31 def get_sinusoid_encoding_table(n_position, d_hid):     """Sinusoid position enco...

[View in documentation](modeling_videomae.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(self, hidden_states: tor...

[View in documentation](modeling_videomae.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...oMAEModel         >>> from huggingface_hub import hf_hub_download          >>> # replace this with your own video f...

[View in documentation](modeling_videomae.py_docs.md)

### `hid_j`

Occurrences: 2

Context: ...:         return [position / np.power(10000, 2 * (hid_j // 2) / d_hid) for hid_j in range(d_hid)]      si...

[View in documentation](modeling_videomae.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_videomae.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...en_size)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_videomae.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ..._sinusoid_encoding_table(self.num_patches, config.hidden_size)         self.config = config      def forward(se...

[View in documentation](modeling_videomae.py_docs.md)

### `hidden_states`

Occurrences: 53

Context: ...   logits: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_videomae.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         hidden_states_norm = self.layernorm_before(hidden_states)         at...

[View in documentation](modeling_videomae.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...MAEVideoProcessor, VideoMAEModel         >>> from huggingface_hub import hf_hub_download          >>> # replace thi...

[View in documentation](modeling_videomae.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...(0, 256, (num_frames, 3, 224, 224)))          >>> image_processor = AutoImageProcessor.from_pretrained("MCG-NJU/vid...

[View in documentation](modeling_videomae.py_docs.md)

### `image_size`

Occurrences: 18

Context: ...elf, config):         super().__init__()          image_size = config.image_size         patch_size = config.p...

[View in documentation](modeling_videomae.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...         self.projection = nn.Conv3d(             in_channels=num_channels,             out_channels=hidden_siz...

[View in documentation](modeling_videomae.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ideomae"     main_input_name = "pixel_values"     input_modalities = "video"     supports_gradient_checkpointing = T...

[View in documentation](modeling_videomae.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_videomae.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_videomae.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_videomae.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False          self.query = nn.Linear(config.hi...

[View in documentation](modeling_videomae.py_docs.md)

### `k_bias`

Occurrences: 2

Context: ...ize, seq_length, _ = hidden_states.shape          k_bias = torch.zeros_like(self.v_bias, requires_grad=Fal...

[View in documentation](modeling_videomae.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...            out_channels=hidden_size,             kernel_size=(self.tubelet_size, patch_size[0], patch_size[1])...

[View in documentation](modeling_videomae.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ght=self.query.weight, bias=self.q_bias)          key_layer = keys.view(batch_size, -1, self.num_attention_he...

[View in documentation](modeling_videomae.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...le(hidden_states)          return BaseModelOutput(last_hidden_state=hidden_states)   @auto_docstring class VideoMAEPr...

[View in documentation](modeling_videomae.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...   ...     outputs = model(**inputs)          >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_videomae.py_docs.md)

### `layer_module`

Occurrences: 4

Context: ... torch.Tensor) -> BaseModelOutput:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_videomae.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_videomae.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_videomae.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_videomae.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...self.output = VideoMAEOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_videomae.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...s].reshape(batch_size, -1, num_channels)          loss_fct = MSELoss()         loss = loss_fct(logits, label...

[View in documentation](modeling_videomae.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config, **kwargs)          r...

[View in documentation](modeling_videomae.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...oMAEConfig     base_model_prefix = "videomae"     main_input_name = "pixel_values"     input_modalities = "video"  ...

[View in documentation](modeling_videomae.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ...fig.decoder_hidden_size, bias=False)         self.mask_token = nn.Parameter(torch.zeros(1, 1, config.decoder_h...

[View in documentation](modeling_videomae.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_videomae.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...SELoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_videomae.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput fro...

[View in documentation](modeling_videomae.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...rt BaseModelOutput, ImageClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_videomae.py_docs.md)

### `modeling_vit`

Occurrences: 6

Context: ...ion_probs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->VideoMAE class VideoMAESe...

[View in documentation](modeling_videomae.py_docs.md)

### `n_position`

Occurrences: 2

Context: ...mer/Models.py#L31 def get_sinusoid_encoding_table(n_position, d_hid):     """Sinusoid position encoding table"...

[View in documentation](modeling_videomae.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_videomae.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...        >>> # forward pass         >>> with torch.no_grad():         ...     outputs = model(**inputs)     ...

[View in documentation](modeling_videomae.py_docs.md)

### `norm_pix_loss`

Occurrences: 2

Context: ...self.config.patch_size             if self.config.norm_pix_loss:                 # step 1: split up dimensions (t...

[View in documentation](modeling_videomae.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_videomae.py_docs.md)

### `num_channels`

Occurrences: 29

Context: ...tTensor` of shape `(batch_size, patch_size ** 2 * num_channels)`):         Pixel reconstruction logits.     """ ...

[View in documentation](modeling_videomae.py_docs.md)

### `num_frames`

Occurrences: 11

Context: ...ule turns a batch of videos of shape (batch_size, num_frames, num_channels,     height, width) into a tensor o...

[View in documentation](modeling_videomae.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...List([VideoMAELayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_videomae.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...):         super().__init__(config)          self.num_labels = config.num_labels         self.videomae = Video...

[View in documentation](modeling_videomae.py_docs.md)

### `num_masked_patches`

Occurrences: 1

Context: ...n + pos_emb_mask], dim=1)          # [batch_size, num_masked_patches, num_channels * patch_size * patch_size]         ...

[View in documentation](modeling_videomae.py_docs.md)

### `num_patches`

Occurrences: 8

Context: ...gs = VideoMAEPatchEmbeddings(config)         self.num_patches = self.patch_embeddings.num_patches         # fix...

[View in documentation](modeling_videomae.py_docs.md)

### `num_patches_per_frame`

Occurrences: 2

Context: ...o, return_tensors="pt").pixel_values          >>> num_patches_per_frame = (model.config.image_size // model.config.patch_...

[View in documentation](modeling_videomae.py_docs.md)

### `num_visible_patches`

Occurrences: 1

Context: ..._decoder(sequence_output)          # [batch_size, num_visible_patches, decoder_hidden_size]         batch_size, _, num_...

[View in documentation](modeling_videomae.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ort dataclass from typing import Optional  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_videomae.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...            in_channels=num_channels,             out_channels=hidden_size,             kernel_size=(self.tubele...

[View in documentation](modeling_videomae.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...config):         super().__init__()          self.patch_embeddings = VideoMAEPatchEmbeddings(config)         self.nu...

[View in documentation](modeling_videomae.py_docs.md)

### `patch_size`

Occurrences: 51

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, patch_size ** 2 * num_channels)`):         Pixel reconstruct...

[View in documentation](modeling_videomae.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...      self.config = config      def forward(self, pixel_values, bool_masked_pos):         # create patch embeddi...

[View in documentation](modeling_videomae.py_docs.md)

### `pos_emb_mask`

Occurrences: 3

Context: ...os].reshape(batch_size, -1, num_channels)         pos_emb_mask = expanded_position_embeddings[bool_masked_pos].r...

[View in documentation](modeling_videomae.py_docs.md)

### `pos_emb_visible`

Occurrences: 2

Context: ...to(device=pixel_values.device, copy=True)         pos_emb_visible = expanded_position_embeddings[~bool_masked_pos]....

[View in documentation](modeling_videomae.py_docs.md)

### `pos_i`

Occurrences: 2

Context: ...sinusoid_table = np.array([get_position_angle_vec(pos_i) for pos_i in range(n_position)])     sinusoid_ta...

[View in documentation](modeling_videomae.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...es         # fixed sin-cos embedding         self.position_embeddings = get_sinusoid_encoding_table(self.num_patches, c...

[View in documentation](modeling_videomae.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_videomae.py_docs.md)

### `predicted_label`

Occurrences: 2

Context: ...s one of the 400 Kinetics-400 classes         >>> predicted_label = logits.argmax(-1).item()         >>> print(mode...

[View in documentation](modeling_videomae.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_videomae.py_docs.md)

### `q_bias`

Occurrences: 4

Context: ...se)          if config.qkv_bias:             self.q_bias = nn.Parameter(torch.zeros(self.all_head_size))  ...

[View in documentation](modeling_videomae.py_docs.md)

### `qkv_bias`

Occurrences: 1

Context: ...elf.all_head_size, bias=False)          if config.qkv_bias:             self.q_bias = nn.Parameter(torch.zer...

[View in documentation](modeling_videomae.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...self.attention_head_size).transpose(1, 2)         query_layer = queries.view(batch_size, -1, self.num_attention...

[View in documentation](modeling_videomae.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...>>> video_path = hf_hub_download(         ...     repo_id="nielsr/video-demo", filename="eating_spaghetti.m...

[View in documentation](modeling_videomae.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...lsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset"         ... )          >>> video_proces...

[View in documentation](modeling_videomae.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...e          k_bias = torch.zeros_like(self.v_bias, requires_grad=False) if self.q_bias is not None else None      ...

[View in documentation](modeling_videomae.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...         >>> inputs = video_processor(video_path, return_tensors="pt")          >>> # forward pass         >>> wit...

[View in documentation](modeling_videomae.py_docs.md)

### `return_token_num`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, return_token_num: int):         # Apply transformer layers        ...

[View in documentation](modeling_videomae.py_docs.md)

### `self_attn_output`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_attn_output, _ = self.attention(hidden_states)         output...

[View in documentation](modeling_videomae.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...eight, width) into a tensor of shape (batch_size, seq_len, hidden_size) to be consumed by a Transformer enc...

[View in documentation](modeling_videomae.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = VideoMAEAttention(co...

[View in documentation](modeling_videomae.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...[torch.Tensor, torch.Tensor]:         batch_size, seq_length, _ = hidden_states.shape          k_bias = torch....

[View in documentation](modeling_videomae.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...ed_pos (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optional*):             Boolean masked positi...

[View in documentation](modeling_videomae.py_docs.md)

### `sequence_output`

Occurrences: 12

Context: ...elOutput = self.encoder(embedding_output)         sequence_output = encoder_outputs.last_hidden_state         if se...

[View in documentation](modeling_videomae.py_docs.md)

### `sinusoid_table`

Occurrences: 6

Context: ..._j // 2) / d_hid) for hid_j in range(d_hid)]      sinusoid_table = np.array([get_position_angle_vec(pos_i) for pos...

[View in documentation](modeling_videomae.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "video"     supports_gradient_checkpointing = True     _no_split_modules = ["VideoMAEEmbeddin...

[View in documentation](modeling_videomae.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...eddings.patch_embeddings      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_videomae.py_docs.md)

### `torch`

Occurrences: 61

Context: ...typing import Optional  import numpy as np import torch from torch import nn from torch.nn import MSELoss...

[View in documentation](modeling_videomae.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn import MSELoss  from ...activations import ACT2FN...

[View in documentation](modeling_videomae.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...e(1, 2)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_videomae.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...e(1, 2)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_videomae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTAttention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTAttention with ViT->VideoMAE class VideoMAEAttention(nn.Mod...

[View in documentation](modeling_videomae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEncoder`

Occurrences: 1

Context: ...tes)          return layer_output   # Copied from transformers.models.vit.modeling_vit.ViTEncoder with ViT->VideoMAE class VideoMAEEncoder(nn.Modul...

[View in documentation](modeling_videomae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTIntermediate`

Occurrences: 1

Context: ...den_states)         return output   # Copied from transformers.models.vit.modeling_vit.ViTIntermediate ViT->VideoMAE class VideoMAEIntermediate(nn.Modul...

[View in documentation](modeling_videomae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTLayer`

Occurrences: 1

Context: ...nsor         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTLayer with ViT->VideoMAE,VIT->VIDEOMAE class VideoMAELa...

[View in documentation](modeling_videomae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTOutput ViT->VideoMAE class VideoMAEOutput(nn.Module):   ...

[View in documentation](modeling_videomae.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfOutput`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->VideoMAE class VideoMAESelfOutput(nn.Mo...

[View in documentation](modeling_videomae.py_docs.md)

### `tubelet_size`

Occurrences: 26

Context: ...he number of patches) equals (number of frames // tubelet_size) * (height // patch_size) * (width //     patch_s...

[View in documentation](modeling_videomae.py_docs.md)

### `type_as`

Occurrences: 2

Context: ... = embeddings + self.position_embeddings.detach().type_as(embeddings).to(             device=embeddings.dev...

[View in documentation](modeling_videomae.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t deepcopy from dataclasses import dataclass from typing import Optional  import numpy as np import torch ...

[View in documentation](modeling_videomae.py_docs.md)

### `use_mean_pooling`

Occurrences: 2

Context: ...oder = VideoMAEEncoder(config)          if config.use_mean_pooling:             self.layernorm = None         else: ...

[View in documentation](modeling_videomae.py_docs.md)

### `v_bias`

Occurrences: 4

Context: ...torch.zeros(self.all_head_size))             self.v_bias = nn.Parameter(torch.zeros(self.all_head_size))  ...

[View in documentation](modeling_videomae.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...self.attention_head_size).transpose(1, 2)         value_layer = values.view(batch_size, -1, self.num_attention_...

[View in documentation](modeling_videomae.py_docs.md)

### `video_path`

Occurrences: 4

Context: ...replace this with your own video file         >>> video_path = hf_hub_download(         ...     repo_id="niels...

[View in documentation](modeling_videomae.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...", repo_type="dataset"         ... )          >>> video_processor = VideoMAEVideoProcessor.from_pretrained("MCG-NJU...

[View in documentation](modeling_videomae.py_docs.md)

### `videos_patch`

Occurrences: 4

Context: ... H//ps * W//ps, ts * ps * ps * C)                 videos_patch = frames_norm.view(                     batch_siz...

[View in documentation](modeling_videomae.py_docs.md)

### `x_full`

Occurrences: 2

Context: ...h_size, num_patches, decoder_hidden_size]         x_full = torch.cat([sequence_output + pos_emb_visible, s...

[View in documentation](modeling_videomae.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ..., _ = hidden_states.shape          k_bias = torch.zeros_like(self.v_bias, requires_grad=False) if self.q_bias ...

[View in documentation](modeling_videomae.py_docs.md)

