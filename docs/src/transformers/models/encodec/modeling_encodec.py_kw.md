# Keywords: modeling_encodec.py

**File**: `src/transformers/models/encodec/modeling_encodec.py`
**Keywords extracted**: 151

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...load_dataset         >>> from transformers import AutoProcessor, EncodecModel          >>> dataset = load_dataset...

[View in documentation](modeling_encodec.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...FloatTensor,         padding_mask: Optional[torch.BoolTensor] = None,         bandwidth: Optional[float] = Non...

[View in documentation](modeling_encodec.py_docs.md)

### `EnCodec`

Occurrences: 5

Context: ...s and # limitations under the License. """PyTorch EnCodec model."""  import math from dataclasses import da...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecConfig`

Occurrences: 10

Context: ...    logging, ) from .configuration_encodec import EncodecConfig   logger = logging.get_logger(__name__)   # Gener...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecConv1d`

Occurrences: 9

Context: ...alues: Optional[torch.FloatTensor] = None   class EncodecConv1d(nn.Module):     """Conv1d with asymmetric or caus...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecConvTranspose1d`

Occurrences: 2

Context: ...den_states)          return hidden_states   class EncodecConvTranspose1d(nn.Module):     """ConvTranspose1d with asymmetri...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecDecoder`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EncodecDecoder(nn.Module):     """SEANet decoder as used by EnCo...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecDecoderOutput`

Occurrences: 3

Context: ...al[int] = None   @dataclass @auto_docstring class EncodecDecoderOutput(ModelOutput):     r"""     audio_values (`torch.F...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecEncoder`

Occurrences: 2

Context: ...n self.shortcut(residual) + hidden_states   class EncodecEncoder(nn.Module):     """SEANet encoder as used by EnCo...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecEncoderOutput`

Occurrences: 4

Context: ...Tensor] = None   @dataclass @auto_docstring class EncodecEncoderOutput(ModelOutput):     r"""     audio_codes (`torch.Lo...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecEuclideanCodebook`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EncodecEuclideanCodebook(nn.Module):     """Codebook with Euclidean distan...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecLSTM`

Occurrences: 3

