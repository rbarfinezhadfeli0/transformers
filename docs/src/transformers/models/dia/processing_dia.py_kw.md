# Keywords: processing_dia.py

**File**: `src/transformers/models/dia/processing_dia.py`
**Keywords extracted**: 110

---

## Keyword Index

### `AudioInput`

Occurrences: 3

Context: ...mport Optional, Union  from ...audio_utils import AudioInput, make_list_of_audio from ...feature_extraction_ut...

[View in documentation](processing_dia.py_docs.md)

### `AudioKwargs`

Occurrences: 2

Context: ...port BatchFeature from ...processing_utils import AudioKwargs, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_dia.py_docs.md)

### `AudioProcessor`

Occurrences: 1

Context: ...    ):         # TODO: @eustlb, this should be in AudioProcessor         if not is_soundfile_available():         ...

[View in documentation](processing_dia.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ..._of_audio from ...feature_extraction_utils import BatchFeature from ...processing_utils import AudioKwargs, Proc...

[View in documentation](processing_dia.py_docs.md)

### `CsmProcessor`

Occurrences: 1

Context: ...opied from transformers.models.csm.processing_csm.CsmProcessor.save_audio with Csm->Dia     def save_audio(     ...

[View in documentation](processing_dia.py_docs.md)

### `DacModel`

Occurrences: 8

Context: ...`DiaFeatureExtractor`], [`DiaTokenizer`], and a [`DacModel`] into     a single processor. It inherits, the a...

[View in documentation](processing_dia.py_docs.md)

### `DiaAudioKwargs`

Occurrences: 2

Context: ...e_available():     import soundfile as sf   class DiaAudioKwargs(AudioKwargs, total=False):     bos_token_id: int ...

[View in documentation](processing_dia.py_docs.md)

### `DiaFeatureExtractor`

Occurrences: 5

Context: ...""     Constructs a Dia processor which wraps a [`DiaFeatureExtractor`], [`DiaTokenizer`], and a [`DacModel`] into     ...

[View in documentation](processing_dia.py_docs.md)

### `DiaProcessor`

Occurrences: 7

Context: ... "return_tensors": "pt",         },     }   class DiaProcessor(ProcessorMixin):     r"""     Constructs a Dia pr...

[View in documentation](processing_dia.py_docs.md)

### `DiaProcessorKwargs`

Occurrences: 10

Context: ...y_pattern: list[int]     generation: bool   class DiaProcessorKwargs(ProcessingKwargs, total=False):     audio_kwargs:...

[View in documentation](processing_dia.py_docs.md)

### `DiaTokenizer`

Occurrences: 4

Context: ...rocessor which wraps a [`DiaFeatureExtractor`], [`DiaTokenizer`], and a [`DacModel`] into     a single processor...

[View in documentation](processing_dia.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_dia.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...f not is_soundfile_available():             raise ImportError("Please install `soundfile` to save audio files."...

[View in documentation](processing_dia.py_docs.md)

### `Optional`

Occurrences: 5

Context: ... math from pathlib import Path from typing import Optional, Union  from ...audio_utils import AudioInput, ma...

[View in documentation](processing_dia.py_docs.md)

### `Path`

Occurrences: 5

Context: ...class for Dia"""  import math from pathlib import Path from typing import Optional, Union  from ...audio...

