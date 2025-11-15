# Keywords: modeling_xcodec.py

**File**: `src/transformers/models/xcodec/modeling_xcodec.py`
**Keywords extracted**: 143

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...ame="weight")                 except (ValueError, AttributeError):                     pass                 if has...

[View in documentation](modeling_xcodec.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...load_dataset         >>> from transformers import AutoFeatureExtractor, XcodecModel          >>> model_id = "hf-audio/xc...

[View in documentation](modeling_xcodec.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...rt ModelOutput, auto_docstring from ..auto import AutoModel from .configuration_xcodec import XcodecConfig   ...

[View in documentation](modeling_xcodec.py_docs.md)

### `DacModel`

Occurrences: 1

Context: ...PreTrainedModels...) -> here we reinit them as in DacModel             for submodule in module.acoustic_enco...

[View in documentation](modeling_xcodec.py_docs.md)

### `EncodecEuclideanCodebook`

Occurrences: 1

Context: ...from transformers.models.encodec.modeling_encodec.EncodecEuclideanCodebook.quantize     def quantize(self, hidden_states):  ...

[View in documentation](modeling_xcodec.py_docs.md)

### `EncodecVectorQuantization`

Occurrences: 2

Context: ...from transformers.models.encodec.modeling_encodec.EncodecVectorQuantization.encode     def encode(self, hidden_states):      ...

[View in documentation](modeling_xcodec.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...sing `model.encode`.         audio_values (`torch.FloatTensor` of shape `(batch_size, channels, num_samples)`, ...

[View in documentation](modeling_xcodec.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.bias)          ...

[View in documentation](modeling_xcodec.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_xcodec.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...(module.bias)         elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.b...

[View in documentation](modeling_xcodec.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...t):     """     Args:         audio_codes (`torch.LongTensor`  of shape `(batch_size, num_quantizers, codes_le...

[View in documentation](modeling_xcodec.py_docs.md)

### `ModelOutput`

Occurrences: 6

Context: ...PreTrainedAudioTokenizerBase from ...utils import ModelOutput, auto_docstring from ..auto import AutoModel from...

[View in documentation](modeling_xcodec.py_docs.md)

### `ModuleList`

Occurrences: 5

Context: ...   super().__init__()         self.res_units = nn.ModuleList(             [ResidualUnit(config, in_channels, i...

[View in documentation](modeling_xcodec.py_docs.md)

### `Optional`

Occurrences: 11

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn import...

[View in documentation](modeling_xcodec.py_docs.md)

### `PreTrainedAudioTokenizerBase`

Occurrences: 2

Context: ...tialization as init from ...modeling_utils import PreTrainedAudioTokenizerBase from ...utils import ModelOutput, auto_docstring ...

[View in documentation](modeling_xcodec.py_docs.md)

### `PreTrainedModel`

Occurrences: 1

Context: ....acoustic_encoder/decoder` are initialized from a PreTrainedModel,             # but then only the submodules are u...

[View in documentation](modeling_xcodec.py_docs.md)

### `PreTrainedModels`

Occurrences: 1

Context: ... then only the submodules are used (which are not PreTrainedModels...) -> here we reinit them as in DacModel        ...

[View in documentation](modeling_xcodec.py_docs.md)

### `ResidualUnit`

Occurrences: 3

Context: ...alues: Optional[torch.FloatTensor] = None   class ResidualUnit(nn.Module):     """Residual block for SemanticEnc...

[View in documentation](modeling_xcodec.py_docs.md)

### `SemanticDecoder`

Occurrences: 3

Context: ...e):     """Residual block for SemanticEncoder and SemanticDecoder used in Xcodec."""      def __init__(self, config...

[View in documentation](modeling_xcodec.py_docs.md)

### `SemanticDecoderBlock`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class SemanticDecoderBlock(nn.Module):     def __init__(self, config: Xcodec...

[View in documentation](modeling_xcodec.py_docs.md)

### `SemanticEncoder`

Occurrences: 3

Context: ...esidualUnit(nn.Module):     """Residual block for SemanticEncoder and SemanticDecoder used in Xcodec."""      def _...

[View in documentation](modeling_xcodec.py_docs.md)

### `SemanticEncoderBlock`

Occurrences: 2

Context: ...      return hidden_state + output_tensor   class SemanticEncoderBlock(nn.Module):     def __init__(self, config: Xcodec...

[View in documentation](modeling_xcodec.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... != len(config.channel_ratios):             raise ValueError("Number of strides must match the number of chann...

[View in documentation](modeling_xcodec.py_docs.md)

### `XcodecConfig`

Occurrences: 7

Context: ...mport AutoModel from .configuration_xcodec import XcodecConfig   @dataclass class XcodecOutput(ModelOutput):    ...

[View in documentation](modeling_xcodec.py_docs.md)

### `XcodecDecoderOutput`

Occurrences: 3

Context: ...ional[torch.LongTensor] = None   @dataclass class XcodecDecoderOutput(ModelOutput):     """     Args:         audio_val...

[View in documentation](modeling_xcodec.py_docs.md)

### `XcodecEncoderOutput`

Occurrences: 3

Context: ...onal[torch.FloatTensor] = None   @dataclass class XcodecEncoderOutput(ModelOutput):     """     Args:         audio_cod...

[View in documentation](modeling_xcodec.py_docs.md)

### `XcodecEuclideanCodebook`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class XcodecEuclideanCodebook(nn.Module):     """Codebook with Euclidean distan...

[View in documentation](modeling_xcodec.py_docs.md)

### `XcodecModel`

Occurrences: 5

Context: ...an=0.0, std=0.02)         elif isinstance(module, XcodecModel):             # The conv1d are not handled correc...

[View in documentation](modeling_xcodec.py_docs.md)

### `XcodecOutput`

Occurrences: 5

Context: ...ion_xcodec import XcodecConfig   @dataclass class XcodecOutput(ModelOutput):     """     Args:         audio_cod...

[View in documentation](modeling_xcodec.py_docs.md)

### `XcodecPreTrainedModel`

Occurrences: 3

Context: ...     return quantized_out   @auto_docstring class XcodecPreTrainedModel(PreTrainedAudioTokenizerBase):     """     An abs...

[View in documentation](modeling_xcodec.py_docs.md)

### `XcodecResidualVectorQuantization`

Occurrences: 2

Context: ....permute(0, 2, 1)         return quantize   class XcodecResidualVectorQuantization(nn.Module):     """     Residual vector quantizat...

[View in documentation](modeling_xcodec.py_docs.md)

### `XcodecVectorQuantization`

Occurrences: 2

Context: ...ind, self.embed)         return quantized   class XcodecVectorQuantization(nn.Module):     """     Vector quantization imple...

[View in documentation](modeling_xcodec.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...r and SemanticDecoder used in Xcodec."""      def __init__(self, config: XcodecConfig, in_channels: int, out...

[View in documentation](modeling_xcodec.py_docs.md)

### `_adjust_dac_decoder`

Occurrences: 2

Context: ...onfig(config.acoustic_model_config)          self._adjust_dac_decoder(self.acoustic_decoder)         self.encoder_seman...

[View in documentation](modeling_xcodec.py_docs.md)

### `_extract_semantic_features`

Occurrences: 2

Context: ...            decoder.tanh = nn.Identity()      def _extract_semantic_features(self, input_values: torch.FloatTensor) -> torch.F...

[View in documentation](modeling_xcodec.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...odalities = "audio"      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_xcodec.py_docs.md)

### `acoustic_decoder`

Occurrences: 8

Context: ...dule.bias, 0)             for submodule in module.acoustic_decoder.modules():                 if isinstance(submodul...

[View in documentation](modeling_xcodec.py_docs.md)

### `acoustic_encoder`

Occurrences: 9

Context: ... # The conv1d are not handled correctly, as `self.acoustic_encoder/decoder` are initialized from a PreTrainedModel, ...

[View in documentation](modeling_xcodec.py_docs.md)

### `acoustic_model`

Occurrences: 3

Context: ...   self.pad = config.hop_length // 2         self.acoustic_model = AutoModel.from_config(config.acoustic_model_con...

[View in documentation](modeling_xcodec.py_docs.md)

### `acoustic_model_config`

Occurrences: 2

Context: ...elf.acoustic_model = AutoModel.from_config(config.acoustic_model_config)          self._adjust_dac_decoder(self.acoustic_...

[View in documentation](modeling_xcodec.py_docs.md)

### `all_indices`

Occurrences: 3

Context: ...(bandwidth)         residual = embeddings         all_indices = []         for quantizer in self.quantizers[:nu...

[View in documentation](modeling_xcodec.py_docs.md)

### `apply_weight_norm`

Occurrences: 1

Context: ...       init.constant_(submodule.bias, 0)      def apply_weight_norm(self):         """Apply weight norm in the acoust...

[View in documentation](modeling_xcodec.py_docs.md)

### `audio_codes`

Occurrences: 26

Context: ...decOutput(ModelOutput):     """     Args:         audio_codes (`torch.LongTensor`  of shape `(batch_size, num_q...

[View in documentation](modeling_xcodec.py_docs.md)

### `audio_sample`

Occurrences: 2

Context: ...ate=feature_extractor.sampling_rate))         >>> audio_sample = dataset[0]['audio']['array']          >>> input...

[View in documentation](modeling_xcodec.py_docs.md)

### `audio_values`

Occurrences: 15

Context: ...de indices computed using `model.encode`.         audio_values (`torch.FloatTensor` of shape `(batch_size, chann...

[View in documentation](modeling_xcodec.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...ioTokenizerBase from ...utils import ModelOutput, auto_docstring from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_xcodec.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...els.     """      config_class = XcodecConfig     base_model_prefix = "xcodec"     main_input_name = "input_values"  ...

[View in documentation](modeling_xcodec.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...      audio_codes (`torch.LongTensor`  of shape `(batch_size, num_quantizers, codes_length)`, *optional*):    ...

[View in documentation](modeling_xcodec.py_docs.md)

### `block_dilations`

Occurrences: 2

Context: ...ls, in_channels, dilation) for dilation in config.block_dilations]         )          # special case: stride=1, do ...

[View in documentation](modeling_xcodec.py_docs.md)

### `bw_per_q`

Occurrences: 2

Context: ...s based on specified target bandwidth."""         bw_per_q = self.get_bandwidth_per_quantizer()         num_...

[View in documentation](modeling_xcodec.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...split="validation")         >>> dataset = dataset.cast_column("audio", Audio(sampling_rate=feature_extractor.sa...

[View in documentation](modeling_xcodec.py_docs.md)

### `channel_ratios`

Occurrences: 7

Context: ...__()         if len(config.strides) != len(config.channel_ratios):             raise ValueError("Number of strides...

[View in documentation](modeling_xcodec.py_docs.md)

### `class`

Occurrences: 14

Context: ...iguration_xcodec import XcodecConfig   @dataclass class XcodecOutput(ModelOutput):     """     Args:     ...

[View in documentation](modeling_xcodec.py_docs.md)

### `cluster_size`

Occurrences: 1

Context: ...rch.Tensor([True]))         self.register_buffer("cluster_size", torch.zeros(config.codebook_size))         self...

[View in documentation](modeling_xcodec.py_docs.md)

### `codebook_dim`

Occurrences: 1

Context: ... embed = torch.zeros(config.codebook_size, config.codebook_dim)         self.codebook_size = config.codebook_siz...

[View in documentation](modeling_xcodec.py_docs.md)

### `codebook_size`

Occurrences: 7

Context: ...r().__init__()         embed = torch.zeros(config.codebook_size, config.codebook_dim)         self.codebook_size ...

[View in documentation](modeling_xcodec.py_docs.md)

### `codes_length`

Occurrences: 6

Context: ...ngTensor`  of shape `(batch_size, num_quantizers, codes_length)`, *optional*):             Discrete code indices...

[View in documentation](modeling_xcodec.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...g and loading pretrained     models.     """      config_class = XcodecConfig     base_model_prefix = "xcodec"  ...

[View in documentation](modeling_xcodec.py_docs.md)

### `configuration_xcodec`

Occurrences: 1

Context: ...auto_docstring from ..auto import AutoModel from .configuration_xcodec import XcodecConfig   @dataclass class XcodecOutp...

[View in documentation](modeling_xcodec.py_docs.md)

### `conv_blocks`

Occurrences: 10

Context: ...in_channels = config.semantic_hidden_size         conv_blocks = []         for i, stride in enumerate(config.st...

[View in documentation](modeling_xcodec.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...ight", leave_parametrized=True)   @auto_docstring(custom_intro="""The Xcodec neural audio codec model.""") class...

[View in documentation](modeling_xcodec.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...ec model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_xcodec.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...""Transformers Xcodec model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_xcodec.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...     Example:          ```python         >>> from datasets import load_dataset         >>> from transformers...

[View in documentation](modeling_xcodec.py_docs.md)

### `decode`

Occurrences: 10

Context: ...ew(*shape[:-1])         return embed_ind      def decode(self, embed_ind):         quantized = F.embedding...

[View in documentation](modeling_xcodec.py_docs.md)

### `decoder_semantic`

Occurrences: 1

Context: ...r_semantic = SemanticEncoder(config)         self.decoder_semantic = SemanticDecoder(config)         self.semantic_m...

[View in documentation](modeling_xcodec.py_docs.md)

### `e_acoustic`

Occurrences: 4

Context: ...emantic(e_semantic_input.transpose(1, 2))         e_acoustic = self.acoustic_encoder(input_values)          if...

[View in documentation](modeling_xcodec.py_docs.md)

### `e_semantic`

Occurrences: 3

Context: ..._semantic_features(input_values).detach()         e_semantic = self.encoder_semantic(e_semantic_input.transpos...

[View in documentation](modeling_xcodec.py_docs.md)

### `e_semantic_input`

Occurrences: 2

Context: ...onfig.target_bandwidths}."             )          e_semantic_input = self._extract_semantic_features(input_values).d...

[View in documentation](modeling_xcodec.py_docs.md)

### `embed_avg`

Occurrences: 1

Context: ...fer("embed", embed)         self.register_buffer("embed_avg", embed.clone())      # Copied from transformers....

[View in documentation](modeling_xcodec.py_docs.md)

### `embed_in`

Occurrences: 2

Context: ...n_states = hidden_states.permute(0, 2, 1)         embed_in = self.codebook.encode(hidden_states)         ret...

[View in documentation](modeling_xcodec.py_docs.md)

### `embed_ind`

Occurrences: 10

Context: ...mbed + embed.pow(2).sum(0, keepdim=True))         embed_ind = dist.max(dim=-1).indices         return embed_i...

[View in documentation](modeling_xcodec.py_docs.md)

### `encode`

Occurrences: 13

Context: ...      Discrete code indices computed using `model.encode`.         audio_values (`torch.FloatTensor` of sh...

[View in documentation](modeling_xcodec.py_docs.md)

### `encoder_semantic`

Occurrences: 2

Context: ...t_dac_decoder(self.acoustic_decoder)         self.encoder_semantic = SemanticEncoder(config)         self.decoder_se...

[View in documentation](modeling_xcodec.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...XcodecModel.from_pretrained(model_id)         >>> feature_extractor = AutoFeatureExtractor.from_pretrained(model_id) ...

[View in documentation](modeling_xcodec.py_docs.md)

### `forward`

Occurrences: 6

Context: ...out_channels, kernel_size=1, bias=False)      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_xcodec.py_docs.md)

### `frame_rate`

Occurrences: 3

Context: ... _ in range(config.num_quantizers)])         self.frame_rate = config.frame_rate         self.codebook_size = ...

[View in documentation](modeling_xcodec.py_docs.md)

### `from`

Occurrences: 15

Context: ...se. """Transformers Xcodec model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_xcodec.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...ngth // 2         self.acoustic_model = AutoModel.from_config(config.acoustic_model_config)          self._adju...

[View in documentation](modeling_xcodec.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...bert-librispeech"         >>> model = XcodecModel.from_pretrained(model_id)         >>> feature_extractor = AutoFea...

[View in documentation](modeling_xcodec.py_docs.md)

### `get_bandwidth_per_quantizer`

Occurrences: 2

Context: ...f.num_quantizers = config.num_quantizers      def get_bandwidth_per_quantizer(self):         """Return bandwidth per quantizer....

[View in documentation](modeling_xcodec.py_docs.md)

### `get_num_quantizers_for_bandwidth`

Occurrences: 2

Context: ....codebook_size) * self.frame_rate / 1000      def get_num_quantizers_for_bandwidth(self, bandwidth=None) -> int:         """Return n...

[View in documentation](modeling_xcodec.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...config).eval()         self.fc = nn.Linear(config.hidden_size, config.hidden_size)         self.fc1 = nn.Linear...

[View in documentation](modeling_xcodec.py_docs.md)

### `hidden_state`

Occurrences: 29

Context: ...kernel_size=1, bias=False)      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor:         output_te...

[View in documentation](modeling_xcodec.py_docs.md)

### `hidden_states`

Occurrences: 15

Context: ...EuclideanCodebook.quantize     def quantize(self, hidden_states):         embed = self.embed.t()         scaled_s...

[View in documentation](modeling_xcodec.py_docs.md)

### `hop_length`

Occurrences: 1

Context: ...   self.config = config         self.pad = config.hop_length // 2         self.acoustic_model = AutoModel.from...

[View in documentation](modeling_xcodec.py_docs.md)

### `in_channels`

Occurrences: 17

Context: ..."""      def __init__(self, config: XcodecConfig, in_channels: int, out_channels: int, dilation: int):         ...

