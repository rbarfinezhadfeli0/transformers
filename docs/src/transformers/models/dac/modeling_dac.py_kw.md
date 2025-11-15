# Keywords: modeling_dac.py

**File**: `src/transformers/models/dac/modeling_dac.py`
**Keywords extracted**: 133

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...io         >>> from transformers import DacModel, AutoProcessor         >>> librispeech_dummy = load_dataset("hf-...

[View in documentation](modeling_dac.py_docs.md)

### `DacConfig`

Occurrences: 9

Context: ...ut, auto_docstring from .configuration_dac import DacConfig   @dataclass @auto_docstring class DacOutput(Mode...

[View in documentation](modeling_dac.py_docs.md)

### `DacDecoder`

Occurrences: 2

Context: ...tion, torch.cat(quantized_latents, dim=1)   class DacDecoder(nn.Module):     """DAC Decoder"""      def __init...

[View in documentation](modeling_dac.py_docs.md)

### `DacDecoderBlock`

Occurrences: 2

Context: ...idden_state)          return hidden_state   class DacDecoderBlock(nn.Module):     """Decoder block used in DAC deco...

[View in documentation](modeling_dac.py_docs.md)

### `DacDecoderOutput`

Occurrences: 3

Context: ... Encodec->Dac, segment_length->input_length class DacDecoderOutput(ModelOutput):     r"""     audio_values (`torch.F...

[View in documentation](modeling_dac.py_docs.md)

### `DacEncoder`

Occurrences: 2

Context: ...idden_state)          return hidden_state   class DacEncoder(nn.Module):     """DAC Encoder"""      def __init...

[View in documentation](modeling_dac.py_docs.md)

### `DacEncoderBlock`

Occurrences: 2

Context: ...utput_tensor         return output_tensor   class DacEncoderBlock(nn.Module):     """Encoder block used in DAC enco...

[View in documentation](modeling_dac.py_docs.md)

### `DacEncoderOutput`

Occurrences: 2

Context: ...Tensor] = None   @dataclass @auto_docstring class DacEncoderOutput(ModelOutput):     r"""     loss (`torch.Tensor`):...

[View in documentation](modeling_dac.py_docs.md)

### `DacModel`

Occurrences: 4

Context: ...DAC (Descript Audio Codec) model.     """ ) class DacModel(DacPreTrainedModel):     input_modalities = "audi...

[View in documentation](modeling_dac.py_docs.md)

### `DacOutput`

Occurrences: 2

Context: ...port DacConfig   @dataclass @auto_docstring class DacOutput(ModelOutput):     r"""     loss (`torch.Tensor`):...

[View in documentation](modeling_dac.py_docs.md)

### `DacPreTrainedModel`

Occurrences: 3

Context: ...      return hidden_state   @auto_docstring class DacPreTrainedModel(PreTrainedAudioTokenizerBase):     config: DacCon...

[View in documentation](modeling_dac.py_docs.md)

### `DacResidualUnit`

Occurrences: 7

Context: ... return quantized_representation, indices   class DacResidualUnit(nn.Module):     """     A residual unit composed ...

[View in documentation](modeling_dac.py_docs.md)

### `DacResidualVectorQuantize`

Occurrences: 2

Context: ...idden_state)          return hidden_state   class DacResidualVectorQuantize(nn.Module):     """     ResidualVectorQuantize bl...

[View in documentation](modeling_dac.py_docs.md)

### `DacVectorQuantize`

Occurrences: 2

Context: ...shape(shape)         return hidden_states   class DacVectorQuantize(nn.Module):     """     Implementation of VQ simi...

[View in documentation](modeling_dac.py_docs.md)

### `EncodecDecoderOutput`

Occurrences: 1

Context: ...from transformers.models.encodec.modeling_encodec.EncodecDecoderOutput with Encodec->Dac, segment_length->input_length c...

[View in documentation](modeling_dac.py_docs.md)

### `EncoderBlocks`

Occurrences: 1

Context: ...ding=3)          self.block = []         # Create EncoderBlocks that double channels as they downsample by `strid...

[View in documentation](modeling_dac.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ... quantization).     """      loss: Optional[torch.FloatTensor] = None     audio_values: Optional[torch.FloatTen...

[View in documentation](modeling_dac.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Descript and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_dac.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ... representation of input.     audio_codes (`torch.LongTensor` of shape `(batch_size, num_codebooks, time_steps...

[View in documentation](modeling_dac.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...PreTrainedAudioTokenizerBase from ...utils import ModelOutput, auto_docstring from .configuration_dac import Da...

[View in documentation](modeling_dac.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...books = n_codebooks          self.quantizers = nn.ModuleList([DacVectorQuantize(config) for i in range(config....

[View in documentation](modeling_dac.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...m dataclasses import dataclass from typing import Optional  import numpy as np import torch import torch.nn ...

[View in documentation](modeling_dac.py_docs.md)

### `PreTrainedAudioTokenizerBase`

Occurrences: 2

Context: ...tialization as init from ...modeling_utils import PreTrainedAudioTokenizerBase from ...utils import ModelOutput, auto_docstring ...

[View in documentation](modeling_dac.py_docs.md)

### `ResidualVectorQuantize`

Occurrences: 1

Context: ...DacResidualVectorQuantize(nn.Module):     """     ResidualVectorQuantize block - Introduced in SoundStream: An end2end neu...

[View in documentation](modeling_dac.py_docs.md)

### `Snake1d`

Occurrences: 9

Context: ...alues: Optional[torch.FloatTensor] = None   class Snake1d(nn.Module):     """     A 1-dimensional Snake act...

[View in documentation](modeling_dac.py_docs.md)

### `SoundStream`

Occurrences: 1

Context: ...     ResidualVectorQuantize block - Introduced in SoundStream: An end2end neural audio codec (https://huggingfa...

[View in documentation](modeling_dac.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...k != self.config.codebook_size:             raise ValueError("The codebook_size must be a power of 2.")       ...

[View in documentation](modeling_dac.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...nake activation function module.     """      def __init__(self, hidden_dim):         super().__init__()    ...

[View in documentation](modeling_dac.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...me = "input_values"      @torch.no_grad()     def _init_weights(self, module):         if isinstance(module, nn.C...

[View in documentation](modeling_dac.py_docs.md)

### `apply_weight_norm`

Occurrences: 1

Context: ...rmal_(module.weight, mean=0.0, std=0.02)      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm...

[View in documentation](modeling_dac.py_docs.md)

### `audio_codes`

Occurrences: 33

Context: ...Quantized continuous representation of input.     audio_codes (`torch.LongTensor` of shape `(batch_size, num_co...

[View in documentation](modeling_dac.py_docs.md)

### `audio_sample`

Occurrences: 2

Context: ...mpling_rate=processor.sampling_rate))         >>> audio_sample = librispeech_dummy[-1]["audio"]["array"]        ...

[View in documentation](modeling_dac.py_docs.md)

### `audio_values`

Occurrences: 13

Context: ...nation of the commitment and codebook losses.     audio_values (`torch.Tensor` of shape `(batch_size, input_leng...

[View in documentation](modeling_dac.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...ioTokenizerBase from ...utils import ModelOutput, auto_docstring from .configuration_dac import DacConfig   @datac...

[View in documentation](modeling_dac.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...nedAudioTokenizerBase):     config: DacConfig     base_model_prefix = "dac"     main_input_name = "input_values"     ...

[View in documentation](modeling_dac.py_docs.md)

### `batch_size`

Occurrences: 28

Context: ...sses.     audio_values (`torch.Tensor` of shape `(batch_size, input_length)`):         Reconstructed audio dat...

[View in documentation](modeling_dac.py_docs.md)

### `bits_per_codebook`

Occurrences: 2

Context: ...= DacResidualVectorQuantize(config)          self.bits_per_codebook = int(math.log2(self.config.codebook_size))      ...

[View in documentation](modeling_dac.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...        >>> librispeech_dummy = librispeech_dummy.cast_column("audio", Audio(sampling_rate=processor.sampling_r...

[View in documentation](modeling_dac.py_docs.md)

### `codebook_dim`

Occurrences: 6

Context: ...Config):         super().__init__()          self.codebook_dim = config.codebook_dim         self.in_proj = nn.C...

[View in documentation](modeling_dac.py_docs.md)

### `codebook_dims_tensor`

Occurrences: 2

Context: ...quantized_latents = []         codes = []         codebook_dims_tensor = torch.tensor([0] + [q.codebook_dim for q in sel...

[View in documentation](modeling_dac.py_docs.md)

### `codebook_loss`

Occurrences: 9

Context: ...t vectors closer to codebook entries.             codebook_loss (`torch.FloatTensor`of shape `(1)`):             ...

[View in documentation](modeling_dac.py_docs.md)

### `codebook_loss_i`

Occurrences: 2

Context: ...   quantized_representation_i, commitment_loss_i, codebook_loss_i, indices_i, projected_latents_i = quantizer(     ...

[View in documentation](modeling_dac.py_docs.md)

### `codebook_loss_weight`

Occurrences: 1

Context: ...tment_loss_weight * commitment_loss + self.config.codebook_loss_weight * codebook_loss          if not return_dict:     ...

[View in documentation](modeling_dac.py_docs.md)

### `codebook_size`

Occurrences: 4

Context: ...ze=1)         self.codebook = nn.Embedding(config.codebook_size, config.codebook_dim)      def forward(self, hidd...

[View in documentation](modeling_dac.py_docs.md)

### `codes_i`

Occurrences: 2

Context: ...[i], dims[i + 1]             quantized_latents_i, codes_i = self.quantizers[i].decode_latents(latents[:, hi...

[View in documentation](modeling_dac.py_docs.md)

### `commitment_loss`

Occurrences: 9

Context: ...d continuous representation of input.             commitment_loss (`torch.FloatTensor`of shape `(1)`):             ...

[View in documentation](modeling_dac.py_docs.md)

### `commitment_loss_i`

Occurrences: 2

Context: ...   break              quantized_representation_i, commitment_loss_i, codebook_loss_i, indices_i, projected_latents_i ...

[View in documentation](modeling_dac.py_docs.md)

### `commitment_loss_weight`

Occurrences: 1

Context: ..._quantizers         )          loss = self.config.commitment_loss_weight * commitment_loss + self.config.codebook_loss_wei...

[View in documentation](modeling_dac.py_docs.md)

### `configuration_dac`

Occurrences: 1

Context: ......utils import ModelOutput, auto_docstring from .configuration_dac import DacConfig   @dataclass @auto_docstring cla...

[View in documentation](modeling_dac.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...orm(layer.res_unit3.conv2)   @auto_docstring(     custom_intro="""     The DAC (Descript Audio Codec) model.    ...

[View in documentation](modeling_dac.py_docs.md)

### `d_model`

Occurrences: 3

Context: ...   self.block = nn.ModuleList(self.block)         d_model = config.encoder_hidden_size * 2**stride_index   ...

[View in documentation](modeling_dac.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...AC model."""  import math from dataclasses import dataclass from typing import Optional  import numpy as np i...

[View in documentation](modeling_dac.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: .... """Transformers DAC model."""  import math from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modeling_dac.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from datasets import load_dataset, Audio         >>> from trans...

[View in documentation](modeling_dac.py_docs.md)

### `decode`

Occurrences: 4

Context: ..., projected_latents)      @auto_docstring     def decode(         self,         quantized_representation: ...

[View in documentation](modeling_dac.py_docs.md)

### `decode_latents`

Occurrences: 3

Context: ...     quantized_representation, audio_codes = self.decode_latents(projected_latents)          commitment_loss = F.m...

[View in documentation](modeling_dac.py_docs.md)

### `decoder_hidden_size`

Occurrences: 4

Context: ...   super().__init__()          input_dim = config.decoder_hidden_size // 2**stride_index         output_dim = config.de...

[View in documentation](modeling_dac.py_docs.md)

### `downsampling_ratios`

Occurrences: 1

Context: ...     super().__init__()          strides = config.downsampling_ratios         # Create first convolution         self.c...

[View in documentation](modeling_dac.py_docs.md)

### `encode`

Occurrences: 5

Context: ...    self.post_init()      @auto_docstring     def encode(         self,         input_values: torch.Tensor...

[View in documentation](modeling_dac.py_docs.md)

### `encoder_hidden_size`

Occurrences: 3

Context: ...   super().__init__()          dimension = config.encoder_hidden_size * 2**stride_index         self.res_unit1 = DacRes...

[View in documentation](modeling_dac.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ....sampling_rate, return_tensors="pt")          >>> encoder_outputs = model.encode(inputs["input_values"])         >>...

[View in documentation](modeling_dac.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...      mask = torch.full((hidden_state.shape[0],), fill_value=i, device=hidden_state.device) < n_quantizers    ...

[View in documentation](modeling_dac.py_docs.md)

### `forward`

Occurrences: 11

Context: ....Parameter(torch.ones(1, hidden_dim, 1))      def forward(self, hidden_states):         shape = hidden_stat...

[View in documentation](modeling_dac.py_docs.md)

### `from`

Occurrences: 16

Context: ...cense. """Transformers DAC model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_dac.py_docs.md)

### `from_codes`

Occurrences: 2

Context: ..._latents, commitment_loss, codebook_loss      def from_codes(self, audio_codes: torch.Tensor):         """    ...

[View in documentation](modeling_dac.py_docs.md)

### `from_latents`

Occurrences: 1

Context: ...t(projected_latents, dim=1), audio_codes      def from_latents(self, latents: torch.Tensor):         """Reconstr...

[View in documentation](modeling_dac.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...split="validation")          >>> model = DacModel.from_pretrained("descript/dac_16khz")         >>> processor = Aut...

[View in documentation](modeling_dac.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ... function module.     """      def __init__(self, hidden_dim):         super().__init__()         self.alpha =...

[View in documentation](modeling_dac.py_docs.md)

### `hidden_dim_j`

Occurrences: 2

Context: ...         for i in range(n_codebooks):             hidden_dim_j, hidden_dim_k = dims[i], dims[i + 1]             ...

[View in documentation](modeling_dac.py_docs.md)

### `hidden_dim_k`

Occurrences: 2

Context: ... in range(n_codebooks):             hidden_dim_j, hidden_dim_k = dims[i], dims[i + 1]             quantized_late...

[View in documentation](modeling_dac.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ebook_dim         self.in_proj = nn.Conv1d(config.hidden_size, config.codebook_dim, kernel_size=1)         self...

[View in documentation](modeling_dac.py_docs.md)

### `hidden_state`

Occurrences: 63

Context: ...size, config.codebook_dim)      def forward(self, hidden_state):         """         Quantizes the input tensor ...

[View in documentation](modeling_dac.py_docs.md)

### `hidden_states`

Occurrences: 14

Context: ...ch.ones(1, hidden_dim, 1))      def forward(self, hidden_states):         shape = hidden_states.shape         hid...

[View in documentation](modeling_dac.py_docs.md)

### `improved`

Occurrences: 2

Context: ...ion)      Additionally uses following tricks from improved VQGAN     (https://huggingface.co/papers/2110.046...

[View in documentation](modeling_dac.py_docs.md)

### `in_proj`

Occurrences: 4

Context: ...f.codebook_dim = config.codebook_dim         self.in_proj = nn.Conv1d(config.hidden_size, config.codebook_d...

[View in documentation](modeling_dac.py_docs.md)

### `indices_i`

Occurrences: 2

Context: ...esentation_i, commitment_loss_i, codebook_loss_i, indices_i, projected_latents_i = quantizer(                ...

[View in documentation](modeling_dac.py_docs.md)

### `initialization`

Occurrences: 1

Context: ... import torch.nn.functional as F  from ... import initialization as init from ...modeling_utils import PreTrainedA...

[View in documentation](modeling_dac.py_docs.md)

### `input_channel`

Occurrences: 2

Context: ...: DacConfig):         super().__init__()          input_channel = config.hidden_size         channels = config.de...

[View in documentation](modeling_dac.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ...ex: int = 1):         super().__init__()          input_dim = config.decoder_hidden_size // 2**stride_index  ...

[View in documentation](modeling_dac.py_docs.md)

### `input_length`

Occurrences: 3

Context: ...dio_values (`torch.Tensor` of shape `(batch_size, input_length)`):         Reconstructed audio data.     quantiz...

[View in documentation](modeling_dac.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...    """ ) class DacModel(DacPreTrainedModel):     input_modalities = "audio"      def __init__(self, config: DacConf...

[View in documentation](modeling_dac.py_docs.md)

### `input_values`

Occurrences: 10

Context: ... base_model_prefix = "dac"     main_input_name = "input_values"      @torch.no_grad()     def _init_weights(self...

[View in documentation](modeling_dac.py_docs.md)

### `kernel_size`

Occurrences: 10

Context: ...n.Conv1d(config.hidden_size, config.codebook_dim, kernel_size=1)         self.out_proj = nn.Conv1d(config.codeb...

[View in documentation](modeling_dac.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...ispeech_dummy = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")          >>> model...

[View in documentation](modeling_dac.py_docs.md)

### `librispeech_dummy`

Occurrences: 4

Context: ...ormers import DacModel, AutoProcessor         >>> librispeech_dummy = load_dataset("hf-internal-testing/librispeech_a...

[View in documentation](modeling_dac.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...       ```python         >>> from datasets import load_dataset, Audio         >>> from transformers import DacMo...

[View in documentation](modeling_dac.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig: DacConfig     base_model_prefix = "dac"     main_input_name = "input_values"      @torch.no_grad()     def _i...

[View in documentation](modeling_dac.py_docs.md)

### `math`

Occurrences: 4

Context: ...he License. """Transformers DAC model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_dac.py_docs.md)

### `modeling_encodec`

Occurrences: 1

Context: ...cstring # Copied from transformers.models.encodec.modeling_encodec.EncodecDecoderOutput with Encodec->Dac, segment_l...

[View in documentation](modeling_dac.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...F  from ... import initialization as init from ...modeling_utils import PreTrainedAudioTokenizerBase from ...utils...

[View in documentation](modeling_dac.py_docs.md)

### `mse_loss`

Occurrences: 2

Context: ...s(projected_latents)          commitment_loss = F.mse_loss(projected_latents, quantized_representation.detac...

[View in documentation](modeling_dac.py_docs.md)

### `n_codebooks`

Occurrences: 12

Context: ...: DacConfig):         super().__init__()          n_codebooks = config.n_codebooks         quantizer_dropout = ...

[View in documentation](modeling_dac.py_docs.md)

### `n_dropout`

Occurrences: 3

Context: ...ebooks + 1, (hidden_state.shape[0],))             n_dropout = int(hidden_state.shape[0] * self.quantizer_drop...

[View in documentation](modeling_dac.py_docs.md)

### `n_quantizers`

Occurrences: 17

Context: ...izer_dropout      def forward(self, hidden_state, n_quantizers: Optional[int] = None):         """         Quant...

[View in documentation](modeling_dac.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...     main_input_name = "input_values"      @torch.no_grad()     def _init_weights(self, module):         if...

[View in documentation](modeling_dac.py_docs.md)

### `num_codebooks`

Occurrences: 9

Context: ..._codes (`torch.LongTensor` of shape `(batch_size, num_codebooks, time_steps)`):         Codebook indices for each...

[View in documentation](modeling_dac.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ort dataclass from typing import Optional  import numpy as np import torch import torch.nn as nn import t...

[View in documentation](modeling_dac.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ... config.codebook_dim, kernel_size=1)         self.out_proj = nn.Conv1d(config.codebook_dim, config.hidden_si...

[View in documentation](modeling_dac.py_docs.md)

### `output_dim`

Occurrences: 8

Context: ...ig.decoder_hidden_size // 2**stride_index         output_dim = config.decoder_hidden_size // 2 ** (stride_inde...

[View in documentation](modeling_dac.py_docs.md)

### `output_tensor`

Occurrences: 10

Context: ...     Input tensor .          Returns:             output_tensor (`torch.Tensor` of shape `(batch_size, channels, ...

[View in documentation](modeling_dac.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def encode(         se...

[View in documentation](modeling_dac.py_docs.md)

### `projected_latents`

Occurrences: 28

Context: ...(quantized discrete representation of input).     projected_latents (`torch.Tensor` of shape `(batch_size, num_codebo...

[View in documentation](modeling_dac.py_docs.md)

### `projected_latents_i`

Occurrences: 5

Context: ...i, commitment_loss_i, codebook_loss_i, indices_i, projected_latents_i = quantizer(                 residual            ...

[View in documentation](modeling_dac.py_docs.md)

### `quantized`

Occurrences: 9

Context: ...s)`):         Codebook indices for each codebook (quantized discrete representation of input).     projected_...

[View in documentation](modeling_dac.py_docs.md)

### `quantized_latents`

Occurrences: 4

Context: ...entation of the full-projected space.             quantized_latents (`torch.Tensor` of shape `(batch_size, dimension,...

[View in documentation](modeling_dac.py_docs.md)

### `quantized_latents_i`

Occurrences: 3

Context: ..., hidden_dim_k = dims[i], dims[i + 1]             quantized_latents_i, codes_i = self.quantizers[i].decode_latents(late...

[View in documentation](modeling_dac.py_docs.md)

### `quantized_representation`

Occurrences: 46

Context: ..._length)`):         Reconstructed audio data.     quantized_representation (`torch.Tensor` of shape `(batch_size, dimension,...

[View in documentation](modeling_dac.py_docs.md)

### `quantized_representation_i`

Occurrences: 5

Context: ... n_quantizers:                 break              quantized_representation_i, commitment_loss_i, codebook_loss_i, indices_i, p...

[View in documentation](modeling_dac.py_docs.md)

### `quantizer_dropout`

Occurrences: 6

Context: ...         n_codebooks = config.n_codebooks         quantizer_dropout = config.quantizer_dropout          self.n_codebo...

[View in documentation](modeling_dac.py_docs.md)

### `raw_audio`

Occurrences: 1

Context: ...["audio"]["array"]         >>> inputs = processor(raw_audio=audio_sample, sampling_rate=processor.sampling_ra...

[View in documentation](modeling_dac.py_docs.md)

### `remove_weight_norm`

Occurrences: 21

Context: ...      weight_norm(layer.res_unit3.conv2)      def remove_weight_norm(self):         for layer in self.quantizer.quanti...

[View in documentation](modeling_dac.py_docs.md)

### `reset_parameters`

Occurrences: 1

Context: ...e(module, nn.ConvTranspose1d):             module.reset_parameters()         elif isinstance(module, nn.Embedding): ...

[View in documentation](modeling_dac.py_docs.md)

### `return_dict`

Occurrences: 21

Context: ...      n_quantizers: Optional[int] = None,         return_dict: Optional[bool] = None,     ):         r"""      ...

[View in documentation](modeling_dac.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...io_sample, sampling_rate=processor.sampling_rate, return_tensors="pt")          >>> encoder_outputs = model.encode...

[View in documentation](modeling_dac.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...my = librispeech_dummy.cast_column("audio", Audio(sampling_rate=processor.sampling_rate))         >>> audio_sampl...

[View in documentation](modeling_dac.py_docs.md)

### `segment_length`

Occurrences: 1

Context: ...g_encodec.EncodecDecoderOutput with Encodec->Dac, segment_length->input_length class DacDecoderOutput(ModelOutput)...

[View in documentation](modeling_dac.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ..., hidden_states):         batch_size, hidden_dim, sequence_length = hidden_states.shape         encodings = hidden_...

[View in documentation](modeling_dac.py_docs.md)

### `stride_index`

Occurrences: 14

Context: ..._init__(self, config: DacConfig, stride: int = 1, stride_index: int = 1):         super().__init__()          di...

[View in documentation](modeling_dac.py_docs.md)

### `time_steps`

Occurrences: 24

Context: ...(`torch.Tensor` of shape `(batch_size, dimension, time_steps)`):         Quantized continuous representation o...

[View in documentation](modeling_dac.py_docs.md)

### `torch`

Occurrences: 66

Context: ...typing import Optional  import numpy as np import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_dac.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ... Optional  import numpy as np import torch import torch.nn as nn import torch.nn.functional as F  from ... i...

[View in documentation](modeling_dac.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...y as np import torch import torch.nn as nn import torch.nn.functional as F  from ... import initialization as init from...

[View in documentation](modeling_dac.py_docs.md)

### `total_latent_dimension`

Occurrences: 1

Context: ...   latents (`torch.Tensor` of shape `(batch_size, total_latent_dimension, time_steps)`):                 Continuous repres...

[View in documentation](modeling_dac.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...= None   @dataclass @auto_docstring # Copied from transformers.models.encodec.modeling_encodec.EncodecDecoderOut...

[View in documentation](modeling_dac.py_docs.md)

### `transformers.models.encodec.modeling_encodec.EncodecDecoderOutput`

Occurrences: 1

Context: ...= None   @dataclass @auto_docstring # Copied from transformers.models.encodec.modeling_encodec.EncodecDecoderOutput with Encodec->Dac, segment_length->input_length c...

[View in documentation](modeling_dac.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.trunc_normal_(module.weight, std=0.02)             init.constan...

[View in documentation](modeling_dac.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional  import numpy as np import torch ...

[View in documentation](modeling_dac.py_docs.md)

### `unquantized`

Occurrences: 1

Context: ..."""Reconstructs the quantized representation from unquantized latents.          Args:             latents (`tor...

[View in documentation](modeling_dac.py_docs.md)

### `upsampling_ratios`

Occurrences: 1

Context: ...nfig.decoder_hidden_size         strides = config.upsampling_ratios          # Add first conv layer         self.conv...

[View in documentation](modeling_dac.py_docs.md)

### `weight_norm`

Occurrences: 25

Context: ...d=0.02)      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_dac.py_docs.md)

