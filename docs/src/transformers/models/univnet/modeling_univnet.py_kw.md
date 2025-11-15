# Keywords: modeling_univnet.py

**File**: `src/transformers/models/univnet/modeling_univnet.py`
**Keywords extracted**: 125

---

## Keyword Index

### `BoolTensor`

Occurrences: 1

Context: ... randomly generated.         padding_mask (`torch.BoolTensor`, *optional*):             Mask indicating which ...

[View in documentation](modeling_univnet.py_docs.md)

### `FloatTensor`

Occurrences: 23

Context: ...tput(ModelOutput):     r"""     waveforms (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_univnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_univnet.py_docs.md)

### `KernelPredictor`

Occurrences: 1

Context: ...LVCs) in each UnivNet LVCBlock.      Based on the KernelPredictor implementation in     [maum-ai/univnet](https://g...

[View in documentation](modeling_univnet.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ... torch import nn  from ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_univnet.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...adding=2, bias=True)          self.resblocks = nn.ModuleList([UnivNetKernelPredictorResidualBlock(config) for ...

[View in documentation](modeling_univnet.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_univnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ... import ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_univnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch UnivNetModel model."""  from dataclasses import d...

[View in documentation](modeling_univnet.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...       # Initialize location-variable convolution ResNet Blocks.         num_layers = len(config.resblock_...

[View in documentation](modeling_univnet.py_docs.md)

### `UnivNet`

Occurrences: 3

Context: ... variable     convolutional layers (LVCs) in each UnivNet LVCBlock.      Based on the KernelPredictor imple...

[View in documentation](modeling_univnet.py_docs.md)

### `UnivNetConfig`

Occurrences: 11

Context: ...tring, logging from .configuration_univnet import UnivNetConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_univnet.py_docs.md)

### `UnivNetFeatureExtractor`

Occurrences: 3

Context: ...  ```python          >>> from transformers import UnivNetFeatureExtractor, UnivNetModel          >>> from datasets import l...

[View in documentation](modeling_univnet.py_docs.md)

### `UnivNetKernelPredictor`

Occurrences: 3

Context: ...  nn.utils.remove_weight_norm(self.conv2)   class UnivNetKernelPredictor(nn.Module):     """     Implementation of the ker...

[View in documentation](modeling_univnet.py_docs.md)

### `UnivNetKernelPredictorResidualBlock`

Occurrences: 2

Context: ...ngths: Optional[torch.FloatTensor] = None   class UnivNetKernelPredictorResidualBlock(nn.Module):     """     Implementation of the res...

[View in documentation](modeling_univnet.py_docs.md)

### `UnivNetLvcBlock`

Occurrences: 2

Context: ...   nn.utils.remove_weight_norm(self.conv)   class UnivNetLvcBlock(nn.Module):     """     Implementation of the loc...

[View in documentation](modeling_univnet.py_docs.md)

### `UnivNetLvcResidualBlock`

Occurrences: 2

Context: ....utils.remove_weight_norm(self.bias_conv)   class UnivNetLvcResidualBlock(nn.Module):     """     Implementation of the loc...

[View in documentation](modeling_univnet.py_docs.md)

### `UnivNetModel`

Occurrences: 11

Context: ...s and # limitations under the License. """PyTorch UnivNetModel model."""  from dataclasses import dataclass from...

[View in documentation](modeling_univnet.py_docs.md)

### `UnivNetModelOutput`

Occurrences: 3

Context: ...y [`UnivNetModel.batch_decode`]).     """ ) class UnivNetModelOutput(ModelOutput):     r"""     waveforms (`torch.Floa...