[View in documentation](processing_dia.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...ture from ...processing_utils import AudioKwargs, ProcessingKwargs, ProcessorMixin, Unpack from ...utils import is_s...

[View in documentation](processing_dia.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ssing_utils import AudioKwargs, ProcessingKwargs, ProcessorMixin, Unpack from ...utils import is_soundfile_availab...

[View in documentation](processing_dia.py_docs.md)

### `ValueError`

Occurrences: 13

Context: ...   if not is_torch_available():             raise ValueError(                 "The `DiaProcessor` relies on th...

[View in documentation](processing_dia.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...decode functio-     nalities. See [`~DiaProcessor.__call__`], [`~DiaProcessor.encode`], and [`~DiaProcessor....

[View in documentation](processing_dia.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...      audio_tokenizer_class = "DacModel"      def __init__(self, feature_extractor, tokenizer, audio_tokeniz...

[View in documentation](processing_dia.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...            "padding_side": "right",             "add_special_tokens": False,         },         "audio_kwargs": {    ...

[View in documentation](processing_dia.py_docs.md)

### `all_idx`

Occurrences: 7

Context: ..."]:         """         Precompute (sequence_idx, all_idx) so that out[seq, channel] = in[seq - delay[chann...

[View in documentation](processing_dia.py_docs.md)

### `apply_audio_delay`

Occurrences: 3

Context: ...put_ids          delayed_decoder_input_ids = self.apply_audio_delay(             audio=prefill,             pad_token...

[View in documentation](processing_dia.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...eration else 1  # eos if training                 attention_mask = torch.tensor([0] * padding_len + [1] * num_vali...

[View in documentation](processing_dia.py_docs.md)

### `audio_bos_token_id`

Occurrences: 9

Context: ...= audio_kwargs.pop("delay_pattern", None)         audio_bos_token_id = audio_kwargs.pop("bos_token_id", None)         ...

[View in documentation](processing_dia.py_docs.md)

### `audio_codes`

Occurrences: 2

Context: ...   input_ids = self.audio_tokenizer.encode(audio).audio_codes.transpose(1, 2)                  if not generatio...

[View in documentation](processing_dia.py_docs.md)

### `audio_eos_token_id`

Occurrences: 3

Context: ... = audio_kwargs.pop("bos_token_id", None)         audio_eos_token_id = audio_kwargs.pop("eos_token_id", None)         ...

[View in documentation](processing_dia.py_docs.md)

### `audio_i`

Occurrences: 2

Context: ...i.to(self.audio_tokenizer.device)                 audio_i = self.audio_tokenizer.decode(audio_codes=output_...

[View in documentation](processing_dia.py_docs.md)

### `audio_kwargs`

Occurrences: 21

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     audio_kwargs: DiaAudioKwargs     _defaults = {         "text_k...

[View in documentation](processing_dia.py_docs.md)

### `audio_pad_token_id`

Occurrences: 8

Context: ... = audio_kwargs.pop("eos_token_id", None)         audio_pad_token_id = audio_kwargs.pop("pad_token_id", None)         ...

[View in documentation](processing_dia.py_docs.md)

### `audio_prompt_len`

Occurrences: 8

Context: ...       decoder_input_ids: "torch.Tensor",         audio_prompt_len: Optional[int] = None,         **kwargs: Unpack[D...

[View in documentation](processing_dia.py_docs.md)

### `audio_tokenizer`

Occurrences: 12

Context: ...zer`]. The tokenizer is a required input.         audio_tokenizer (`DacModel`):             An instance of [`DacMod...

[View in documentation](processing_dia.py_docs.md)

### `audio_tokenizer_class`

Occurrences: 1

Context: ...odebooks. It is is a required input.     """      audio_tokenizer_class = "DacModel"      def __init__(self, feature_extr...

[View in documentation](processing_dia.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ... Path from typing import Optional, Union  from ...audio_utils import AudioInput, make_list_of_audio from ...fea...

[View in documentation](processing_dia.py_docs.md)

### `audio_value`

Occurrences: 5

Context: ...rate = audio_kwargs["sampling_rate"]          for audio_value, p in zip(audio, saving_path):             if isi...

[View in documentation](processing_dia.py_docs.md)

### `audio_values`

Occurrences: 1

Context: ...self.audio_tokenizer.decode(audio_codes=output_i).audio_values.cpu().squeeze()                 audios.append(aud...

[View in documentation](processing_dia.py_docs.md)

### `base_pad_len`

Occurrences: 3

Context: ...t were sampled as a single audio)                 base_pad_len = self.feature_extractor.hop_length              ...

[View in documentation](processing_dia.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...e(data=data, tensor_type=return_tensors)      def batch_decode(         self,         decoder_input_ids: "torch....

[View in documentation](processing_dia.py_docs.md)

### `batch_idx`

Occurrences: 4

Context: ...orch.clamp(sequence_idx, 0, seq_len - 1)          batch_idx = torch.arange(bsz, dtype=torch.int32)[:, None, N...

[View in documentation](processing_dia.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...t_labels={output_labels}."             )          batch_size = data["input_ids"].shape[0]         num_channels...

[View in documentation](processing_dia.py_docs.md)

### `bos_token_id`

Occurrences: 11

Context: ...ass DiaAudioKwargs(AudioKwargs, total=False):     bos_token_id: int     eos_token_id: int     pad_token_id: int ...

[View in documentation](processing_dia.py_docs.md)

### `build_indices`

Occurrences: 4

Context: ...eq_len - max_delay         precomputed_idx = self.build_indices(             bsz=batch_size,             seq_len=...

[View in documentation](processing_dia.py_docs.md)

### `channel_idx`

Occurrences: 4

Context: ... None].expand(bsz, seq_len, num_channels)         channel_idx = torch.arange(num_channels, dtype=torch.int32)[N...

[View in documentation](processing_dia.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...      "sampling_rate": 44100,         },         "common_kwargs": {             "return_tensors": "pt",         }...

[View in documentation](processing_dia.py_docs.md)

### `compression_rate`

Occurrences: 3

Context: ...ure_extractor(audio, **audio_kwargs)              compression_rate = math.prod(self.audio_tokenizer.config.downsampl...

[View in documentation](processing_dia.py_docs.md)

### `current_audio_len`

Occurrences: 3

Context: ...self.feature_extractor.hop_length                 current_audio_len = math.ceil(padding_mask.sum(dim=-1) / base_pad_l...

[View in documentation](processing_dia.py_docs.md)

### `decode`

Occurrences: 8

Context: ...o feature extraction, tokenizer, and audio encode/decode functio-     nalities. See [`~DiaProcessor.__call...

[View in documentation](processing_dia.py_docs.md)

### `decoder_attention_mask`

Occurrences: 12

Context: ...e              decoder_input_ids = []             decoder_attention_mask = []             # TODO: dac with batching is cur...

[View in documentation](processing_dia.py_docs.md)

### `decoder_input_ids`

Occurrences: 25

Context: ...k"][0].shape[-1] // compression_rate              decoder_input_ids = []             decoder_attention_mask = []     ...

[View in documentation](processing_dia.py_docs.md)

### `delay_array`

Occurrences: 3

Context: ...quence_idx >= seq_len => PAD.         """         delay_array = torch.tensor(delay_pattern, dtype=torch.int32) ...

[View in documentation](processing_dia.py_docs.md)

### `delay_pattern`

Occurrences: 23

Context: ...t     eos_token_id: int     pad_token_id: int     delay_pattern: list[int]     generation: bool   class DiaProces...

[View in documentation](processing_dia.py_docs.md)

### `delayed_decoder_input_ids`

Occurrences: 2

Context: ...l[:, :max_audio_len] = decoder_input_ids          delayed_decoder_input_ids = self.apply_audio_delay(             audio=prefi...

[View in documentation](processing_dia.py_docs.md)

### `downsampling_ratios`

Occurrences: 1

Context: ...sion_rate = math.prod(self.audio_tokenizer.config.downsampling_ratios)             max_encoded_sequence_len = input_aud...

[View in documentation](processing_dia.py_docs.md)

### `encoded_sequence_len`

Occurrences: 3

Context: ...) / base_pad_len) * base_pad_len                  encoded_sequence_len = current_audio_len // compression_rate          ...

[View in documentation](processing_dia.py_docs.md)

### `end_of_generation_idx`

Occurrences: 3

Context: ...um(dim=-1)         # -1 for the eos token         end_of_generation_idx = (             decoder_input_ids.shape[1] - (dec...

[View in documentation](processing_dia.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ioKwargs, total=False):     bos_token_id: int     eos_token_id: int     pad_token_id: int     delay_pattern: lis...

[View in documentation](processing_dia.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ils import AudioInput, make_list_of_audio from ...feature_extraction_utils import BatchFeature from ...processing_utils impo...

[View in documentation](processing_dia.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...de`] for more     information.      Args:         feature_extractor (`DiaFeatureExtractor`):             An instance ...

[View in documentation](processing_dia.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...tch_size, max_seq_len, num_channels),             fill_value=audio_pad_token_id,             dtype=torch.int, ...

[View in documentation](processing_dia.py_docs.md)

### `final_audio`

Occurrences: 3

Context: ...rom `build_indices`          Returns:             final_audio: delayed or reverted audio tokens of shape [bsz, ...

[View in documentation](processing_dia.py_docs.md)

### `gathered_audio`

Occurrences: 2

Context: ...annel_idx = torch.unbind(all_idx, dim=-1)         gathered_audio = audio[batch_idx, valid_sequence_idx, channel_id...

[View in documentation](processing_dia.py_docs.md)

### `get_audio_prompt_len`

Occurrences: 1

Context: ...nput_ids, audio_prompt_len, **kwargs)[0]      def get_audio_prompt_len(         self,         decoder_attention_mask: "t...

[View in documentation](processing_dia.py_docs.md)

### `hop_length`

Occurrences: 1

Context: ...            base_pad_len = self.feature_extractor.hop_length                 current_audio_len = math.ceil(pad...

[View in documentation](processing_dia.py_docs.md)

### `input_audios`

Occurrences: 4

Context: ...    audio = make_list_of_audio(audio)             input_audios = self.feature_extractor(audio, **audio_kwargs)  ...

[View in documentation](processing_dia.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...bels}."             )          batch_size = data["input_ids"].shape[0]         num_channels = len(delay_patte...

[View in documentation](processing_dia.py_docs.md)

### `input_values`

Occurrences: 1

Context: ...n zip(input_audios["padding_mask"], input_audios["input_values"]):                 # get current length with hop...

[View in documentation](processing_dia.py_docs.md)

### `is_soundfile_available`

Occurrences: 3

Context: ...args, ProcessorMixin, Unpack from ...utils import is_soundfile_available, is_torch_available   if is_torch_available():   ...

[View in documentation](processing_dia.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...pack from ...utils import is_soundfile_available, is_torch_available   if is_torch_available():     import torch  if i...

[View in documentation](processing_dia.py_docs.md)

### `make_list_of_audio`

Occurrences: 3

Context: ...al, Union  from ...audio_utils import AudioInput, make_list_of_audio from ...feature_extraction_utils import BatchFeat...

[View in documentation](processing_dia.py_docs.md)

### `mask_bos`

Occurrences: 2

Context: ...dx => BOS; sequence_idx >= seq_len => PAD         mask_bos = sequence_idx < 0         mask_pad = sequence_id...

[View in documentation](processing_dia.py_docs.md)

### `mask_pad`

Occurrences: 2

Context: ...> PAD         mask_bos = sequence_idx < 0         mask_pad = sequence_idx >= audio.shape[1]         final_au...

[View in documentation](processing_dia.py_docs.md)

### `math`

Occurrences: 3

Context: ...he License. """Processor class for Dia"""  import math from pathlib import Path from typing import Optio...

[View in documentation](processing_dia.py_docs.md)

### `max_audio_len`

Occurrences: 2

Context: ...eq_len = decoder_attention_mask.shape[-1]         max_audio_len = max_seq_len - max_delay         precomputed_idx...

[View in documentation](processing_dia.py_docs.md)

### `max_delay`

Occurrences: 4

Context: ...        num_channels = len(delay_pattern)         max_delay = max(delay_pattern)          # Voice cloning gen...

[View in documentation](processing_dia.py_docs.md)

### `max_encoded_sequence_len`

Occurrences: 2

Context: ...tokenizer.config.downsampling_ratios)             max_encoded_sequence_len = input_audios["padding_mask"][0].shape[-1] // co...

[View in documentation](processing_dia.py_docs.md)

### `max_seq_len`

Occurrences: 4

Context: ...        # prepare shift indices per delay         max_seq_len = decoder_attention_mask.shape[-1]         max_au...

[View in documentation](processing_dia.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ... if training) is added                 with torch.no_grad():                     audio = audio[None, ..., :...

[View in documentation](processing_dia.py_docs.md)

### `num_channels`

Occurrences: 15

Context: ...  batch_size = data["input_ids"].shape[0]         num_channels = len(delay_pattern)         max_delay = max(dela...

[View in documentation](processing_dia.py_docs.md)

### `num_valid_inputs`

Occurrences: 3

Context: ...io_bos_token_id                 )                 num_valid_inputs = encoded_sequence_len + 1 + max_delay  # sequenc...

[View in documentation](processing_dia.py_docs.md)

### `output_i`

Occurrences: 4

Context: ...tart_of_generation_idx.shape[0]):                 output_i = output_sequences[i, :, start_of_generation_idx[...

[View in documentation](processing_dia.py_docs.md)

### `output_kwargs`

Occurrences: 9

Context: ...o specify the `text` input to process.")          output_kwargs = self._merge_kwargs(             DiaProcessorKwa...

[View in documentation](processing_dia.py_docs.md)

### `output_labels`

Occurrences: 5

Context: ...      audio: Optional[AudioInput] = None,         output_labels: Optional[bool] = False,         **kwargs: Unpack...

[View in documentation](processing_dia.py_docs.md)

### `output_sequences`

Occurrences: 2

Context: ...tern,             revert=True,         )          output_sequences = self.apply_audio_delay(             audio=decod...

[View in documentation](processing_dia.py_docs.md)

### `pad_token_id`

Occurrences: 11

Context: ...:     bos_token_id: int     eos_token_id: int     pad_token_id: int     delay_pattern: list[int]     generation:...

[View in documentation](processing_dia.py_docs.md)

### `padding_len`

Occurrences: 3

Context: ...ent_audio_len // compression_rate                 padding_len = max_encoded_sequence_len - encoded_sequence_len...

[View in documentation](processing_dia.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...         max_encoded_sequence_len = input_audios["padding_mask"][0].shape[-1] // compression_rate              d...

[View in documentation](processing_dia.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...rgs": {             "padding": True,             "padding_side": "right",             "add_special_tokens": Fals...

[View in documentation](processing_dia.py_docs.md)

### `pathlib`

Occurrences: 1

Context: .... """Processor class for Dia"""  import math from pathlib import Path from typing import Optional, Union  f...

[View in documentation](processing_dia.py_docs.md)

### `precomputed_idx`

Occurrences: 9

Context: ...  max_audio_len = max_seq_len - max_delay         precomputed_idx = self.build_indices(             bsz=batch_size,...

[View in documentation](processing_dia.py_docs.md)

### `processing_csm`

Occurrences: 1

Context: ...ttern)      # Copied from transformers.models.csm.processing_csm.CsmProcessor.save_audio with Csm->Dia     def sav...

[View in documentation](processing_dia.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...processing_utils import AudioKwargs, ProcessingKwargs, ProcessorMi...

[View in documentation](processing_dia.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...       },         "common_kwargs": {             "return_tensors": "pt",         },     }   class DiaProcessor(Pro...

[View in documentation](processing_dia.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...15],             "generation": True,             "sampling_rate": 44100,         },         "common_kwargs": {   ...

[View in documentation](processing_dia.py_docs.md)

### `save_audio`

Occurrences: 2

Context: ...ansformers.models.csm.processing_csm.CsmProcessor.save_audio with Csm->Dia     def save_audio(         self,  ...

[View in documentation](processing_dia.py_docs.md)

### `saving_path`

Occurrences: 8

Context: ...         self,         audio: AudioInput,         saving_path: Union[str, Path, list[Union[str, Path]]],       ...

[View in documentation](processing_dia.py_docs.md)

### `seq_len`

Occurrences: 16

Context: ..._indices(             bsz=batch_size,             seq_len=max_seq_len,             num_channels=num_channel...

[View in documentation](processing_dia.py_docs.md)

### `sequence_idx`

Occurrences: 19

Context: ... "torch.Tensor"]:         """         Precompute (sequence_idx, all_idx) so that out[seq, channel] = in[seq - de...

[View in documentation](processing_dia.py_docs.md)

### `soundfile`

Occurrences: 2

Context: ...rt torch  if is_soundfile_available():     import soundfile as sf   class DiaAudioKwargs(AudioKwargs, total=F...

[View in documentation](processing_dia.py_docs.md)

### `start_of_generation_idx`

Occurrences: 5

Context: ...r_input_ids.device, dtype=torch.long)             start_of_generation_idx = audio_prompt_len[None].expand(decoder_input_ids...

[View in documentation](processing_dia.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...][:, :-1]          return BatchFeature(data=data, tensor_type=return_tensors)      def batch_decode(         se...

[View in documentation](processing_dia.py_docs.md)

### `text_kwargs`

Occurrences: 5

Context: ...kwargs: DiaAudioKwargs     _defaults = {         "text_kwargs": {             "padding": True,             "pad...

[View in documentation](processing_dia.py_docs.md)

### `torch`

Occurrences: 46

Context: ...h_available   if is_torch_available():     import torch  if is_soundfile_available():     import soundfil...

[View in documentation](processing_dia.py_docs.md)

### `transformers.models.csm.processing_csm.CsmProcessor.save_audio`

Occurrences: 1

Context: ....shape[1] - max(delay_pattern)      # Copied from transformers.models.csm.processing_csm.CsmProcessor.save_audio with Csm->Dia     def save_audio(         self,  ...

[View in documentation](processing_dia.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Dia"""  import math from pathlib import Path from typing import Optional, Union  from ...audio_utils impor...

[View in documentation](processing_dia.py_docs.md)

### `valid_sequence_idx`

Occurrences: 4

Context: ...r the range we clamp back to valid values         valid_sequence_idx = torch.clamp(sequence_idx, 0, seq_len - 1)      ...

[View in documentation](processing_dia.py_docs.md)