[View in documentation](modeling_xcodec.py_docs.md)

### `initialization`

Occurrences: 2

Context: ... import torch.nn.functional as F  from ... import initialization as init from ...modeling_utils import PreTrainedA...

[View in documentation](modeling_xcodec.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_xcodec.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ..."xcodec"     main_input_name = "input_values"     input_modalities = "audio"      @torch.no_grad()     def _init_wei...

[View in documentation](modeling_xcodec.py_docs.md)

### `input_values`

Occurrences: 17

Context: ...se_model_prefix = "xcodec"     main_input_name = "input_values"     input_modalities = "audio"      @torch.no_gr...

[View in documentation](modeling_xcodec.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)             if module.bias is not ...

[View in documentation](modeling_xcodec.py_docs.md)

### `kernel_size`

Occurrences: 13

Context: ...channels=out_channels, out_channels=out_channels, kernel_size=1, bias=False)      def forward(self, hidden_stat...

[View in documentation](modeling_xcodec.py_docs.md)

### `leave_parametrized`

Occurrences: 1

Context: ....parametrize.remove_parametrizations(m, "weight", leave_parametrized=True)   @auto_docstring(custom_intro="""The Xcode...

[View in documentation](modeling_xcodec.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...  >>> dataset = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         >>> datase...

[View in documentation](modeling_xcodec.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...       ```python         >>> from datasets import load_dataset         >>> from transformers import AutoFeatureE...

[View in documentation](modeling_xcodec.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...XcodecConfig     base_model_prefix = "xcodec"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modeling_xcodec.py_docs.md)

### `math`

Occurrences: 4

Context: ...License. """Transformers Xcodec model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_xcodec.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...rt AutoFeatureExtractor, XcodecModel          >>> model_id = "hf-audio/xcodec-hubert-librispeech"         >>...

[View in documentation](modeling_xcodec.py_docs.md)

### `modeling_encodec`

Occurrences: 3

Context: ...))      # Copied from transformers.models.encodec.modeling_encodec.EncodecEuclideanCodebook.quantize     def quantiz...