Context: ...ng_left:end]         return hidden_states   class EncodecLSTM(nn.Module):     """     LSTM without worrying abo...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecModel`

Occurrences: 4

Context: ...EnCodec neural audio codec model.     """ ) class EncodecModel(EncodecPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecOutput`

Occurrences: 3

Context: ...eral docstring   @dataclass @auto_docstring class EncodecOutput(ModelOutput):     r"""     audio_codes (`torch.Lo...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecPreTrainedModel`

Occurrences: 3

Context: ...     return quantized_out   @auto_docstring class EncodecPreTrainedModel(PreTrainedAudioTokenizerBase):     config: Encode...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecResidualVectorQuantizer`

Occurrences: 2

Context: ....permute(0, 2, 1)         return quantize   class EncodecResidualVectorQuantizer(nn.Module):     """Residual Vector Quantizer.""" ...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecResnetBlock`

Occurrences: 3

Context: ...ute(1, 2, 0)         return hidden_states   class EncodecResnetBlock(nn.Module):     """     Residual block from SEANe...

[View in documentation](modeling_encodec.py_docs.md)

### `EncodecVectorQuantization`

Occurrences: 2

Context: ..._ind, self.embed)         return quantize   class EncodecVectorQuantization(nn.Module):     """     Vector quantization imple...

[View in documentation](modeling_encodec.py_docs.md)

### `FloatTensor`

Occurrences: 7

Context: ...ed using `model.encode`.     audio_values (`torch.FloatTensor`  of shape `(batch_size, segment_length)`, *optio...

[View in documentation](modeling_encodec.py_docs.md)

### `GroupNorm`

Occurrences: 3

Context: ... == "time_group_norm":             self.norm = nn.GroupNorm(1, out_channels)          kernel_size = self.conv...

[View in documentation](modeling_encodec.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...2023 Meta Platforms, Inc. and affiliates, and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_encodec.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...ut(ModelOutput):     r"""     audio_codes (`torch.LongTensor`  of shape `(nb_frames, batch_size, nb_quantizers...

[View in documentation](modeling_encodec.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...inedAudioTokenizerBase from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from .configu...

[View in documentation](modeling_encodec.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...size, dilation=dilation)]         self.block = nn.ModuleList(block)          if config.use_conv_shortcut:     ...

[View in documentation](modeling_encodec.py_docs.md)

### `Optional`

Occurrences: 24

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_encodec.py_docs.md)

### `PreTrainedAudioTokenizerBase`

Occurrences: 2

Context: ...tialization as init from ...modeling_utils import PreTrainedAudioTokenizerBase from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_encodec.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch EnCodec model."""  import math from dataclasses i...

[View in documentation](modeling_encodec.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...5 + self.config.chunk_length_s:             raise RuntimeError(f"Duration of frame ({duration}) is longer than c...

[View in documentation](modeling_encodec.py_docs.md)

### `SEANet`

Occurrences: 3

Context: ...Block(nn.Module):     """     Residual block from SEANet model as used by EnCodec.     """      def __init...

[View in documentation](modeling_encodec.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...ight_norm", "time_group_norm"]:             raise ValueError(                 f'self.norm_type must be one of ...

[View in documentation](modeling_encodec.py_docs.md)

### `__init__`

Occurrences: 20

Context: ... or causal padding and normalization."""      def __init__(         self, config, in_channels: int, out_chan...

[View in documentation](modeling_encodec.py_docs.md)

### `_decode_frame`

Occurrences: 3

Context: ...ght}`")          return out / sum_weight      def _decode_frame(self, codes: torch.Tensor, scale: Optional[torch....

[View in documentation](modeling_encodec.py_docs.md)

### `_encode_frame`

Occurrences: 2

Context: ...coder(self):         return self.encoder      def _encode_frame(         self, input_values: torch.Tensor, bandwi...

[View in documentation](modeling_encodec.py_docs.md)

### `_get_extra_padding_for_conv1d`

Occurrences: 2

Context: ... kernel_size - stride, persistent=False)      def _get_extra_padding_for_conv1d(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_encodec.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...me = "input_values"      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_encodec.py_docs.md)

### `_linear_overlap_add`

Occurrences: 2

Context: ...last_frame_pad_length)      @staticmethod     def _linear_overlap_add(frames: list[torch.Tensor], stride: int):        ...

[View in documentation](modeling_encodec.py_docs.md)

### `_pad1d`

Occurrences: 3

Context: ... ideal_length - length      @staticmethod     def _pad1d(hidden_states: torch.Tensor, paddings: tuple[int,...

[View in documentation](modeling_encodec.py_docs.md)

### `all_indices`

Occurrences: 3

Context: ...(bandwidth)         residual = embeddings         all_indices = []         for layer in self.layers[:num_quanti...

[View in documentation](modeling_encodec.py_docs.md)

### `audio_channels`

Occurrences: 2

Context: ..._()         model = [EncodecConv1d(config, config.audio_channels, config.num_filters, config.kernel_size)]        ...

[View in documentation](modeling_encodec.py_docs.md)

### `audio_codes`

Occurrences: 29

Context: ...ng class EncodecOutput(ModelOutput):     r"""     audio_codes (`torch.LongTensor`  of shape `(nb_frames, batch_...

[View in documentation](modeling_encodec.py_docs.md)

### `audio_sample`

Occurrences: 2

Context: ...-testing/ashraq-esc50-1-dog-example")         >>> audio_sample = dataset["train"]["audio"][0]["array"]          ...

[View in documentation](modeling_encodec.py_docs.md)

### `audio_scales`

Occurrences: 16

Context: ...ode embeddings computed using `model.encode`.     audio_scales (list of length `nb_frames` of `torch.Tensor` of ...

[View in documentation](modeling_encodec.py_docs.md)

### `audio_values`

Occurrences: 17

Context: ...ode embeddings computed using `model.encode`.     audio_values (`torch.FloatTensor`  of shape `(batch_size, segm...

[View in documentation](modeling_encodec.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...rBase from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from .configuration_encodec impor...

[View in documentation](modeling_encodec.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...udioTokenizerBase):     config: EncodecConfig     base_model_prefix = "encodec"     main_input_name = "input_values" ...

[View in documentation](modeling_encodec.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ..._codes (`torch.LongTensor`  of shape `(nb_frames, batch_size, nb_quantizers, frame_len)`, *optional*):        ...

[View in documentation](modeling_encodec.py_docs.md)

### `bits_per_codebook`

Occurrences: 2

Context: ...odecResidualVectorQuantizer(config)          self.bits_per_codebook = int(math.log2(self.config.codebook_size))      ...

[View in documentation](modeling_encodec.py_docs.md)

### `bw_per_q`

Occurrences: 2

Context: ...s based on specified target bandwidth."""         bw_per_q = math.log2(self.codebook_size) * self.frame_rate...

[View in documentation](modeling_encodec.py_docs.md)

### `chunk_length`

Occurrences: 15

Context: ...e_len)`.          - `nb_frames=1` if `self.config.chunk_length=None` (as the encoder is applied on the full audi...

[View in documentation](modeling_encodec.py_docs.md)

### `chunk_length_s`

Occurrences: 3

Context: ...self.config.sampling_rate          if self.config.chunk_length_s is not None and duration > 1e-5 + self.config.chu...

[View in documentation](modeling_encodec.py_docs.md)

### `chunk_stride`

Occurrences: 4

Context: ...herwise, `nb_frames=ceil(input_length/self.config.chunk_stride)`, which is the case         for the 48kHz model....

[View in documentation](modeling_encodec.py_docs.md)

### `cluster_size`

Occurrences: 1

Context: ...rch.Tensor([True]))         self.register_buffer("cluster_size", torch.zeros(config.codebook_size))         self...

[View in documentation](modeling_encodec.py_docs.md)

### `codebook_dim`

Occurrences: 1

Context: ... embed = torch.zeros(config.codebook_size, config.codebook_dim)          self.codebook_size = config.codebook_si...

[View in documentation](modeling_encodec.py_docs.md)

### `codebook_size`

Occurrences: 10

Context: ...r().__init__()         embed = torch.zeros(config.codebook_size, config.codebook_dim)          self.codebook_size...

[View in documentation](modeling_encodec.py_docs.md)

### `configuration_encodec`

Occurrences: 1

Context: ...lOutput,     auto_docstring,     logging, ) from .configuration_encodec import EncodecConfig   logger = logging.get_logge...

[View in documentation](modeling_encodec.py_docs.md)

### `current_scale`

Occurrences: 8

Context: ...n reversed(config.upsampling_ratios):             current_scale = scaling * config.num_filters             # Add ...

[View in documentation](modeling_encodec.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...init.constant_(param, 0.0)   @auto_docstring(     custom_intro="""     The EnCodec neural audio codec model.    ...

[View in documentation](modeling_encodec.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...ec model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_encodec.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...e. """PyTorch EnCodec model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_encodec.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from datasets import load_dataset         >>> from transformers...

[View in documentation](modeling_encodec.py_docs.md)

### `decode`

Occurrences: 9

Context: ...ew(*shape[:-1])         return embed_ind      def decode(self, embed_ind):         quantize = nn.functiona...

[View in documentation](modeling_encodec.py_docs.md)

### `decoded_frames`

Occurrences: 3

Context: ...frame, audio_scales[0])         else:             decoded_frames = []             for i, (frame, scale) in enumera...

[View in documentation](modeling_encodec.py_docs.md)

### `dilation_growth_rate`

Occurrences: 2

Context: ...EncodecResnetBlock(config, current_scale, [config.dilation_growth_rate**j, 1])]             # Add downsampling layers   ...

[View in documentation](modeling_encodec.py_docs.md)

### `embed_avg`

Occurrences: 1

Context: ...fer("embed", embed)         self.register_buffer("embed_avg", embed.clone())      def quantize(self, hidden_s...

[View in documentation](modeling_encodec.py_docs.md)

### `embed_in`

Occurrences: 2

Context: ...n_states = hidden_states.permute(0, 2, 1)         embed_in = self.codebook.encode(hidden_states)         ret...

[View in documentation](modeling_encodec.py_docs.md)

### `embed_ind`

Occurrences: 10

Context: ...mbed + embed.pow(2).sum(0, keepdim=True))         embed_ind = dist.max(dim=-1).indices         return embed_i...

[View in documentation](modeling_encodec.py_docs.md)

### `encode`

Occurrences: 13

Context: ...   Discrete code embeddings computed using `model.encode`.     audio_values (`torch.FloatTensor`  of shape...

[View in documentation](modeling_encodec.py_docs.md)

### `encoded_frame`

Occurrences: 2

Context: ...[..., offset : offset + chunk_length]             encoded_frame, scale = self._encode_frame(frame, bandwidth)    ...

[View in documentation](modeling_encodec.py_docs.md)

### `encoded_frames`

Occurrences: 10

Context: ...sk.shape[0], -1, padding_mask.shape[-1])          encoded_frames = []         scales = []         for offset in ra...

[View in documentation](modeling_encodec.py_docs.md)

### `extra_pad`

Occurrences: 4

Context: ...ax_pad = max(padding_left, padding_right)         extra_pad = 0         if length <= max_pad:             ext...

[View in documentation](modeling_encodec.py_docs.md)

### `extra_padding`

Occurrences: 3

Context: ...d]      def forward(self, hidden_states):         extra_padding = self._get_extra_padding_for_conv1d(hidden_state...

[View in documentation](modeling_encodec.py_docs.md)

### `forward`

Occurrences: 7

Context: ...tra_pad         return padded[..., :end]      def forward(self, hidden_states):         extra_padding = sel...

[View in documentation](modeling_encodec.py_docs.md)

### `frame_len`

Occurrences: 9

Context: ... of shape `(nb_frames, batch_size, nb_quantizers, frame_len)`, *optional*):         Discrete code embeddings ...

[View in documentation](modeling_encodec.py_docs.md)

### `frame_length`

Occurrences: 7

Context: ...(len(frames) - 1) + frames[-1].shape[-1]          frame_length = frames[0].shape[-1]         time_vec = torch.li...

[View in documentation](modeling_encodec.py_docs.md)

### `frame_rate`

Occurrences: 3

Context: ...codebook_size = config.codebook_size         self.frame_rate = config.frame_rate         self.num_quantizers =...

[View in documentation](modeling_encodec.py_docs.md)

### `from`

Occurrences: 14

Context: ...icense. """PyTorch EnCodec model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_encodec.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...k/encodec_24khz"         >>> model = EncodecModel.from_pretrained(model_id)         >>> processor = AutoProcessor.f...

[View in documentation](modeling_encodec.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_encoder(self):         return self.encoder      def _enco...

[View in documentation](modeling_encodec.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_encodec import EncodecConfig   logger = logging.get_logger(__name__)   # General docstring   @dataclass @aut...

[View in documentation](modeling_encodec.py_docs.md)

### `get_num_quantizers_for_bandwidth`

Occurrences: 2

Context: ... for _ in range(config.num_quantizers)])      def get_num_quantizers_for_bandwidth(self, bandwidth: Optional[float] = None) -> int: ...

[View in documentation](modeling_encodec.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...nv1d(config, scaling * config.num_filters, config.hidden_size, config.last_kernel_size)]          self.layers =...

[View in documentation](modeling_encodec.py_docs.md)

### `hidden_states`

Occurrences: 62

Context: ...t_extra_padding_for_conv1d(         self,         hidden_states: torch.Tensor,     ) -> torch.Tensor:         """...

[View in documentation](modeling_encodec.py_docs.md)

### `hop_length`

Occurrences: 2

Context: ... which is equal to `ceil(input_length/self.config.hop_length)` if         `self.config.chunk_length=None` (e.g...

[View in documentation](modeling_encodec.py_docs.md)

### `ideal_length`

Occurrences: 2

Context: ... torch.ceil(n_frames).to(torch.int64) - 1         ideal_length = n_frames * self.stride + self.kernel_size - sel...

[View in documentation](modeling_encodec.py_docs.md)

### `in_channels`

Occurrences: 5

Context: ...tion."""      def __init__(         self, config, in_channels: int, out_channels: int, kernel_size: int, stride...

[View in documentation](modeling_encodec.py_docs.md)

### `in_chs`

Occurrences: 2

Context: ...merate(zip(kernel_sizes, dilations)):             in_chs = dim if i == 0 else hidden             out_chs =...

[View in documentation](modeling_encodec.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...modeling_utils import PreTrainedA...

[View in documentation](modeling_encodec.py_docs.md)

### `input_length`

Occurrences: 7

Context: ...e for the 24kHz model. Otherwise, `nb_frames=ceil(input_length/self.config.chunk_stride)`, which is the case    ...

[View in documentation](modeling_encodec.py_docs.md)

### `input_values`

Occurrences: 19

Context: ...e_model_prefix = "encodec"     main_input_name = "input_values"      @torch.no_grad()     def _init_weights(self...

[View in documentation](modeling_encodec.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)             if module.bias is not ...

[View in documentation](modeling_encodec.py_docs.md)

### `kernel_size`

Occurrences: 26

Context: ...elf, config, in_channels: int, out_channels: int, kernel_size: int, stride: int = 1, dilation: int = 1     ):  ...

[View in documentation](modeling_encodec.py_docs.md)

### `kernel_sizes`

Occurrences: 4

Context: ...s: list[int]):         super().__init__()         kernel_sizes = (config.residual_kernel_size, 1)         if len...

[View in documentation](modeling_encodec.py_docs.md)

### `last_frame`

Occurrences: 2

Context: ...        if last_frame_pad_length > 0:             last_frame = nn.functional.pad(encoded_frames[-1], (0, last_...

[View in documentation](modeling_encodec.py_docs.md)

### `last_frame_pad_length`

Occurrences: 19

Context: ...to unscale each chunk of audio when decoding.     last_frame_pad_length (`int`, *optional*):         The length of the pa...

[View in documentation](modeling_encodec.py_docs.md)

### `last_kernel_size`

Occurrences: 2

Context: ... * config.num_filters, config.hidden_size, config.last_kernel_size)]          self.layers = nn.ModuleList(model)    ...

[View in documentation](modeling_encodec.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...       ```python         >>> from datasets import load_dataset         >>> from transformers import AutoProcesso...

[View in documentation](modeling_encodec.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...codecConfig     base_model_prefix = "encodec"     main_input_name = "input_values"      @torch.no_grad()     def _i...

[View in documentation](modeling_encodec.py_docs.md)

### `math`

Occurrences: 6

Context: ...the License. """PyTorch EnCodec model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_encodec.py_docs.md)

### `max_pad`

Occurrences: 3

Context: ...ad(hidden_states, paddings, mode, value)          max_pad = max(padding_left, padding_right)         extra_...

[View in documentation](modeling_encodec.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...ataset["train"]["audio"][0]["array"]          >>> model_id = "facebook/encodec_24khz"         >>> model = En...

[View in documentation](modeling_encodec.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...modeling_utils import PreTrainedAudioTokenizerBase from ...utils...

[View in documentation](modeling_encodec.py_docs.md)

### `n_frames`

Occurrences: 4

Context: ...         length = hidden_states.shape[-1]         n_frames = (length - self.kernel_size + self.padding_total...

[View in documentation](modeling_encodec.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ..., nn.LSTM):             for name, param in module.named_parameters():                 if "weight" in name:          ...

[View in documentation](modeling_encodec.py_docs.md)

### `nb_frames`

Occurrences: 12

Context: ..."     audio_codes (`torch.LongTensor`  of shape `(nb_frames, batch_size, nb_quantizers, frame_len)`, *optiona...

[View in documentation](modeling_encodec.py_docs.md)

### `nb_quantizers`

Occurrences: 6

Context: ...ch.LongTensor`  of shape `(nb_frames, batch_size, nb_quantizers, frame_len)`, *optional*):         Discrete code ...

[View in documentation](modeling_encodec.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...     main_input_name = "input_values"      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_encodec.py_docs.md)

### `norm_type`

Occurrences: 16

Context: ...     self.pad_mode = config.pad_mode         self.norm_type = config.norm_type          if self.norm_type not...

[View in documentation](modeling_encodec.py_docs.md)

### `num_filters`

Occurrences: 8

Context: ...codecConv1d(config, config.audio_channels, config.num_filters, config.kernel_size)]         scaling = 1        ...

[View in documentation](modeling_encodec.py_docs.md)

### `num_lstm_layers`

Occurrences: 1

Context: ... self.lstm = nn.LSTM(dimension, dimension, config.num_lstm_layers)      def forward(self, hidden_states):         h...

[View in documentation](modeling_encodec.py_docs.md)

### `num_quantizers`

Occurrences: 10

Context: ... self.frame_rate = config.frame_rate         self.num_quantizers = config.num_quantizers         self.layers = nn....

[View in documentation](modeling_encodec.py_docs.md)

### `num_residual_layers`

Occurrences: 2

Context: ...residual layers             for j in range(config.num_residual_layers):                 model += [EncodecResnetBlock(co...

[View in documentation](modeling_encodec.py_docs.md)

### `ones_like`

Occurrences: 2

Context: ...ng_mask is None:             padding_mask = torch.ones_like(input_values).bool()         else:             pa...

[View in documentation](modeling_encodec.py_docs.md)

### `out_channels`

Occurrences: 6

Context: ...__init__(         self, config, in_channels: int, out_channels: int, kernel_size: int, stride: int = 1, dilation...

[View in documentation](modeling_encodec.py_docs.md)

### `out_chs`

Occurrences: 2

Context: ...   in_chs = dim if i == 0 else hidden             out_chs = dim if i == len(kernel_sizes) - 1 else hidden  ...

[View in documentation](modeling_encodec.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...d             all_indices.append(indices)         out_indices = torch.stack(all_indices)         return out_ind...

[View in documentation](modeling_encodec.py_docs.md)

### `pad_mode`

Occurrences: 4

Context: ...self.causal = config.use_causal_conv         self.pad_mode = config.pad_mode         self.norm_type = config...

[View in documentation](modeling_encodec.py_docs.md)

### `padding_left`

Occurrences: 6

Context: ...         length = hidden_states.shape[-1]         padding_left, padding_right = paddings         if mode != "ref...

[View in documentation](modeling_encodec.py_docs.md)

### `padding_mask`

Occurrences: 25

Context: ...self,         input_values: torch.Tensor,         padding_mask: Optional[torch.Tensor] = None,         bandwidth...

[View in documentation](modeling_encodec.py_docs.md)

### `padding_right`

Occurrences: 9

Context: ...h = hidden_states.shape[-1]         padding_left, padding_right = paddings         if mode != "reflect":         ...

[View in documentation](modeling_encodec.py_docs.md)

### `padding_total`

Occurrences: 10

Context: ..., persistent=False)         self.register_buffer("padding_total", kernel_size - stride, persistent=False)      de...

[View in documentation](modeling_encodec.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def get_encoder(self):         return self...

[View in documentation](modeling_encodec.py_docs.md)

### `quantize`

Occurrences: 9

Context: ...ister_buffer("embed_avg", embed.clone())      def quantize(self, hidden_states):         embed = self.embed....

[View in documentation](modeling_encodec.py_docs.md)

### `quantized_out`

Occurrences: 4

Context: ...codes to the quantized representation."""         quantized_out = torch.tensor(0.0, device=codes.device)         ...

[View in documentation](modeling_encodec.py_docs.md)

### `raw_audio`

Occurrences: 1

Context: ...trained(model_id)          >>> inputs = processor(raw_audio=audio_sample, return_tensors="pt")          >>> o...

[View in documentation](modeling_encodec.py_docs.md)

### `register_buffer`

Occurrences: 7

Context: ... * dilation + 1, dtype=torch.int64)          self.register_buffer("stride", stride, persistent=False)         self....

[View in documentation](modeling_encodec.py_docs.md)

### `reset_parameters`

Occurrences: 1

Context: ...e(module, nn.ConvTranspose1d):             module.reset_parameters()         elif isinstance(module, nn.LSTM):      ...

[View in documentation](modeling_encodec.py_docs.md)

### `residual_kernel_size`

Occurrences: 1

Context: ...super().__init__()         kernel_sizes = (config.residual_kernel_size, 1)         if len(kernel_sizes) != len(dilations...

[View in documentation](modeling_encodec.py_docs.md)

### `return_dict`

Occurrences: 22

Context: ...       bandwidth: Optional[float] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple[torc...

[View in documentation](modeling_encodec.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...   >>> inputs = processor(raw_audio=audio_sample, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_encodec.py_docs.md)

### `right`

Occurrences: 4

Context: ...his is the case, we insert extra 0 padding to the right before the reflection happens.         """       ...

[View in documentation](modeling_encodec.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...shape[-1]         duration = length / self.config.sampling_rate          if self.config.chunk_length_s is not Non...

[View in documentation](modeling_encodec.py_docs.md)

### `scaled_states`

Occurrences: 2

Context: ...n_states):         embed = self.embed.t()         scaled_states = hidden_states.pow(2).sum(1, keepdim=True)      ...

[View in documentation](modeling_encodec.py_docs.md)

### `segment_length`

Occurrences: 2

Context: ...lues (`torch.FloatTensor`  of shape `(batch_size, segment_length)`, *optional*):         Decoded audio values, obt...

[View in documentation](modeling_encodec.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ... (`torch.Tensor` of shape `(batch_size, channels, sequence_length)`):                 Float values of the input aud...

[View in documentation](modeling_encodec.py_docs.md)

### `sum_weight`

Occurrences: 6

Context: ...   weight = 0.5 - (time_vec - 0.5).abs()          sum_weight = torch.zeros(total_size, device=device, dtype=dt...

[View in documentation](modeling_encodec.py_docs.md)

### `target_bandwidths`

Occurrences: 5

Context: ...     The target bandwidth. Must be one of `config.target_bandwidths`. If `None`, uses the smallest possible          ...

[View in documentation](modeling_encodec.py_docs.md)

### `time_group_norm`

Occurrences: 8

Context: ...        if self.norm_type not in ["weight_norm", "time_group_norm"]:             raise ValueError(                 ...

[View in documentation](modeling_encodec.py_docs.md)

### `time_vec`

Occurrences: 2

Context: ...       frame_length = frames[0].shape[-1]         time_vec = torch.linspace(0, 1, frame_length + 2, device=d...

[View in documentation](modeling_encodec.py_docs.md)

### `torch`

Occurrences: 73

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_encodec.py_docs.md)

### `total_size`

Occurrences: 3

Context: ...type         shape = frames[0].shape[:-1]         total_size = stride * (len(frames) - 1) + frames[-1].shape[-...

[View in documentation](modeling_encodec.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...rom datasets import load_dataset         >>> from transformers import AutoProcessor, EncodecModel          >>> d...

[View in documentation](modeling_encodec.py_docs.md)

### `trim_right_ratio`

Occurrences: 6

Context: ...self.causal = config.use_causal_conv         self.trim_right_ratio = config.trim_right_ratio         self.norm_type ...

[View in documentation](modeling_encodec.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_encodec.py_docs.md)

### `upsampling_ratios`

Occurrences: 3

Context: ... audio scale         for ratio in reversed(config.upsampling_ratios):             current_scale = scaling * config.nu...

[View in documentation](modeling_encodec.py_docs.md)

### `use_causal_conv`

Occurrences: 2

Context: ...  super().__init__()         self.causal = config.use_causal_conv         self.pad_mode = config.pad_mode         s...

[View in documentation](modeling_encodec.py_docs.md)

### `use_conv_shortcut`

Occurrences: 1

Context: ...f.block = nn.ModuleList(block)          if config.use_conv_shortcut:             self.shortcut = EncodecConv1d(config...

[View in documentation](modeling_encodec.py_docs.md)

### `weight_norm`

Occurrences: 18

Context: ...fig.norm_type          if self.norm_type not in ["weight_norm", "time_group_norm"]:             raise ValueErro...

[View in documentation](modeling_encodec.py_docs.md)

### `xavier_uniform_`

Occurrences: 1

Context: ...    if "weight" in name:                     init.xavier_uniform_(param)                 elif "bias" in name:      ...

[View in documentation](modeling_encodec.py_docs.md)