[View in documentation](modeling_univnet.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... != (kernel_length * hop_size):             raise ValueError(                 f"Dim 2 of `hidden_states` shoul...

[View in documentation](modeling_univnet.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...ig for the `UnivNetModel` model.     """      def __init__(         self,         config: UnivNetConfig,    ...

[View in documentation](modeling_univnet.py_docs.md)

### `apply_weight_norm`

Occurrences: 9

Context: ...         return hidden_states + residual      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm...

[View in documentation](modeling_univnet.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_univnet import UnivN...

[View in documentation](modeling_univnet.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...that the padding can be removed by [`UnivNetModel.batch_decode`]).     """ ) class UnivNetModelOutput(ModelOutpu...

[View in documentation](modeling_univnet.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ..."""     waveforms (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):         Batched 1D (mono-cha...

[View in documentation](modeling_univnet.py_docs.md)

### `bias_channels`

Occurrences: 2

Context: ...el_size * self.conv_layers         )         self.bias_channels = self.conv_out_channels * self.conv_layers      ...

[View in documentation](modeling_univnet.py_docs.md)

### `bias_conv`

Occurrences: 4

Context: ...padding=padding, bias=True         )         self.bias_conv = nn.Conv1d(             self.resnet_hidden_chann...

[View in documentation](modeling_univnet.py_docs.md)

### `bias_hidden_states`

Occurrences: 2

Context: ..._states = self.kernel_conv(hidden_states)         bias_hidden_states = self.bias_conv(hidden_states)          # Reshap...

[View in documentation](modeling_univnet.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...e extractor's sampling rate.          >>> ds = ds.cast_column("audio", Audio(sampling_rate=feature_extractor.sa...

[View in documentation](modeling_univnet.py_docs.md)

### `cond_channels`

Occurrences: 1

Context: ..., seq_length)         # spectrogram: (batch_size, cond_channels, cond_length)         hidden_states = nn.function...

[View in documentation](modeling_univnet.py_docs.md)

### `cond_hop_length`

Occurrences: 2

Context: ...ig.resblock_dilation_sizes[layer_id]         self.cond_hop_length = lvc_hop_size         self.leaky_relu_slope = co...

[View in documentation](modeling_univnet.py_docs.md)

### `cond_length`

Occurrences: 1

Context: ...       # spectrogram: (batch_size, cond_channels, cond_length)         hidden_states = nn.functional.leaky_relu...

[View in documentation](modeling_univnet.py_docs.md)

### `configuration_univnet`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_univnet import UnivNetConfig   logger = logging.get_logge...

[View in documentation](modeling_univnet.py_docs.md)

### `conv_in_channels`

Occurrences: 4

Context: ...,     ):         super().__init__()          self.conv_in_channels = config.model_hidden_channels         self.conv_...

[View in documentation](modeling_univnet.py_docs.md)

### `conv_kernel_size`

Occurrences: 7

Context: ...     Config for the `UnivNetModel` model.         conv_kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](modeling_univnet.py_docs.md)

### `conv_layers`

Occurrences: 10

Context: ...er kernels (convolutional weight tensor).         conv_layers (`int`, *optional*, defaults to 4):             T...

[View in documentation](modeling_univnet.py_docs.md)

### `conv_out_channels`

Occurrences: 7

Context: ...nnels = config.model_hidden_channels         self.conv_out_channels = 2 * config.model_hidden_channels         self.c...

[View in documentation](modeling_univnet.py_docs.md)

### `conv_post`

Occurrences: 4

Context: ...num_layers)             ]         )          self.conv_post = nn.Conv1d(config.model_hidden_channels, 1, 7, p...

[View in documentation](modeling_univnet.py_docs.md)

### `conv_pre`

Occurrences: 4

Context: ...elu_slope = config.leaky_relu_slope          self.conv_pre = nn.Conv1d(             config.model_in_channels...

[View in documentation](modeling_univnet.py_docs.md)

### `convt_pre`

Occurrences: 4

Context: ...lf.num_blocks = len(self.dilations)          self.convt_pre = nn.ConvTranspose1d(             self.hidden_cha...

[View in documentation](modeling_univnet.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Output class for the [`UnivNetModel`], wh...

[View in documentation](modeling_univnet.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...h UnivNetModel model."""  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_univnet.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... License. """PyTorch UnivNetModel model."""  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_univnet.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...tFeatureExtractor, UnivNetModel          >>> from datasets import load_dataset, Audio           >>> model = ...

[View in documentation](modeling_univnet.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ... = config.kernel_predictor_conv_size         self.dropout_prob = config.kernel_predictor_dropout         self.le...

[View in documentation](modeling_univnet.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...from_pretrained("dg845/univnet-dev")          >>> feature_extractor = UnivNetFeatureExtractor.from_pretrained("dg845/...

[View in documentation](modeling_univnet.py_docs.md)

### `forward`

Occurrences: 5

Context: ...kernel_size, padding=padding, bias=True)      def forward(self, hidden_states: torch.FloatTensor):         ...

[View in documentation](modeling_univnet.py_docs.md)

### `from`

Occurrences: 9

Context: ...r the License. """PyTorch UnivNetModel model."""  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_univnet.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...dataset, Audio           >>> model = UnivNetModel.from_pretrained("dg845/univnet-dev")          >>> feature_extract...

[View in documentation](modeling_univnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_univnet import UnivNetConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_univnet.py_docs.md)

### `hidden_channels`

Occurrences: 9

Context: ...t,     ):         super().__init__()         self.hidden_channels = config.model_hidden_channels         self.kerne...

[View in documentation](modeling_univnet.py_docs.md)

### `hidden_states`

Occurrences: 80

Context: ...adding=padding, bias=True)      def forward(self, hidden_states: torch.FloatTensor):         # hidden_states shou...

[View in documentation](modeling_univnet.py_docs.md)

### `hop_length`

Occurrences: 4

Context: ...ayers = len(config.resblock_stride_sizes)         hop_length = 1         hop_lengths = []         for stride i...

[View in documentation](modeling_univnet.py_docs.md)

### `hop_lengths`

Occurrences: 3

Context: ...lock_stride_sizes)         hop_length = 1         hop_lengths = []         for stride in config.resblock_stride...

[View in documentation](modeling_univnet.py_docs.md)

### `hop_size`

Occurrences: 17

Context: ...   def forward(self, hidden_states, kernel, bias, hop_size=256):         residual = hidden_states         hi...

[View in documentation](modeling_univnet.py_docs.md)

### `in_channels`

Occurrences: 9

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, in_channels, in_length)`):                 The input sequence...

[View in documentation](modeling_univnet.py_docs.md)

### `in_length`

Occurrences: 7

Context: ....FloatTensor` of shape `(batch_size, in_channels, in_length)`):                 The input sequence of shape (...

[View in documentation](modeling_univnet.py_docs.md)

### `input_channels`

Occurrences: 2

Context: ... input spectrogram should have shape (batch_size, input_channels,         seq_length).          Args:             ...

[View in documentation](modeling_univnet.py_docs.md)

### `input_conv`

Occurrences: 4

Context: ... (self.resnet_kernel_size - 1) // 2          self.input_conv = nn.Conv1d(self.resnet_in_channels, self.resnet_...

[View in documentation](modeling_univnet.py_docs.md)

### `input_features`

Occurrences: 15

Context: ...     config: UnivNetConfig     main_input_name = "input_features"     input_modalities = "audio"      def __init__...

[View in documentation](modeling_univnet.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...Config     main_input_name = "input_features"     input_modalities = "audio"      def __init__(self, config: UnivNet...

[View in documentation](modeling_univnet.py_docs.md)

### `instead`

Occurrences: 1

Context: ...ether to return a [`~utils.ModelOutput`] subclass instead of a plain tuple.          Example:           ```...

[View in documentation](modeling_univnet.py_docs.md)

### `kernel_channels`

Occurrences: 2

Context: ...     self.conv_layers = conv_layers          self.kernel_channels = (             self.conv_in_channels * self.conv...

[View in documentation](modeling_univnet.py_docs.md)

### `kernel_conv`

Occurrences: 4

Context: ...) for _ in range(self.num_blocks)])          self.kernel_conv = nn.Conv1d(             self.resnet_hidden_chann...

[View in documentation](modeling_univnet.py_docs.md)

### `kernel_hidden_states`

Occurrences: 2

Context: ... hidden_states = resblock(hidden_states)          kernel_hidden_states = self.kernel_conv(hidden_states)         bias_hi...

[View in documentation](modeling_univnet.py_docs.md)

### `kernel_length`

Occurrences: 11

Context: ...tch_size, in_channels, out_channels, kernel_size, kernel_length)`):                 The local convolution kernel ...

[View in documentation](modeling_univnet.py_docs.md)

### `kernel_predictor`

Occurrences: 4

Context: ..._padding=self.stride % 2,         )          self.kernel_predictor = UnivNetKernelPredictor(config, self.kernel_size...

[View in documentation](modeling_univnet.py_docs.md)

### `kernel_predictor_conv_size`

Occurrences: 2

Context: ...del_in_channels         self.kernel_size = config.kernel_predictor_conv_size         self.dropout_prob = config.kernel_predict...

[View in documentation](modeling_univnet.py_docs.md)

### `kernel_predictor_dropout`

Occurrences: 1

Context: ...ctor_conv_size         self.dropout_prob = config.kernel_predictor_dropout         self.leaky_relu_slope = config.leaky_relu...

[View in documentation](modeling_univnet.py_docs.md)

### `kernel_predictor_hidden_channels`

Occurrences: 1

Context: ...bins         self.resnet_hidden_channels = config.kernel_predictor_hidden_channels         self.resnet_kernel_size = config.kernel_p...

[View in documentation](modeling_univnet.py_docs.md)

### `kernel_predictor_num_blocks`

Occurrences: 1

Context: ...dictor_conv_size         self.num_blocks = config.kernel_predictor_num_blocks          self.leaky_relu_slope = config.leaky_rel...

[View in documentation](modeling_univnet.py_docs.md)

### `kernel_size`

Occurrences: 20

Context: ....channels = config.model_in_channels         self.kernel_size = config.kernel_predictor_conv_size         self....

[View in documentation](modeling_univnet.py_docs.md)

### `layer_id`

Occurrences: 6

Context: ...     Config for the `UnivNetModel` model.         layer_id (`int`):             An integer corresponding to ...

[View in documentation](modeling_univnet.py_docs.md)

### `leaky_relu`

Occurrences: 7

Context: ...den_states)         hidden_states = nn.functional.leaky_relu(hidden_states, self.leaky_relu_slope)         hid...

[View in documentation](modeling_univnet.py_docs.md)

### `leaky_relu_slope`

Occurrences: 17

Context: ...ob = config.kernel_predictor_dropout         self.leaky_relu_slope = config.leaky_relu_slope          padding = (sel...

[View in documentation](modeling_univnet.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...       >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")          >>> # Res...

[View in documentation](modeling_univnet.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...r, UnivNetModel          >>> from datasets import load_dataset, Audio           >>> model = UnivNetModel.from_pr...

[View in documentation](modeling_univnet.py_docs.md)

### `location_variable_convolution`

Occurrences: 2

Context: ...lf.leaky_relu_slope)         hidden_states = self.location_variable_convolution(hidden_states, kernel, bias, hop_size=hop_size)  ...

[View in documentation](modeling_univnet.py_docs.md)

### `lvc_hop_size`

Occurrences: 4

Context: ...g.resblock_stride_sizes) - 1)` inclusive.         lvc_hop_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](modeling_univnet.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: UnivNetConfig     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modeling_univnet.py_docs.md)

### `memory_format`

Occurrences: 2

Context: ...   output_hidden_states = output_hidden_states.to(memory_format=torch.channels_last_3d)         bias = bias.unsqu...

[View in documentation](modeling_univnet.py_docs.md)

### `model_hidden_channels`

Occurrences: 6

Context: ..._init__()          self.conv_in_channels = config.model_hidden_channels         self.conv_out_channels = 2 * config.model...

[View in documentation](modeling_univnet.py_docs.md)

### `model_in_channels`

Occurrences: 5

Context: ...super().__init__()         self.channels = config.model_in_channels         self.kernel_size = config.kernel_predicto...

[View in documentation](modeling_univnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...Union  import torch from torch import nn  from ...modeling_outputs import ModelOutput from ...modeling_utils import ...

[View in documentation](modeling_univnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...om ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_univnet.py_docs.md)

### `noise_sequence`

Occurrences: 15

Context: ...       input_features: torch.FloatTensor,         noise_sequence: Optional[torch.FloatTensor] = None,         padd...

[View in documentation](modeling_univnet.py_docs.md)

### `noise_sequence_batch_size`

Occurrences: 7

Context: ...evice=input_features.device             )         noise_sequence_batch_size = noise_sequence.shape[0]          if spectrogram...

[View in documentation](modeling_univnet.py_docs.md)

### `noise_sequence_batched`

Occurrences: 2

Context: ...       if noise_sequence is not None:             noise_sequence_batched = noise_sequence.dim() == 3             if not no...

[View in documentation](modeling_univnet.py_docs.md)

### `noise_sequence_shape`

Occurrences: 2

Context: ...   # Randomly generate noise_sequence             noise_sequence_shape = (spectrogram_batch_size, spectrogram_length, se...

[View in documentation](modeling_univnet.py_docs.md)

### `num_blocks`

Occurrences: 5

Context: ... = config.kernel_predictor_conv_size         self.num_blocks = config.kernel_predictor_num_blocks          sel...

[View in documentation](modeling_univnet.py_docs.md)

### `num_kernels`

Occurrences: 1

Context: ...):         super().__init__(config)          self.num_kernels = len(config.resblock_kernel_sizes)         self....

[View in documentation](modeling_univnet.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...ation-variable convolution ResNet Blocks.         num_layers = len(config.resblock_stride_sizes)         hop_l...

[View in documentation](modeling_univnet.py_docs.md)

### `num_mel_bins`

Occurrences: 1

Context: ..._layers          self.resnet_in_channels = config.num_mel_bins         self.resnet_hidden_channels = config.kern...

[View in documentation](modeling_univnet.py_docs.md)

### `out_channels`

Occurrences: 7

Context: ....FloatTensor` of shape `(batch_size, in_channels, out_channels, kernel_size, kernel_length)`):                 T...

[View in documentation](modeling_univnet.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...ocal convolution kernel to hidden_states.         output_hidden_states = torch.einsum("bildsk,biokl->bolsd", hidden_stat...

[View in documentation](modeling_univnet.py_docs.md)

### `output_padding`

Occurrences: 1

Context: ...g=self.stride // 2 + self.stride % 2,             output_padding=self.stride % 2,         )          self.kernel_p...

[View in documentation](modeling_univnet.py_docs.md)

### `padding_mask`

Occurrences: 10

Context: ...ence: Optional[torch.FloatTensor] = None,         padding_mask: Optional[torch.FloatTensor] = None,         gene...

[View in documentation](modeling_univnet.py_docs.md)

### `padding_mask_batch_size`

Occurrences: 3

Context: ...ding_mask = padding_mask.unsqueeze(0)             padding_mask_batch_size = padding_mask.shape[0]             if padding_ma...

[View in documentation](modeling_univnet.py_docs.md)

### `padding_mode`

Occurrences: 2

Context: ...     stride=1,             padding=3,             padding_mode="reflect",         )          # Initialize locati...

[View in documentation](modeling_univnet.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_univnet.py_docs.md)

### `remove_weight_norm`

Occurrences: 18

Context: ...f.conv1)         weight_norm(self.conv2)      def remove_weight_norm(self):         nn.utils.remove_weight_norm(self.c...

[View in documentation](modeling_univnet.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 1

Context: ...e_sizes[layer_id]         self.dilations = config.resblock_dilation_sizes[layer_id]         self.cond_hop_length = lvc_hop_...

[View in documentation](modeling_univnet.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 2

Context: ...hidden_channels         self.kernel_size = config.resblock_kernel_sizes[layer_id]         self.stride = config.resblock_s...

[View in documentation](modeling_univnet.py_docs.md)

### `resblock_stride_sizes`

Occurrences: 4

Context: ...s should be between 0 and             `len(config.resblock_stride_sizes) - 1)` inclusive.         lvc_hop_size (`int`, *o...

[View in documentation](modeling_univnet.py_docs.md)

### `resnet_hidden_channels`

Occurrences: 4

Context: ...et_in_channels = config.num_mel_bins         self.resnet_hidden_channels = config.kernel_predictor_hidden_channels        ...

[View in documentation](modeling_univnet.py_docs.md)

### `resnet_in_channels`

Occurrences: 2

Context: ...onv_out_channels * self.conv_layers          self.resnet_in_channels = config.num_mel_bins         self.resnet_hidden_...

[View in documentation](modeling_univnet.py_docs.md)

### `resnet_kernel_size`

Occurrences: 4

Context: ...fig.kernel_predictor_hidden_channels         self.resnet_kernel_size = config.kernel_predictor_conv_size         self....

[View in documentation](modeling_univnet.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...erator: Optional[torch.Generator] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple[torc...

[View in documentation](modeling_univnet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...], sampling_rate=ds[0]["audio"]["sampling_rate"], return_tensors="pt"          ... )          >>> audio = model(**...

[View in documentation](modeling_univnet.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ....          >>> ds = ds.cast_column("audio", Audio(sampling_rate=feature_extractor.sampling_rate))          >>> in...

[View in documentation](modeling_univnet.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...n_states should have shape (batch_size, channels, seq_length)         residual = hidden_states         hidden_...

[View in documentation](modeling_univnet.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...forms (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):         Batched 1D (mono-channel) output audi...

[View in documentation](modeling_univnet.py_docs.md)

### `spectrogram_batch_size`

Occurrences: 10

Context: ...ut_features = input_features.unsqueeze(0)         spectrogram_batch_size, spectrogram_length, _ = input_features.shape    ...

[View in documentation](modeling_univnet.py_docs.md)

### `spectrogram_batched`

Occurrences: 2

Context: ... sizes for noise_sequence and spectrogram         spectrogram_batched = input_features.dim() == 3         if not spectr...

[View in documentation](modeling_univnet.py_docs.md)

### `spectrogram_length`

Occurrences: 2

Context: ...ures.unsqueeze(0)         spectrogram_batch_size, spectrogram_length, _ = input_features.shape          if noise_seque...

[View in documentation](modeling_univnet.py_docs.md)

### `torch`

Occurrences: 38

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...modeling_outputs im...

[View in documentation](modeling_univnet.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...   Example:           ```python          >>> from transformers import UnivNetFeatureExtractor, UnivNetModel     ...

[View in documentation](modeling_univnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...model."""  from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_univnet.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # Resolve batch sizes for noise_sequence...

[View in documentation](modeling_univnet.py_docs.md)

### `waveform_lengths`

Occurrences: 7

Context: ...hed 1D (mono-channel) output audio waveforms.     waveform_lengths (`torch.FloatTensor` of shape `(batch_size,)`):  ...

[View in documentation](modeling_univnet.py_docs.md)

### `weight_norm`

Occurrences: 34

Context: ...esidual      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_univnet.py_docs.md)