[View in documentation](modeling_xcodec.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...F  from ... import initialization as init from ...modeling_utils import PreTrainedAudioTokenizerBase from ...utils...

[View in documentation](modeling_xcodec.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...alues"     input_modalities = "audio"      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_xcodec.py_docs.md)

### `num_quantizers`

Occurrences: 16

Context: ...codes (`torch.LongTensor`  of shape `(batch_size, num_quantizers, codes_length)`, *optional*):             Discret...

[View in documentation](modeling_xcodec.py_docs.md)

### `num_samples`

Occurrences: 6

Context: ...rch.FloatTensor` of shape `(batch_size, channels, num_samples)`, *optional*)             Decoded audio values o...

[View in documentation](modeling_xcodec.py_docs.md)

### `out_channels`

Occurrences: 19

Context: ...t__(self, config: XcodecConfig, in_channels: int, out_channels: int, dilation: int):         super().__init__() ...

[View in documentation](modeling_xcodec.py_docs.md)

### `out_indices`

Occurrences: 2

Context: ...d             all_indices.append(indices)         out_indices = torch.stack(all_indices)         return out_ind...

[View in documentation](modeling_xcodec.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...      outputs = self.semantic_model(input_values, output_hidden_states=True)             hidden_states = outputs.hidden_...

[View in documentation](modeling_xcodec.py_docs.md)

### `output_padding`

Occurrences: 3

Context: ...          padding = (stride + 1) // 2             output_padding = 1 if stride % 2 == 1 else 0             self.co...

[View in documentation](modeling_xcodec.py_docs.md)

### `output_tensor`

Occurrences: 8

Context: ...den_state: torch.Tensor) -> torch.Tensor:         output_tensor = self.activation(hidden_state)         output_te...

[View in documentation](modeling_xcodec.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @property     def acoustic_encoder(self): ...

[View in documentation](modeling_xcodec.py_docs.md)

### `quantize`

Occurrences: 7

Context: ...encodec.modeling_encodec.EncodecEuclideanCodebook.quantize     def quantize(self, hidden_states):         em...

[View in documentation](modeling_xcodec.py_docs.md)

### `quantized_acoustic`

Occurrences: 2

Context: ...ized = self.quantizer.decode(audio_codes)         quantized_acoustic = self.fc2(quantized.transpose(1, 2)).transpose(1...

[View in documentation](modeling_xcodec.py_docs.md)

### `quantized_out`

Occurrences: 4

Context: ...des to their quantized representation."""         quantized_out = torch.tensor(0.0, device=codes.device)         ...

[View in documentation](modeling_xcodec.py_docs.md)

### `raw_audio`

Occurrences: 1

Context: ...['array']          >>> inputs = feature_extractor(raw_audio=audio_sample, return_tensors="pt")          >>> o...

[View in documentation](modeling_xcodec.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...codebook_size = config.codebook_size         self.register_buffer("inited", torch.Tensor([True]))         self.regi...

[View in documentation](modeling_xcodec.py_docs.md)

### `remove_parametrizations`

Occurrences: 1

Context: ...s:                     torch.nn.utils.parametrize.remove_parametrizations(m, "weight", leave_parametrized=True)   @auto_doc...

[View in documentation](modeling_xcodec.py_docs.md)

### `remove_weight_norm`

Occurrences: 2

Context: ...ight_norm(res_unit.conv2, name="weight")      def remove_weight_norm(self):         """Remove the weight norm from the...

[View in documentation](modeling_xcodec.py_docs.md)

### `res_unit`

Occurrences: 6

Context: ...         weight_norm(block.conv1)             for res_unit in (block.res_unit1, block.res_unit2, block.res_u...

[View in documentation](modeling_xcodec.py_docs.md)

### `res_units`

Occurrences: 4

Context: ...de: int):         super().__init__()         self.res_units = nn.ModuleList(             [ResidualUnit(config...

[View in documentation](modeling_xcodec.py_docs.md)

### `reset_parameters`

Occurrences: 1

Context: ...e(module, nn.ConvTranspose1d):             module.reset_parameters()         elif isinstance(module, nn.Embedding): ...

[View in documentation](modeling_xcodec.py_docs.md)

### `return_dict`

Occurrences: 24

Context: ...       bandwidth: Optional[float] = None,         return_dict: Optional[bool] = None,     ) -> Union[torch.Tens...

[View in documentation](modeling_xcodec.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...nputs = feature_extractor(raw_audio=audio_sample, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_xcodec.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ... >>> dataset = dataset.cast_column("audio", Audio(sampling_rate=feature_extractor.sampling_rate))         >>> aud...

[View in documentation](modeling_xcodec.py_docs.md)

### `scaled_states`

Occurrences: 2

Context: ...n_states):         embed = self.embed.t()         scaled_states = hidden_states.pow(2).sum(1, keepdim=True)      ...

[View in documentation](modeling_xcodec.py_docs.md)

### `semantic_hidden_size`

Occurrences: 11

Context: ...        self.conv = nn.Conv1d(             config.semantic_hidden_size,             config.semantic_hidden_size,        ...

[View in documentation](modeling_xcodec.py_docs.md)

### `semantic_model`

Occurrences: 2

Context: ...r_semantic = SemanticDecoder(config)         self.semantic_model = AutoModel.from_config(config.semantic_model_con...

[View in documentation](modeling_xcodec.py_docs.md)

### `semantic_model_config`

Occurrences: 2

Context: ...elf.semantic_model = AutoModel.from_config(config.semantic_model_config).eval()         self.fc = nn.Linear(config.hidden...

[View in documentation](modeling_xcodec.py_docs.md)

### `target_bandwidths`

Occurrences: 6

Context: ...ndwidth in (kbps) supports only values in `config.target_bandwidths`.             Defaults to the highest available b...

[View in documentation](modeling_xcodec.py_docs.md)

### `torch`

Occurrences: 54

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_xcodec.py_docs.md)

### `torch.nn`

Occurrences: 7

Context: ...yping import Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... i...

[View in documentation](modeling_xcodec.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... import initialization as init from...

[View in documentation](modeling_xcodec.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...er("embed_avg", embed.clone())      # Copied from transformers.models.encodec.modeling_encodec.EncodecEuclideanC...

[View in documentation](modeling_xcodec.py_docs.md)

### `transformers.models.encodec.modeling_encodec.EncodecEuclideanCodebook.quantize`

Occurrences: 1

Context: ...er("embed_avg", embed.clone())      # Copied from transformers.models.encodec.modeling_encodec.EncodecEuclideanCodebook.quantize     def quantize(self, hidden_states):         em...

[View in documentation](modeling_xcodec.py_docs.md)

### `transformers.models.encodec.modeling_encodec.EncodecVectorQuantization.decode`

Occurrences: 1

Context: ...tates)         return embed_in      # Copied from transformers.models.encodec.modeling_encodec.EncodecVectorQuantization.decode     def decode(self, embed_ind):         quantize...

[View in documentation](modeling_xcodec.py_docs.md)

### `transformers.models.encodec.modeling_encodec.EncodecVectorQuantization.encode`

Occurrences: 1

Context: ...codecEuclideanCodebook(config)      # Copied from transformers.models.encodec.modeling_encodec.EncodecVectorQuantization.encode     def encode(self, hidden_states):         hidd...

[View in documentation](modeling_xcodec.py_docs.md)

### `trunc_normal_`

Occurrences: 2

Context: ...e(submodule, nn.Conv1d):                     init.trunc_normal_(submodule.weight, std=0.02)                     i...

[View in documentation](modeling_xcodec.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_xcodec.py_docs.md)

### `unit_kernel_size`

Occurrences: 2

Context: ....activation = nn.ELU()         padding = ((config.unit_kernel_size - 1) // 2) * dilation         self.conv1 = nn.Con...

[View in documentation](modeling_xcodec.py_docs.md)

### `weight_norm`

Occurrences: 15

Context: ...al checkpoint has weight norm applied."""         weight_norm = torch.nn.utils.weight_norm         if hasattr(t...

[View in documentation](modeling_xcodec.py_docs.md)

