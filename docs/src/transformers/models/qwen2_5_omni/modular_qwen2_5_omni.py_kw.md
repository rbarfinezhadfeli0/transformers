# Keywords: modular_qwen2_5_omni.py

**File**: `src/transformers/models/qwen2_5_omni/modular_qwen2_5_omni.py`
**Keywords extracted**: 750

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 4

Context: ...dardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `AMPBlock`

Occurrences: 2

Context: ...den_states)          return hidden_states   class AMPBlock(torch.nn.Module):     def __init__(         self,...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `AdaLayerNormZero`

Occurrences: 2

Context: ...elf.repeats, dim=1)         return code_embed   # AdaLayerNormZero # return with modulated x for attn input, and par...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `AttentiveStatisticsPooling`

Occurrences: 2

Context: ...return hidden_states * hidden_states_mean   class AttentiveStatisticsPooling(nn.Module):     """This class implements an atten...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `AudioEncoder`

Occurrences: 2

Context: ...             The chunk for conv and flash attn in AudioEncoder.         output_dim (`int`, *optional*, defaults ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...port librosa         >>> from transformers import AutoProcessor, Qwen2_5OmniTalkerForConditionalGeneration       ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_rope_utils import R...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `BytesIO`

Occurrences: 4

Context: ...le:          ```python         >>> from io import BytesIO         >>> from urllib.request import urlopen   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Cache`

Occurrences: 9

Context: ...wen2VLRotaryEmbedding  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...deo)."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `DiTAttention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class DiTAttention(nn.Module):     def __init__(self, config: Qwen2_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `DiTCodecEmbedding`

Occurrences: 2

Context: ...s   # Transformer backbone using DiT blocks class DiTCodecEmbedding(nn.Module):     def __init__(self, codec_num_embe...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `DiTDecoderLayer`

Occurrences: 3

Context: ...hidden)  # b d         return time_hidden   class DiTDecoderLayer(nn.Module):     def __init__(self, config: Qwen2_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `DiTInputEmbedding`

Occurrences: 2

Context: ....squeeze(-1)         return hidden_states   class DiTInputEmbedding(nn.Module):     def __init__(self, config: Qwen2_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `DiTMLP`

Occurrences: 2

Context: ...       return hidden_states   # FeedForward class DiTMLP(nn.Module):     def __init__(self, dim, mult=4, d...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `DiTTimestepEmbedding`

Occurrences: 2

Context: ...        return emb.type_as(hidden_states)   class DiTTimestepEmbedding(nn.Module):     def __init__(self, dim, freq_embe...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `DownSample1d`

Occurrences: 2

Context: ....pad_right]          return hidden_states   class DownSample1d(nn.Module):     def __init__(self, ratio=2, kerne...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ECAPA_TimeDelayNet`

Occurrences: 2

Context: ...)          return hidden_state + residual   class ECAPA_TimeDelayNet(torch.nn.Module):     """An implementation of the...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `FeedForward`

Occurrences: 1

Context: ...hift[:, None, :]         return hidden_states   # FeedForward class DiTMLP(nn.Module):     def __init__(self, d...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `FloatTensor`

Occurrences: 30

Context: ...tWithPast(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `GenerationMixin`

Occurrences: 4

Context: ..., layer_type_validation from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...onfig.encoder_layers)])         self.ln_post = nn.LayerNorm(config.d_model)         self.avg_pooler = nn.AvgP...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Llama`

Occurrences: 1

Context: ...     seq_len=seq_len,         )   # Modified from Llama with a different rotate function, will fixed in n...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...m transformers.models.llama.modeling_llama import LlamaRotaryEmbedding, rotate_half from transformers.models.qwen2_5_vl....

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `LongTensor`

Occurrences: 57

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.L...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ... from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ModuleList`

Occurrences: 15

Context: ...ng(2, config.output_dim)         self.layers = nn.ModuleList([Qwen2_5OmniAudioEncoderLayer(config) for _ in ra...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...shape[0] != 1 and return_audio:             raise NotImplementedError("Qwen2.5-Omni currently does not support batched ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Parameter`

Occurrences: 3

Context: ...al as F from torch import nn from torch.nn import Parameter  from transformers.models.llama.modeling_llama im...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `PreTrainedConfig`

Occurrences: 22

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...generation import ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Qwen2.5Omni model (Audio, Image, Video)."""  impo...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2AudioEncoderConfig`

Occurrences: 2

Context: ...dels.qwen2_audio.configuration_qwen2_audio import Qwen2AudioEncoderConfig from transformers.models.qwen2_audio.modeling_qwe...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2AudioEncoderLayer`

Occurrences: 2

Context: ...rs.models.qwen2_audio.modeling_qwen2_audio import Qwen2AudioEncoderLayer from transformers.models.qwen2_vl.modeling_qwen2_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2MLP`

Occurrences: 1

Context: ...yer_type == "sliding_attention" else None   class Qwen2MLP(Qwen2_5_VLMLP):     pass   class Qwen2_5OmniThink...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2VLRotaryEmbedding`

Occurrences: 2

Context: ...sformers.models.qwen2_vl.modeling_qwen2_vl import Qwen2VLRotaryEmbedding  from ...cache_utils import Cache from ...configu...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniAttention`

Occurrences: 1

Context: ... # Removes the value error as a workaround. class Qwen2_5OmniAttention(Qwen2_5_VLAttention):     def __init__(self, conf...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniAudioAttention`

Occurrences: 2

Context: ...deltas: Optional[torch.LongTensor] = None   class Qwen2_5OmniAudioAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniAudioEncoder`

Occurrences: 10

Context: ...iguration class to store the configuration of a [`Qwen2_5OmniAudioEncoder`]. It is used to instantiate a     Qwen2.5-Omni-T...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniAudioEncoderConfig`

Occurrences: 17

Context: ...     )         del self.tokens_per_second   class Qwen2_5OmniAudioEncoderConfig(Qwen2AudioEncoderConfig):     r"""     This is th...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniAudioEncoderLayer`

Occurrences: 4

Context: ...(attn_output)          return attn_output   class Qwen2_5OmniAudioEncoderLayer(Qwen2AudioEncoderLayer):     def __init__(self, c...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniBigVGANConfig`

Occurrences: 5

Context: ...(self)         super().__init__(**kwargs)   class Qwen2_5OmniBigVGANConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniConfig`

Occurrences: 7

Context: ...onfig)         super().__init__(**kwargs)   class Qwen2_5OmniConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniDiTConfig`

Occurrences: 11

Context: ...embeddings=tie_word_embeddings, **kwargs)   class Qwen2_5OmniDiTConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniDiTRotaryEmbedding`

Occurrences: 2

Context: ...en2Wav     # ############################   class Qwen2_5OmniDiTRotaryEmbedding(LlamaRotaryEmbedding):     def __init__(self, con...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniForConditionalGeneration`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`Qwen2_5OmniForConditionalGeneration`]. It is used to instantiate a Qwen2.5Omni     mo...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniPreTrainedModel`

Occurrences: 8

Context: ...r_config.get_text_config(*args, **kwargs)   class Qwen2_5OmniPreTrainedModel(Qwen2_5_VLPreTrainedModel):     config: Qwen2_5Om...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniPreTrainedModelForConditionalGeneration`

Occurrences: 4

Context: ...text"]     _can_compile_fullgraph = False   class Qwen2_5OmniPreTrainedModelForConditionalGeneration(Qwen2_5OmniPreTrainedModel):     input_modalities...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniProcessor`

Occurrences: 3

Context: ... correspond to the value used in the             `Qwen2_5OmniProcessor` class.         encoder_layers (`int`, *optional*...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniRotaryEmbedding`

Occurrences: 1

Context: ...indices, :]          return hidden_states   class Qwen2_5OmniRotaryEmbedding(Qwen2VLRotaryEmbedding):     def __init__(self, c...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniTalkerCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class Qwen2_5OmniTalkerCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniTalkerConfig`

Occurrences: 10

Context: ...onfig          super().__init__(**kwargs)   class Qwen2_5OmniTalkerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniTalkerForConditionalGeneration`

Occurrences: 10

Context: ...iguration class to store the configuration of a [`Qwen2_5OmniTalkerForConditionalGeneration`]. It is used to instantiate an     Qwen2.5-Omni-...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniTalkerModel`

Occurrences: 3

Context: ..._part: Optional[torch.FloatTensor] = None   class Qwen2_5OmniTalkerModel(Qwen2_5_VLTextModel):     config: Qwen2_5OmniTalk...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniTextConfig`

Occurrences: 8

Context: ...ut_dim         del self.encoder_layerdrop   class Qwen2_5OmniTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniThinkerCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class Qwen2_5OmniThinkerCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniThinkerConfig`

Occurrences: 15

Context: ...mport Qwen2_5OmniThinkerForConditionalGeneration, Qwen2_5OmniThinkerConfig, Qwen2_5OmniAudioEncoderConfig, Qwen2_5OmniVision...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniThinkerForConditionalGeneration`

Occurrences: 12

Context: ...iguration class to store the configuration of a [`Qwen2_5OmniThinkerForConditionalGeneration`]. It is used to instantiate an     Qwen2.5-Omni-...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniThinkerTextModel`

Occurrences: 3

Context: ...  class Qwen2MLP(Qwen2_5_VLMLP):     pass   class Qwen2_5OmniThinkerTextModel(Qwen2_5_VLTextModel):     config: Qwen2_5OmniText...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniToken2WavBigVGANModel`

Occurrences: 4

Context: ...am as input and predict waveform.     """ ) class Qwen2_5OmniToken2WavBigVGANModel(Qwen2_5OmniPreTrainedModel):     config: Qwen2_5O...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniToken2WavConfig`

Occurrences: 9

Context: ..._sizes         super().__init__(**kwargs)   class Qwen2_5OmniToken2WavConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniToken2WavDiTModel`

Occurrences: 4

Context: ...nput and predict mel spectrogram.     """ ) class Qwen2_5OmniToken2WavDiTModel(Qwen2_5OmniPreTrainedModel):     config: Qwen2_5O...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniToken2WavModel`

Occurrences: 10

Context: ...iguration class to store the configuration of a [`Qwen2_5OmniToken2WavModel`].     It is used to instantiate the Qwen2.5-Omni...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniVisionAttention`

Occurrences: 2

Context: ...= output.to(orig_dtype)     return output   class Qwen2_5OmniVisionAttention(nn.Module):     def __init__(self, config: Qwen2_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniVisionBlock`

Occurrences: 3

Context: ...j(attn_output)         return attn_output   class Qwen2_5OmniVisionBlock(Qwen2_5_VLVisionBlock):     def __init__(self, co...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniVisionEncoder`

Occurrences: 8

Context: ...ansformers import Qwen2_5OmniVisionEncoderConfig, Qwen2_5OmniVisionEncoder      >>> # Initializing a Qwen2_5OmniVisionEncode...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniVisionEncoderConfig`

Occurrences: 16

Context: ...e   logger = logging.get_logger(__name__)   class Qwen2_5OmniVisionEncoderConfig(Qwen2_5_VLVisionConfig):     r"""     This is the...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5_OmniAdaLayerNormZero`

Occurrences: 2

Context: ... input, and params for later mlp modulation class Qwen2_5_OmniAdaLayerNormZero(nn.Module):     def __init__(self, dim):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5_OmniAdaLayerNormZero_Final`

Occurrences: 2

Context: ... for attn input, cuz no more mlp modulation class Qwen2_5_OmniAdaLayerNormZero_Final(nn.Module):     def __init__(self, dim):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Qwen2_5_VLVisionConfig`

Occurrences: 2

Context: ...models.qwen2_5_vl.configuration_qwen2_5_vl import Qwen2_5_VLVisionConfig from transformers.models.qwen2_5_vl.modeling_qwen...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `QwenOmni`

Occurrences: 2

Context: ...ts to 152064):             Vocabulary size of the QwenOmni model. Defines the number of different tokens tha...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Res2NetBlock`

Occurrences: 2

Context: ...self.activation(self.conv(hidden_states))   class Res2NetBlock(torch.nn.Module):     def __init__(self, in_chann...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `RopeParameters`

Occurrences: 9

Context: ...t, ModelOutput from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `RungeKutta4ODESolver`

Occurrences: 2

Context: ...eform, min=-1.0, max=1.0).squeeze().cpu()   class RungeKutta4ODESolver:     def __init__(self, function, initial_value):...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `SinusPositionEmbedding`

Occurrences: 2

Context: ...output   # time step conditioning embedding class SinusPositionEmbedding(nn.Module):     def __init__(self, dim):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `SinusoidsPositionEmbedding`

Occurrences: 3

Context: ... (hidden_states,)          return outputs   class SinusoidsPositionEmbedding(nn.Module):     def __init__(self, length, channe...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `SnakeBeta`

Occurrences: 4

Context: ...* ff_output          return hidden_states   class SnakeBeta(nn.Module):     """     A modified Snake function...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `SqueezeExcitationBlock`

Occurrences: 5

Context: ...          The number of attention channels in the SqueezeExcitationBlock.         enc_res2net_scale (`int`, *optional*, de...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `SqueezeExcitationRes2NetBlock`

Occurrences: 2

Context: ...unsqueeze(2)          return pooled_stats   class SqueezeExcitationRes2NetBlock(nn.Module):     """An implementation of building ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `TimeDelayNetBlock`

Occurrences: 7

Context: ...dec(k) * sin)     return q_embed, k_embed   class TimeDelayNetBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `TorchActivation1d`

Occurrences: 3

Context: ...ride, groups=channels)         return out   class TorchActivation1d(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     check_torch_load_is_safe...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...   if not callable(activation):             raise TypeError("Activation function must be callable")         s...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `UpSample1d`

Occurrences: 2

Context: ...normalized_filter.view(1, 1, kernel_size)   class UpSample1d(nn.Module):     def __init__(self, ratio=2, kerne...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...f.num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `__init__`

Occurrences: 95

Context: ...del_type = "qwen2_5_omni_vision_encoder"      def __init__(         self,         depth=32,         hidden_s...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_compute_statistics`

Occurrences: 3

Context: ...type, device=device)         return mask      def _compute_statistics(self, x, m, dim=2):         mean = (m * x).sum(di...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_compute_step`

Occurrences: 2

Context: ...k1 + 3 * (k2 + k3) + k4) * time_step / 8      def _compute_step(self, function, time_start, time_step, time_end, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_create_block_diff`

Occurrences: 2

Context: ...near(config.hidden_size, config.mel_dim)      def _create_block_diff(self, hidden_states):         batch, seq_len = hi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_freeze_parameters`

Occurrences: 1

Context: ...inal processing         self.post_init()      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 2

Context: ..._cnn.bool(),         )      # Ignore copy     def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         "...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_get_initial_cache_position`

Occurrences: 2

Context: ...reply_part=thinker_reply_part,         )      def _get_initial_cache_position(self, seq_length, device, model_kwargs):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_get_padding`

Occurrences: 7

Context: ...ion=dilation[0],                     padding=self._get_padding(kernel_size, dilation[0]),                 ),    ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_iter`

Occurrences: 2

Context: ...hunk in `token_indices`.         """          def _iter():             i, start_idx = 0, 0  # skip bos to...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_length_to_mask`

Occurrences: 2

Context: ...       padding_mode="reflect",         )      def _length_to_mask(self, length, max_len=None, dtype=None, device=No...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_linear_interpolation`

Occurrences: 2

Context: ...ue_start         ), function_value_start      def _linear_interpolation(self, time_start, time_end, value_start, value_en...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ...es = ["image", "video", "audio", "text"]      def _prepare_4d_causal_attention_mask_with_cache_position(         self,         attention_mask: torch.Tens...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_prepare_attention_mask`

Occurrences: 2

Context: ...: nn.Module):         self.conv1 = value      def _prepare_attention_mask(self, inputs_tensor: torch.Tensor, cu_seqlens: to...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_rk4_step`

Occurrences: 2

Context: ...= 1 / 3         self._two_thirds = 2 / 3      def _rk4_step(self, function, time_start, time_step, time_end, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `_update_model_kwargs_for_generation`

Occurrences: 2

Context: ...ds"] = None          return model_inputs      def _update_model_kwargs_for_generation(         self,         outputs: ModelOutput,     ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ... `"silu"` and `"gelu_new"` are supported.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `activation_fn`

Occurrences: 1

Context: ...f.fc1(hidden_states)         hidden_states = self.activation_fn(hidden_states)         hidden_states = self.fc2(h...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `activation_function`

Occurrences: 3

Context: ...ut ratio for the attention probabilities.         activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `activation_post`

Occurrences: 2

Context: ...tion_sizes)             ]         )          self.activation_post = TorchActivation1d(             activation=Snake...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...ext = processor.apply_chat_template(conversation, add_generation_prompt=True, tokenize=False)         >>> audios = [ libr...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `aftercnn_lens`

Occurrences: 4

Context: ...nput_features,         feature_lens=None,         aftercnn_lens=None,         **kwargs,     ):         r"""      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `amplitude_spectrum`

Occurrences: 2

Context: ...s_mel_spectrogram(self, mel_spectrogram):         amplitude_spectrum = torch.exp(mel_spectrogram)         decibel_spec...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `amplitude_to_db`

Occurrences: 2

Context: ...db)) - max_value, -max_value, max_value)      def amplitude_to_db(self, amplitude, min_db_level):         min_level...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `apply_cfg`

Occurrences: 8

Context: ...code_embed_uncond: Optional[bool] = None,         apply_cfg: Optional[bool] = True,     ):         if apply_c...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...  ]},         >>> ]          >>> text = processor.apply_chat_template(conversation, add_generation_prompt=True, tokeniz...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...t rotate function, will fixed in next release def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `apply_rotary_pos_emb_vision`

Occurrences: 3

Context: ...       return input_lengths, output_lengths   def apply_rotary_pos_emb_vision(tensor: torch.Tensor, freqs: torch.Tensor) -> tor...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `as_tensor`

Occurrences: 1

Context: ...    ) < length.unsqueeze(1)          mask = torch.as_tensor(mask, dtype=dtype, device=device)         return ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attention_channels`

Occurrences: 4

Context: ...tensor.     """      def __init__(self, channels, attention_channels=128):         super().__init__()          self.ep...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attention_dropout`

Occurrences: 19

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attention_interface`

Occurrences: 9

Context: ...(cu_seqlens[1:] - cu_seqlens[:-1]).max()          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attention_mask`

Occurrences: 65

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...ts.to(query.dtype)          # linear proj         attention_output = self.to_out[0](attention_weights)         atten...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attention_weights`

Occurrences: 6

Context: ...NCTIONS[self.config._attn_implementation]         attention_weights, _ = attention_interface(             self,      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attn_impl`

Occurrences: 5

Context: ...Config):         super().__init__(config)         attn_impl = config._attn_implementation         if config._...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...odel._from_config(             config.dit_config, attn_implementation=attn_impl         )         self.code2wav_bigvgan...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attn_norm`

Occurrences: 2

Context: ...block=0):         super().__init__()         self.attn_norm = Qwen2_5_OmniAdaLayerNormZero(config.hidden_size...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attn_output`

Occurrences: 15

Context: ...CTIONS[self.config._attn_implementation]          attn_output, _ = attention_interface(             self,      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attn_outputs`

Occurrences: 2

Context: ..._states, value_states)             ]              attn_outputs = [                 attention_interface(         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `attribute_map`

Occurrences: 2

Context: ...`"""      model_type = "qwen2_5_omni_thinker"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_bos`

Occurrences: 1

Context: ...d("Qwen/Qwen2-Audio-7B")          >>> prompt = "<|audio_bos|><|AUDIO|><|audio_eos|>Generate the caption in En...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_bos_eos_token`

Occurrences: 1

Context: ...elf.max_source_positions, embed_dim)         self.audio_bos_eos_token = nn.Embedding(2, config.output_dim)         self...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_chunk_index`

Occurrences: 6

Context: ...nk_indexes) else None                             audio_chunk_index = audio_chunk_indexes[j] if j < len(audio_chunk_i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_chunk_indexes`

Occurrences: 4

Context: ...ntoken_per_chunk, st_idx)                         audio_chunk_indexes = self.get_chunked_index(audio_llm_pos_ids[0], t_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_config`

Occurrences: 17

Context: ...ializing a Qwen2_5OmniAudioEncoder config     >>> audio_config = Qwen2_5OmniAudioEncoderConfig()      >>> # Init...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_end_token_id`

Occurrences: 8

Context: ...t token index to encode the audio prompt.         audio_end_token_id (`int`, *optional*, defaults to 151648):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_eos`

Occurrences: 1

Context: ...")          >>> prompt = "<|audio_bos|><|AUDIO|><|audio_eos|>Generate the caption in English:"         >>> ur...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_feat_lengths`

Occurrences: 2

Context: ...            audio_feature_lengths = None          audio_feat_lengths, audio_output_lengths = self.audio_tower._get_fea...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_feature_attention_mask`

Occurrences: 1

Context: ...=None,         input_audio_features=None,         audio_feature_attention_mask=None,         audio_feature_lengths=None,        ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_feature_lengths`

Occurrences: 22

Context: ..._mask: Optional[torch.LongTensor] = None,         audio_feature_lengths: Optional[torch.LongTensor] = None,     ):       ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_features`

Occurrences: 8

Context: ...tercnn_lens=audio_feat_lengths,         )         audio_features = audio_outputs.last_hidden_state          if aud...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_ids_mask`

Occurrences: 3

Context: ...gs.get("input_features") is not None:             audio_ids_mask = input_ids == self.config.thinker_config.audio_t...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_idx`

Occurrences: 5

Context: ...,             )             image_idx, video_idx, audio_idx = 0, 0, 0             for i, input_ids in enumera...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_len`

Occurrences: 6

Context: ..._pos_ids_list) > 0 else 0                         audio_len = ((audio_seqlens[audio_idx] - 1) // 2 + 1 - 2) /...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_llm_pos_ids`

Occurrences: 3

Context: ...1) // 2 + 1 - 2) // 2 + 1                         audio_llm_pos_ids = torch.arange(audio_len).view(1, -1).expand(3, -...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_mask`

Occurrences: 4

Context: ...ds.device, inputs_embeds.dtype)             _, _, audio_mask = self.get_placeholder_mask(input_ids, inputs_emb...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_mask_tensor`

Occurrences: 2

Context: ...ueeze(-1).expand_as(embeds_to_talker)             audio_mask_tensor = torch.zeros(                 [audio_ids_mask.su...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_nums`

Occurrences: 5

Context: ..._mask[i]]                 image_nums, video_nums, audio_nums = 0, 0, 0                 vision_start_indices = ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_output_lengths`

Occurrences: 3

Context: ...ature_lengths = None          audio_feat_lengths, audio_output_lengths = self.audio_tower._get_feat_extract_output_lengt...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_outputs`

Occurrences: 2

Context: ... None else feature_attention_mask.sum(-1)         audio_outputs = self.audio_tower(             input_features,  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_seqlens`

Occurrences: 4

Context: ...        use_audio_in_video: bool = False,         audio_seqlens: Optional[torch.LongTensor] = None,         secon...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_start_token_id`

Occurrences: 12

Context: ...nds of the chunk of audio and video data.         audio_start_token_id (`int`, *optional*, defaults to 151647):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_token_id`

Occurrences: 8

Context: ...  "video_token_id": "video_token_index",         "audio_token_id": "audio_token_index",     }     sub_configs = { ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_token_index`

Occurrences: 11

Context: ...e config dictionary of the text backbone.         audio_token_index (`int`, *optional*, defaults to 151646):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_tower`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.audio_tower = Qwen2_5OmniAudioEncoder._from_config(config.aud...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `audio_url`

Occurrences: 2

Context: ...jpg"},         >>>             {"type": "audio", "audio_url": "https://qianwen-res.oss-cn-beijing.aliyuncs.co...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     check_torch_load_is_safe,     logging, ) fro...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `avg_pooler`

Occurrences: 2

Context: ..._post = nn.LayerNorm(config.d_model)         self.avg_pooler = nn.AvgPool1d(2, stride=2)         self.proj = n...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `base_model_prefix`

Occurrences: 3

Context: ...nMixin):     config: Qwen2_5OmniThinkerConfig     base_model_prefix = "thinker"     _tied_weights_keys = {"lm_head.we...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...parallel plan for base model `Qwen25OmniText`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...t_ids.size(1):]          >>> response = processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `batch_mask`

Occurrences: 3

Context: ... device=tensor_list[0].device,         )          batch_mask = torch.zeros(             (len(tensor_len), max_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `batch_mask_after_cnn`

Occurrences: 3

Context: ..._after_cnn = feature_lens_after_cnn.max()         batch_mask_after_cnn = torch.zeros(             (len(tensor_len), max_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `batch_size`

Occurrences: 43

Context: ...at,         cache_position: torch.Tensor,         batch_size: int,     ):         """         Creates a causal...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `bigvgan_config`

Occurrences: 10

Context: ...ponsible for generating mel-spectrograms.         bigvgan_config ([`BigVGAN_Args`], *optional*):             Confi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `block_diff`

Occurrences: 6

Context: ...idden_states, timestep, position_embeddings=None, block_diff=None     ):  # x: noised input, t: time embedding...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `block_i`

Occurrences: 2

Context: ...vice) // self.block_size  # [seq_length]          block_i = block_indices.unsqueeze(1)  # [seq_length, 1]  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `block_index`

Occurrences: 2

Context: ...esblocks[layer_index * self.num_residual_blocks + block_index](hidden_representation)                 for block...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `block_indices`

Occurrences: 3

Context: ...n_states.shape[0], hidden_states.shape[1]         block_indices = torch.arange(seq_len, device=hidden_states.devi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `block_j`

Occurrences: 2

Context: ...k_indices.unsqueeze(1)  # [seq_length, 1]         block_j = block_indices.unsqueeze(0)  # [1, seq_length]  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `block_size`

Occurrences: 6

Context: ...e,         max_position_embeddings=32768,         block_size=24,         look_ahead_layers=[10],         look_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `blockwise_difference`

Occurrences: 2

Context: ...rotary_embed(hidden_states, position_ids)         blockwise_difference = self._create_block_diff(hidden_states)         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `bos_len`

Occurrences: 13

Context: ..._pos_ids_list) > 0 else 0                         bos_len = 1                         llm_pos_ids_list.appe...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...          talker_text_bos_token = speaker_params["bos_token"]         talker_input_text_ids = torch.cat(     ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `cache_dir`

Occurrences: 5

Context: ...        *model_args,         config=None,         cache_dir=None,         ignore_mismatched_sizes=False,     ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `cache_position`

Occurrences: 24

Context: ...: torch.device,         min_dtype: float,         cache_position: torch.Tensor,         batch_size: int,     ):   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...g_qwen2_vl import Qwen2VLRotaryEmbedding  from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `cached_file`

Occurrences: 2

Context: ..._is_safe,     logging, ) from ...utils.hub import cached_file   logger = logging.get_logger(__name__)   class Q...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `causal_mask`

Occurrences: 13

Context: ...and requires no inversion or slicing.             causal_mask = attention_mask         else:             causal...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 2

Context: ...(     TransformersKwargs,     auto_docstring,     check_torch_load_is_safe,     logging, ) from ...utils.hub import cached_f...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `chunk_lengths`

Occurrences: 7

Context: ...ature_lens / (self.n_window * 2)).long()          chunk_lengths = torch.tensor(             [self.n_window * 2] *...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `chunk_list`

Occurrences: 2

Context: ... == 0, self.n_window * 2, chunk_lengths)          chunk_list = input_features.split(chunk_lengths.tolist(), di...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `chunk_num`

Occurrences: 3

Context: ...         mel length after cnn         """         chunk_num = torch.ceil(feature_lens / (self.n_window * 2))....

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...hidden_states.dtype == torch.float16:             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 2

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         ```"""          output_attentio...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `code`

Occurrences: 8

Context: ...num_embeds + 1, codec_dim)      def forward(self, code, drop_code=False):         if drop_code:         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `code_embed`

Occurrences: 8

Context: ...,         condition_vector: torch.Tensor,         code_embed: torch.Tensor,         drop_audio_cond: Optional[...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `code_embed_uncond`

Occurrences: 3

Context: ... drop_audio_cond: Optional[bool] = False,         code_embed_uncond: Optional[bool] = None,         apply_cfg: Option...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `codebook_size`

Occurrences: 2

Context: ...del = Qwen2_5OmniTalkerModel(config)         self.codebook_size = config.vocab_size         self.codec_head = nn....

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `codec_bos_token`

Occurrences: 4

Context: ...ze, self.codebook_size, bias=False)          self.codec_bos_token = config.tts_codec_start_token_id         self.co...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `codec_dim`

Occurrences: 2

Context: ...Module):     def __init__(self, codec_num_embeds, codec_dim, repeats):         super().__init__()         sel...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `codec_embed`

Occurrences: 2

Context: ...t__()         self.repeats = repeats         self.codec_embed = nn.Embedding(codec_num_embeds + 1, codec_dim)  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `codec_embeds`

Occurrences: 2

Context: .... Inference tokens after second token             codec_embeds = self.get_input_embeddings()(input_ids)         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `codec_eos_token`

Occurrences: 1

Context: ...en = config.tts_codec_start_token_id         self.codec_eos_token = config.tts_codec_end_token_id         self.code...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `codec_head`

Occurrences: 2

Context: ...lf.codebook_size = config.vocab_size         self.codec_head = nn.Linear(config.hidden_size, self.codebook_siz...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `codec_mask_token`

Occurrences: 2

Context: ...oken = config.tts_codec_pad_token_id         self.codec_mask_token = config.tts_codec_mask_token_id          self.te...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `codec_num_embeds`

Occurrences: 2

Context: ...CodecEmbedding(nn.Module):     def __init__(self, codec_num_embeds, codec_dim, repeats):         super().__init__() ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `codec_pad_token`

Occurrences: 3

Context: ...oken = config.tts_codec_end_token_id         self.codec_pad_token = config.tts_codec_pad_token_id         self.code...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...model (Audio, Image, Video)."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...config, device=device)      @staticmethod     def compute_default_rope_parameters(         config: Optional[Qwen2_5OmniDiTConfig] =...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `condition_vector`

Occurrences: 13

Context: ...         speaker_embedding: torch.Tensor,         condition_vector: torch.Tensor,         code_embed: torch.Tensor, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `conditioning_vector`

Occurrences: 6

Context: ...h.no_grad()     def sample(         self,         conditioning_vector,         reference_mel_spectrogram,         quant...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...bedding  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `conv_post`

Occurrences: 2

Context: ...self.num_upsample_layers))         )         self.conv_post = nn.Conv1d(             config.upsample_initial_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `conv_pre`

Occurrences: 2

Context: ...layers = len(config.upsample_rates)          self.conv_pre = nn.Conv1d(config.mel_dim, config.upsample_initi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 2

Context: ..._seqlens,  # pass cu seq lens for FA2             cu_seq_lens_k=cu_seqlens,             max_length_q=max_seqlen, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 2

Context: ...ut,             scaling=self.scaling,             cu_seq_lens_q=cu_seqlens,  # pass cu seq lens for FA2          ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `cu_seqlens`

Occurrences: 36

Context: ...elf,         hidden_states: torch.Tensor,         cu_seqlens: Optional[torch.Tensor] = None,         attention...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `cu_seqlens_now`

Occurrences: 3

Context: ...um in self.fullatt_block_indexes:                 cu_seqlens_now = cu_seqlens             else:                 cu...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `cu_seqlens_q`

Occurrences: 2

Context: ...owing factors:             #  - FA2 requires that cu_seqlens_q must have dtype int32             #  - torch.onnx...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `cu_window_seqlens`

Occurrences: 6

Context: ...self.rot_pos_emb(grid_thw)          window_index, cu_window_seqlens = self.get_window_index(grid_thw)         cu_wind...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `current_chunk`

Occurrences: 3

Context: ...i, start_idx = 0, 0  # skip bos token             current_chunk = 1             while i < len(token_indices):  # ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `current_index`

Occurrences: 6

Context: ...        solution[0] = self.initial_value          current_index = 1         current_value = self.initial_value   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `current_value`

Occurrences: 5

Context: ....initial_value          current_index = 1         current_value = self.initial_value         for time_start, time...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `custom_intro`

Occurrences: 8

Context: ...###############   @dataclass @auto_docstring(     custom_intro="""     Base class for Qwen2.5OmniThinker causal ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `d_model`

Occurrences: 8

Context: ...ten named feed-forward) layer in encoder.         d_model (`int`, *optional*, defaults to 1280):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import n...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `decibel_spectrum`

Occurrences: 2

Context: ...ude_spectrum = torch.exp(mel_spectrogram)         decibel_spectrum = self.amplitude_to_db(amplitude_spectrum, -115) ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `delta_f`

Occurrences: 2

Context: ... // 2      # Compute Kaiser window parameters     delta_f = 4 * half_width     attenuation = 2.285 * (half_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `delta_value`

Occurrences: 2

Context: ...    time_step = time_end - time_start             delta_value, _ = self._compute_step(self.function, time_start...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `disable_talker`

Occurrences: 1

Context: ...{list(self.speaker_map.keys())} loaded")      def disable_talker(self):         if hasattr(self, "talker"):       ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `dit_config`

Occurrences: 10

Context: ...Config`] for more information.      Args:         dit_config ([`DiT_Args`], *optional*):             Configura...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ..._new_tokens": talker_max_new_tokens,             "do_sample": talker_do_sample,             "top_k": talker_t...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `down_kernel_size`

Occurrences: 2

Context: ...nt = 2,         up_kernel_size: int = 12,         down_kernel_size: int = 12,     ):         super().__init__()     ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `down_ratio`

Occurrences: 2

Context: ...   activation,         up_ratio: int = 2,         down_ratio: int = 2,         up_kernel_size: int = 12,      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `drop_audio_cond`

Occurrences: 3

Context: ...Tensor,         code_embed: torch.Tensor,         drop_audio_cond: Optional[bool] = False,         code_embed_uncon...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `drop_audio_conditioning`

Occurrences: 3

Context: ...       quantized_code,         time_step,         drop_audio_conditioning=False,         drop_code=False,         apply_cfg...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `drop_code`

Occurrences: 7

Context: ...beds + 1, codec_dim)      def forward(self, code, drop_code=False):         if drop_code:             code = ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `each_audio_states`

Occurrences: 8

Context: ... dim=0)         token_audio_list = []         for each_audio_states in hidden_states_list:             each_audio_sta...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...en2_5_VLTextModel,     Qwen2_5_VLVisionBlock,     eager_attention_forward, ) from transformers.models.qwen2_audio.configura...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ed_audio`

Occurrences: 4

Context: ...ns and remain_audios > 0:                         ed_audio = input_tokens.index(audio_token_id, st)         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ed_image`

Occurrences: 4

Context: ...ns and remain_images > 0:                         ed_image = input_tokens.index(image_token_id, st)         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ed_video`

Occurrences: 5

Context: ...ns and remain_videos > 0:                         ed_video = input_tokens.index(video_token_id, st)         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `elementwise_affine`

Occurrences: 3

Context: ..., dim * 6)          self.norm = nn.LayerNorm(dim, elementwise_affine=False, eps=1e-6)      def forward(self, hidden_st...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `emb_dim`

Occurrences: 6

Context: ...dforward layer in each transformer block.         emb_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `embed_dim`

Occurrences: 20

Context: ...g,     ):         super().__init__()         self.embed_dim = config.d_model         self.num_heads = config....

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `embed_scale`

Occurrences: 1

Context: ...itions = config.max_source_positions         self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `embedding_size`

Occurrences: 6

Context: ... token index to encode the end of vision.         embedding_size (`int`, *optional*, defaults to 3584):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `embeds_to_talker`

Occurrences: 14

Context: ...Generate speech tokens from talker module         embeds_to_talker = thinker_result.hidden_states[0][0].clone().to(i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `enable_audio_output`

Occurrences: 7

Context: ...ration of the underlying codec sub-model.         enable_audio_output (`bool`, *optional*, defaults to `True`): Whether...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `enable_talker`

Occurrences: 4

Context: ...  if config.enable_audio_output:             self.enable_talker()         self.post_init()      def enable_talker...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `enc_attention_channels`

Occurrences: 5

Context: ... dilations for each layer in the encoder.         enc_attention_channels (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `enc_channels`

Occurrences: 16

Context: ...     The dimension of the encoder output.         enc_channels (`list[int]`, *optional*, defaults to `[256, 256,...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `enc_dilations`

Occurrences: 9

Context: ...rnel sizes for each layer in the encoder.         enc_dilations (`list[int]`, *optional*, defaults to `[1, 2, 3, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `enc_dim`

Occurrences: 6

Context: ...ion of the pre-trained speaker embedding.         enc_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `enc_emb_dim`

Occurrences: 5

Context: ...dropout rate for the transformer blocks.          enc_emb_dim (`int`, *optional*, defaults to 192):            ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `enc_kernel_sizes`

Occurrences: 9

Context: ...each TDNN/SERes2Net layer in the encoder.         enc_kernel_sizes (`list[int]`, *optional*, defaults to `[5, 3, 3, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `enc_se_channels`

Occurrences: 5

Context: ...cale of the Res2Net block in the encoder.         enc_se_channels (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `encoder_attention_heads`

Occurrences: 4

Context: ...2):             Number of encoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 20):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 3

Context: ...tention layer in the Transformer encoder.         encoder_ffn_dim (`int`, *optional*, defaults to 5120):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...tion_mask(hidden_states, cu_seqlens)          for encoder_layer in self.layers:             layer_outputs = encod...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ...    self.output_dim = output_dim         del self.encoder_layerdrop   class Qwen2_5OmniTextConfig(PreTrainedConfig): ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...            `Qwen2_5OmniProcessor` class.         encoder_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `eos_embedding`

Occurrences: 2

Context: ...type=torch.long, device=input_ids.device)         eos_embedding = thinker_embed_tokens(eos_token).to(input_ids.de...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `eos_len`

Occurrences: 13

Context: ..._pos_ids_list) > 0 else 0                         eos_len = 1                         llm_pos_ids_list.appe...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...         ],             dim=1,         )          eos_token = torch.tensor([[self.talker.text_eos_token]], dt...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...  "temperature": talker_temperature,             "eos_token_id": talker_eos_token_id,             "repetition_pe...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `expand_as`

Occurrences: 6

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `feature_attention_mask`

Occurrences: 17

Context: ...       input_features: torch.FloatTensor,         feature_attention_mask: Optional[torch.LongTensor] = None,         audio...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...nt'][1]['audio_url'] ).read()), sr=self.processor.feature_extractor.sampling_rate) ]         >>> images, videos = pro...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `feature_lens`

Occurrences: 8

Context: ...rd(         self,         input_features,         feature_lens=None,         aftercnn_lens=None,         **kwarg...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `feature_lens_after_cnn`

Occurrences: 3

Context: ...d_tensor[i, :, :length] = tensor_list[i]          feature_lens_after_cnn = (tensor_len - 1) // 2 + 1         max_len_after...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `feature_sequence_length`

Occurrences: 1

Context: ...ntion_mask (`torch.Tensor` of shape `(batch_size, feature_sequence_length)`, *optional*):             Mask to avoid perform...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ff_mult`

Occurrences: 6

Context: ...ttention heads in each transformer block.         ff_mult (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ff_norm`

Occurrences: 2

Context: ...backward_block = look_backward_block         self.ff_norm = nn.LayerNorm(config.hidden_size, elementwise_af...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ff_output`

Occurrences: 2

Context: ... scale_mlp[:, None]) + shift_mlp[:, None]         ff_output = self.ff(norm)         hidden_states = hidden_st...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `fill_value`

Occurrences: 3

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=device            ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.final_layer_norm(hidden_states)         hidden_states = self.fc1(h...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `force_download`

Occurrences: 5

Context: ...e,         ignore_mismatched_sizes=False,         force_download=False,         local_files_only=False,         to...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `forward`

Occurrences: 34

Context: ...sionality of the "intermediate" (often named feed-forward) layer in encoder.         d_model (`int`, *optio...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `freq_embed_dim`

Occurrences: 3

Context: ...Embedding(nn.Module):     def __init__(self, dim, freq_embed_dim=256):         super().__init__()         self.tim...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `from`

Occurrences: 66

Context: ...Omni model (Audio, Image, Video)."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...nker = Qwen2_5OmniThinkerForConditionalGeneration.from_pretrained("Qwen/Qwen2.5-Omni-7B")         >>> processor = Q...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...i >= self.max_window_layers                 else "full_attention"                 for i in range(self.num_hidden_l...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `full_like`

Occurrences: 1

Context: ... = torch.cat(             [                 torch.full_like(input_ids, fill_value=self.talker.codec_mask_toke...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `fullatt_block_indexes`

Occurrences: 3

Context: ...w_size=112,         out_hidden_size=3584,         fullatt_block_indexes=[7, 15, 23, 31],         initializer_range=0.02, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `function_value_start`

Occurrences: 7

Context: ...on, time_start, time_step, time_end, value_start, function_value_start=None):         k1 = function_value_start if funct...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `gate_mlp`

Occurrences: 4

Context: ...t_msa, scale_msa, gate_msa, shift_mlp, scale_mlp, gate_mlp = torch.chunk(emb, 6, dim=1)          hidden_stat...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `gate_msa`

Occurrences: 4

Context: ...ear(self.silu(emb))         shift_msa, scale_msa, gate_msa, shift_mlp, scale_mlp, gate_mlp = torch.chunk(emb...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         activation_dropout (`flo...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `generate`

Occurrences: 10

Context: ...True` or `False`         >>> generation = thinker.generate(**inputs, max_new_tokens=2048)         >>> genera...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `generate_audio`

Occurrences: 3

Context: ...        # 1. Generate from thinker module         generate_audio = return_audio and self.has_talker         if gen...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `generate_ids`

Occurrences: 4

Context: ...nerate(**inputs, max_new_tokens=2048)         >>> generate_ids = generation[:, inputs.input_ids.size(1):]       ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `generated_mel_spectrogram`

Occurrences: 2

Context: ...erated_waveform = solution_trajectory[-1]         generated_mel_spectrogram = generated_waveform.permute(0, 2, 1)         ret...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `generated_waveform`

Occurrences: 2

Context: ...y = ode_solver.integrate(time_embedding)          generated_waveform = solution_trajectory[-1]         generated_mel_s...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `get_audio_features`

Occurrences: 2

Context: ...ge_grid_thw)         return image_embeds      def get_audio_features(         self,         input_features: torch.Floa...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `get_chunked_index`

Occurrences: 3

Context: ..._list, dim=1)         return llm_pos_ids      def get_chunked_index(         self, token_indices: torch.Tensor, token...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...eo_grid_thw)         return video_embeds      def get_image_features(self, pixel_values: torch.FloatTensor, image_grid...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `get_input_embeddings`

Occurrences: 13

Context: ...alse         self._requires_grad = False      def get_input_embeddings(self) -> nn.Module:         return self.conv1    ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `get_llm_pos_ids_for_vision`

Occurrences: 4

Context: ...           )          return causal_mask      def get_llm_pos_ids_for_vision(         self,         start_idx: int,         vi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `get_logger`

Occurrences: 1

Context: .....utils.hub import cached_file   logger = logging.get_logger(__name__)   class Qwen2_5OmniVisionEncoderConfig(...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `get_placeholder_mask`

Occurrences: 4

Context: ...lengths")          return audio_features      def get_placeholder_mask(         self,         input_ids: torch.LongTenso...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `get_rope_index`

Occurrences: 3

Context: ..._indices))          return list(_iter())      def get_rope_index(         self,         input_ids: Optional[torch....

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `get_text_config`

Occurrences: 3

Context: ...tput          super().__init__(**kwargs)      def get_text_config(self, *args, **kwargs):         """         Retur...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `get_video_features`

Occurrences: 2

Context: ...  self.model.set_input_embeddings(value)      def get_video_features(         self, pixel_values_videos: torch.FloatTe...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `get_window_index`

Occurrences: 1

Context: ...)          window_index, cu_window_seqlens = self.get_window_index(grid_thw)         cu_window_seqlens = torch.tenso...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...r(config.d_model, config.output_dim)         self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `grid_hs`

Occurrences: 8

Context: ...ge_size: int,         t_index: list[int],         grid_hs: list[int],         grid_ws: list[int],     ):   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `grid_t`

Occurrences: 6

Context: ..._pos_ids_list) > 0 else 0                         grid_t = image_grid_thw[image_idx][0]                   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `grid_thw`

Occurrences: 12

Context: ...   def forward(self, hidden_states: torch.Tensor, grid_thw: torch.Tensor, **kwargs) -> torch.Tensor:        ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `grid_ws`

Occurrences: 8

Context: ...x: list[int],         grid_hs: list[int],         grid_ws: list[int],     ):         llm_pos_ids_list = [] ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `guidance_scale`

Occurrences: 6

Context: ...    quantized_code,         num_steps=10,         guidance_scale=0.5,         sway_coefficient=-1.0,     ):       ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `guided_prediction`

Occurrences: 3

Context: ...        apply_cfg=True,             )             guided_prediction, null_prediction = torch.chunk(model_output, 2, d...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `h_index`

Occurrences: 2

Context: ...grid_ws[vision_idx] // spatial_merge_size         h_index = torch.arange(llm_grid_h).view(1, -1, 1).expand(...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ...0):         device = hidden_states.device         half_dim = self.dim // 2         emb = math.log(10000) / (...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `half_size`

Occurrences: 5

Context: ...r.     """     is_even = kernel_size % 2 == 0     half_size = kernel_size // 2      # Compute Kaiser window p...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `half_width`

Occurrences: 6

Context: ... hidden_states   def kaiser_sinc_filter1d(cutoff, half_width, kernel_size):     """Generates a 1D Kaiser-windo...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `has_talker`

Occurrences: 6

Context: ...alGeneration(config.thinker_config)          self.has_talker = config.enable_audio_output         self.speaker...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `head_dim`

Occurrences: 29

Context: ...lon used by the rms normalization layers.         head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `hidden_act`

Occurrences: 11

Context: ...           The size of the hidden layers.         hidden_act (`str`, *optional*, defaults to `"quick_gelu"`): ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `hidden_channel`

Occurrences: 2

Context: ...        in_channel = in_channels // scale         hidden_channel = out_channels // scale          self.blocks = nn...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `hidden_part`

Occurrences: 4

Context: ...dden_states):         outputs = []         for i, hidden_part in enumerate(torch.chunk(hidden_states, self.scal...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `hidden_representation`

Occurrences: 8

Context: ....process_mel_spectrogram(mel_spectrogram)         hidden_representation = self.conv_pre(processed_spectrogram)          f...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `hidden_size`

Occurrences: 44

Context: ...   Number of layers (depth) in the model.         hidden_size (`int`, *optional*, defaults to 3584):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `hidden_state`

Occurrences: 11

Context: ...se_channels, out_channels)      def forward(self, hidden_state):         residual = hidden_state          hidden...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `hidden_states`

Occurrences: 217

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `hidden_states_list`

Occurrences: 5

Context: ...        hidden_states = layer_outputs[0]          hidden_states_list = hidden_states.split(aftercnn_lens.tolist(), dim...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `hidden_states_mean`

Occurrences: 6

Context: ...()      def forward(self, hidden_states):         hidden_states_mean = hidden_states.mean(dim=2, keepdim=True)        ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...=rope_theta)         rope_config_validation(self, ignore_keys={"mrope_section"})   class Qwen2_5OmniThinkerConf...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...     config=None,         cache_dir=None,         ignore_mismatched_sizes=False,         force_download=False,         loca...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_embeds`

Occurrences: 7

Context: ...es = pixel_values.type(self.visual.dtype)         image_embeds = self.visual(pixel_values, grid_thw=image_grid_t...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_features`

Occurrences: 5

Context: ...        inputs_embeds: torch.FloatTensor,         image_features: Optional[torch.FloatTensor] = None,         vide...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_grid_thw`

Occurrences: 23

Context: ...t_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         video...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_ids_mask`

Occurrences: 3

Context: ...args.get("pixel_values") is not None:             image_ids_mask = input_ids == self.config.thinker_config.image_t...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_idx`

Occurrences: 5

Context: ...evice=input_ids.device,             )             image_idx, video_idx, audio_idx = 0, 0, 0             for i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_len`

Occurrences: 2

Context: ...                        )                         image_len = image_grid_thw[image_idx].prod() // (spatial_me...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_mask`

Occurrences: 4

Context: ...s_embeds.device, inputs_embeds.dtype)             image_mask, _, _ = self.get_placeholder_mask(               ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_mask_tensor`

Occurrences: 2

Context: ...ueeze(-1).expand_as(embeds_to_talker)             image_mask_tensor = torch.zeros(                 [image_ids_mask.su...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_nums`

Occurrences: 5

Context: ...ds = input_ids[attention_mask[i]]                 image_nums, video_nums, audio_nums = 0, 0, 0                ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The tensors corre...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_token_id`

Occurrences: 9

Context: ...n2_5_omni_thinker"     attribute_map = {         "image_token_id": "image_token_index",         "video_token_id": ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_token_index`

Occurrences: 11

Context: ...o token index to encode the audio prompt.         image_token_index (`int`, *optional*, defaults to 151655):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `image_url`

Occurrences: 1

Context: ...nt": [         >>>             {"type": "image", "image_url": "https://www.ilankelman.org/stopsigns/australia...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `implements`

Occurrences: 1

Context: ...veStatisticsPooling(nn.Module):     """This class implements an attentive statistic pooling layer for each cha...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `in_channel`

Occurrences: 2

Context: ... dilation=1):         super().__init__()          in_channel = in_channels // scale         hidden_channel = o...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `in_channels`

Occurrences: 16

Context: ...attention heads for each attention layer.         in_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `in_features`

Occurrences: 5

Context: ...papers/2006.08195     """      def __init__(self, in_features, alpha=1.0):         super().__init__()         s...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `initial_state`

Occurrences: 2

Context: ... = quantized_code.shape[1] * self.repeats         initial_state = noise_initialization[:, :maximum_duration].to(q...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `initial_time`

Occurrences: 2

Context: ...tion - null_prediction) * guidance_scale          initial_time = 0         time_embedding = torch.linspace(     ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `initial_value`

Occurrences: 9

Context: ...Kutta4ODESolver:     def __init__(self, function, initial_value):         self.function = function         self.i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `initializer_range`

Occurrences: 18

Context: ...   fullatt_block_indexes=[7, 15, 23, 31],         initializer_range=0.02,         **kwargs,     ):         super().__...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `inner_dim`

Occurrences: 10

Context: ... dropout=0.0):         super().__init__()         inner_dim = int(dim * mult)          self.ff = nn.ModuleLis...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `input`

Occurrences: 36

Context: ...*optional*, defaults to 3):             Number of input channels.         patch_size (`int`, *optional*, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `input_audio_features`

Occurrences: 1

Context: ...id_thw=None,         video_grid_thw=None,         input_audio_features=None,         audio_feature_attention_mask=None, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `input_embed`

Occurrences: 2

Context: ...eds, config.emb_dim, config.repeats)         self.input_embed = DiTInputEmbedding(config)          self.rotary_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `input_features`

Occurrences: 17

Context: ...n2_5OmniAudioEncoderConfig     main_input_name = "input_features"     input_modalities = "audio"     _no_split_mod...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `input_ids`

Occurrences: 78

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `input_lengths`

Occurrences: 5

Context: ...py     def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `input_modalities`

Occurrences: 8

Context: ...eTrainedModel):     config: Qwen2_5OmniConfig     input_modalities = ["image", "video", "audio", "text"]     _can_co...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `input_text_ids`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         input_text_ids: Optional[torch.LongTensor] = None,         image...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `input_tokens`

Occurrences: 12

Context: ...token_id).sum()                 )                 input_tokens = input_ids.tolist()                 llm_pos_ids_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `inputs_embeds`

Occurrences: 61

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Qwen2VLModel`]         hid...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `inputs_tensor`

Occurrences: 5

Context: ...v1 = value      def _prepare_attention_mask(self, inputs_tensor: torch.Tensor, cu_seqlens: torch.Tensor) -> torch...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `integrate`

Occurrences: 2

Context: ...art + weight * (value_end - value_start)      def integrate(self, time_points):         solution = torch.empt...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...den_size=3584,         hidden_act="silu",         intermediate_size=3420,         num_heads=16,         in_channels=3...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `inv_timescales`

Occurrences: 2

Context: ....log(max_timescale) / (channels // 2 - 1)         inv_timescales = torch.exp(-log_timescale_increment * torch.aran...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `is_causal`

Occurrences: 8

Context: ... 0.0         self.is_decoder = False         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...all models). Only             relevant if `config.is_decoder=True`.         use_sliding_window (`bool`, *optio...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...ut,         model_kwargs: dict[str, Any],         is_encoder_decoder: bool = False,         num_new_tokens: int = 1,  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `is_even`

Occurrences: 2

Context: ...kernel_size) representing the filter.     """     is_even = kernel_size % 2 == 0     half_size = kernel_siz...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...           **{k: (v.to(input_ids.device) if torch.is_tensor(v) else v) for k, v in talker_kwargs.items()},   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...ce,             dtype=grid_thw.dtype if torch.jit.is_tracing() else torch.int32,         )         cu_window_s...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ...ed = (q * cos) + (rotate_half_codec(q) * sin)     k_embed = (k * cos) + (rotate_half_codec(k) * sin)     re...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `kaiser_sinc_filter1d`

Occurrences: 3

Context: ..., 2         )          return hidden_states   def kaiser_sinc_filter1d(cutoff, half_width, kernel_size):     """Generate...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `kaiser_window`

Occurrences: 3

Context: ...nuation - 21.0)     else:         beta = 0.0      kaiser_window = torch.kaiser_window(kernel_size, beta=beta, per...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `kernel_size`

Occurrences: 60

Context: ...f.conv1 = nn.Conv1d(self.num_mel_bins, embed_dim, kernel_size=3, padding=1)         self.conv2 = nn.Conv1d(embe...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...).reshape(seq_length, self.num_heads, -1)         key_states = self.k_proj(hidden_states).reshape(seq_length, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `key_value`

Occurrences: 2

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ... ```"""      model_type = "qwen2_5_omni_text"     keys_to_ignore_at_inference = ["past_key_values"]      # Default tensor paral...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...audio_list, dim=0)         return BaseModelOutput(last_hidden_state=token_audio)      def padded_and_mask_function(se...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `layer_idx`

Occurrences: 12

Context: ...    def __init__(self, config: Qwen2_5OmniConfig, layer_idx: Optional[int] = None):         nn.Module.__init_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `layer_index`

Occurrences: 3

Context: ...self.conv_pre(processed_spectrogram)          for layer_index in range(self.num_upsample_layers):             h...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `layer_num`

Occurrences: 2

Context: ...value=0)          # Modification here         for layer_num, blk in enumerate(self.blocks):             if la...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...    for encoder_layer in self.layers:             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...d_dim, self.hidden_size, bias=False)         self.layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `layer_type_validation`

Occurrences: 3

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...generation import GenerationMixin from .....

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `layer_types`

Occurrences: 16

Context: ... will use SWA (Sliding Window Attention).         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `librosa`

Occurrences: 4

Context: ... urllib.request import urlopen         >>> import librosa         >>> from qwen_vl_utils import process_vis...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `llm_grid_h`

Occurrences: 4

Context: ...nt],     ):         llm_pos_ids_list = []         llm_grid_h = grid_hs[vision_idx] // spatial_merge_size      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `llm_grid_w`

Occurrences: 4

Context: ...grid_hs[vision_idx] // spatial_merge_size         llm_grid_w = grid_ws[vision_idx] // spatial_merge_size      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `llm_pos_ids`

Occurrences: 8

Context: ...+ start_idx)  # + 1 ) # 12.09 by malinhan         llm_pos_ids = torch.cat(llm_pos_ids_list, dim=1)         retu...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `llm_pos_ids_list`

Occurrences: 61

Context: ...[int],         grid_ws: list[int],     ):         llm_pos_ids_list = []         llm_grid_h = grid_hs[vision_idx] // ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `llm_positions`

Occurrences: 4

Context: ...w(1, -1).expand(3, -1) + st_idx)                  llm_positions = torch.cat(llm_pos_ids_list, dim=1).reshape(3, -...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del_prefix = "thinker"     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _no_spl...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ln_post`

Occurrences: 2

Context: ... _ in range(config.encoder_layers)])         self.ln_post = nn.LayerNorm(config.d_model)         self.avg_p...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `load_speakers`

Occurrences: 2

Context: ...v.float()         self.has_talker = True      def load_speakers(self, path):         check_torch_load_is_safe()  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `local_files_only`

Occurrences: 5

Context: ...izes=False,         force_download=False,         local_files_only=False,         token=None,         revision="main...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `log_timescale_increment`

Occurrences: 2

Context: ...tionEmbedding needs even channels input")         log_timescale_increment = np.log(max_timescale) / (channels // 2 - 1)    ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `look_ahead_block`

Occurrences: 5

Context: ... def __init__(self, config: Qwen2_5OmniDiTConfig, look_ahead_block=0, look_backward_block=0):         super().__init...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `look_ahead_layers`

Occurrences: 4

Context: ..._embeddings=32768,         block_size=24,         look_ahead_layers=[10],         look_backward_layers=[0, 20],      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `look_backward_block`

Occurrences: 5

Context: ...config: Qwen2_5OmniDiTConfig, look_ahead_block=0, look_backward_block=0):         super().__init__()         self.attn_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `look_backward_layers`

Occurrences: 4

Context: ..._size=24,         look_ahead_layers=[10],         look_backward_layers=[0, 20],         repeats=2,         num_embeds=81...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...l):     config: Qwen2_5OmniAudioEncoderConfig     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...sk.long().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             position_ids ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `masked_scatter`

Occurrences: 3

Context: ...embeds)             inputs_embeds = inputs_embeds.masked_scatter(audio_mask, audio_features)          if pixel_val...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `masked_scatter_`

Occurrences: 3

Context: ...evice,             )             embeds_to_talker.masked_scatter_(audio_mask, audio_mask_tensor)         if thinker...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `math`

Occurrences: 4

Context: ...en2.5Omni model (Audio, Image, Video)."""  import math from collections.abc import Callable from datacla...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_len`

Occurrences: 10

Context: ...d tokens are not attended to.         """         max_len = tensor_len.max()         dim = tensor_list[0].s...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_len_after_cnn`

Occurrences: 2

Context: ...ens_after_cnn = (tensor_len - 1) // 2 + 1         max_len_after_cnn = feature_lens_after_cnn.max()         batch_mask...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_length=30)         >>> processor.batch_decode(generate_i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_length_k`

Occurrences: 2

Context: ...             max_length_q=max_seqlen,             max_length_k=max_seqlen,             is_causal=False,         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_length_q`

Occurrences: 2

Context: ...            cu_seq_lens_k=cu_seqlens,             max_length_q=max_seqlen,             max_length_k=max_seqlen, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...      >>> generation = thinker.generate(**inputs, max_new_tokens=2048)         >>> generate_ids = generation[:, in...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_position_embeddings`

Occurrences: 13

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_position_ids`

Occurrences: 2

Context: ...(3, -1, -1).to(attention_mask.device)             max_position_ids = position_ids.max(0, keepdim=False)[0].max(-1, k...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_seqlen`

Occurrences: 7

Context: ...value_states.transpose(0, 1).unsqueeze(0)         max_seqlen = (cu_seqlens[1:] - cu_seqlens[:-1]).max()       ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_source_positions`

Occurrences: 6

Context: ...zer for initializing all weight matrices.         max_source_positions (`int`, *optional*, defaults to 1500):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_timescale`

Occurrences: 2

Context: ...Module):     def __init__(self, length, channels, max_timescale=10000):         super().__init__()         if cha...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_value`

Occurrences: 5

Context: ...     def normalize_spectrogram(self, spectrogram, max_value, min_db):         return torch.clamp((2 * max_val...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `max_window_layers`

Occurrences: 12

Context: ...If not specified, will default to `4096`.         max_window_layers (`int`, *optional*, defaults to 28):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `maximum_duration`

Occurrences: 3

Context: ...], dtype=reference_mel_spectrogram.dtype)         maximum_duration = quantized_code.shape[1] * self.repeats         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `mel_dim`

Occurrences: 16

Context: ...number of unique embeddings in the codec.         mel_dim (`int`, *optional*, defaults to 80):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `mel_spectrogram`

Occurrences: 6

Context: ...in_level))      def process_mel_spectrogram(self, mel_spectrogram):         amplitude_spectrum = torch.exp(mel_spec...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `min_db`

Occurrences: 3

Context: ...rmalize_spectrogram(self, spectrogram, max_value, min_db):         return torch.clamp((2 * max_value) * ((...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `min_db_level`

Occurrences: 2

Context: ..._value)      def amplitude_to_db(self, amplitude, min_db_level):         min_level = torch.exp(             torc...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `min_dtype`

Occurrences: 4

Context: ...orch.dtype,         device: torch.device,         min_dtype: float,         cache_position: torch.Tensor,    ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `min_ed`

Occurrences: 9

Context: ...audio = len(input_tokens) + 1                     min_ed = min(ed_image, ed_video, ed_audio)              ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `min_level`

Occurrences: 2

Context: ...ude_to_db(self, amplitude, min_db_level):         min_level = torch.exp(             torch.tensor(min_db_leve...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ... `"quick_gelu"` and others as applicable.         mlp_ratio (`float`, *optional*, defaults to 4):            ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `model_args`

Occurrences: 2

Context: ...,         pretrained_model_name_or_path,         *model_args,         config=None,         cache_dir=None,    ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `model_inputs`

Occurrences: 9

Context: ...d_per_grid=None,         **kwargs,     ):         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `model_kwargs`

Occurrences: 11

Context: ..._initial_cache_position(self, seq_length, device, model_kwargs):         # Talker needs to calculate cache_posit...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `model_output`

Occurrences: 2

Context: ... )                 return prediction              model_output = self(                 hidden_states=hidden_stat...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `model_type`

Occurrences: 9

Context: ... >>> configuration = model.config     ```"""      model_type = "qwen2_5_omni_vision_encoder"      def __init__...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ... import Parameter  from transformers.models.llama.modeling_llama import LlamaRotaryEmbedding, rotate_half from tra...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput, ModelOutput from ...model...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...tputs import BaseModelOutput, ModelOutput from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `mrope_position_deltas`

Occurrences: 8

Context: ...e `(3, batch_size, sequence_length)`)             mrope_position_deltas (`torch.Tensor` of shape `(batch_size)`)         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section"})   class Qwen2_5OmniThinkerConfig(PreTrainedCon...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `multimodal_nums`

Occurrences: 2

Context: ...mage_nums, video_nums, audio_nums                 multimodal_nums = (                     image_nums + audio_nums i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.audio_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `n_video_tokens`

Occurrences: 2

Context: ...{image_features.shape[0]}"             )          n_video_tokens = special_video_mask.sum()         special_video_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `n_window`

Occurrences: 10

Context: ... that this model might ever be used with.         n_window (`int`, *optional*, defaults to 100):            ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...wargs["attention_mask"], kwargs["attention_mask"].new_ones((1, 2))], dim=1             ).to(input_ids.device...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `next_value`

Occurrences: 3

Context: ..., time_step, time_end, current_value)             next_value = current_value + delta_value              while ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `no_div_by_zero`

Occurrences: 2

Context: ...r(torch.zeros(in_features) * alpha)          self.no_div_by_zero = 0.000000001      def forward(self, hidden_state...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...hidden_states)          return output      @torch.no_grad()     def sample(         self,         condition...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `noise_initialization`

Occurrences: 2

Context: ....5,         sway_coefficient=-1.0,     ):         noise_initialization = torch.randn([1, 30000, self.mel_dim], dtype=ref...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `norm_out`

Occurrences: 2

Context: ... 0,                 )             )          self.norm_out = Qwen2_5_OmniAdaLayerNormZero_Final(config.hidde...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `normalize_spectrogram`

Occurrences: 2

Context: ...1, 7, 1, padding=3, bias=False         )      def normalize_spectrogram(self, spectrogram, max_value, min_db):         re...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `normalized_filter`

Occurrences: 4

Context: ...ilter = torch.sinc(2 * cutoff * time_indices)     normalized_filter = 2 * cutoff * kaiser_window * sinc_filter      #...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `null_prediction`

Occurrences: 2

Context: ...rue,             )             guided_prediction, null_prediction = torch.chunk(model_output, 2, dim=0)            ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_attention_heads`

Occurrences: 22

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 28):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_audios`

Occurrences: 4

Context: ...     audio_seqlens (`torch.LongTensor` of shape `(num_audios)`, *optional*):                 The length of fea...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...ideos (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The t...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_embeds`

Occurrences: 5

Context: ... times the codec embeddings are repeated.         num_embeds (`int`, *optional*, defaults to 8193):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_heads`

Occurrences: 24

Context: ...LP (Multi-Layer Perceptron) hidden layer.         num_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_hidden_layers`

Occurrences: 18

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 28):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_images`

Occurrences: 4

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_images_or_videos`

Occurrences: 1

Context: ....             grid_thw (`torch.Tensor` of shape `(num_images_or_videos, 3)`):                 The temporal, height and w...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...m = self.embed_dim // self.num_heads         self.num_key_value_groups = 1  # needed for eager attention         self.co...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_key_value_heads`

Occurrences: 21

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...         ),             ]         )          self.num_layers = len(self.convs1) + len(self.convs2)  # total nu...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_mel_bins`

Occurrences: 6

Context: ...Config`] for more information.      Args:         num_mel_bins (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_new_tokens`

Occurrences: 2

Context: ...        is_encoder_decoder: bool = False,         num_new_tokens: int = 1,     ) -> dict[str, Any]:         model_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_residual_blocks`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.num_residual_blocks = len(config.resblock_kernel_sizes)         self....

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_steps`

Occurrences: 5

Context: ..._mel_spectrogram,         quantized_code,         num_steps=10,         guidance_scale=0.5,         sway_coef...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_upsample_layers`

Occurrences: 5

Context: ... = len(config.resblock_kernel_sizes)         self.num_upsample_layers = len(config.upsample_rates)          self.conv_p...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `num_videos`

Occurrences: 7

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...s from typing import Any, Optional, Union  import numpy as np import torch import torch.nn.functional as ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ode_function`

Occurrences: 2

Context: ...ch size = 1 is currently supported")          def ode_function(time_step, hidden_states):             if guidanc...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ode_solver`

Occurrences: 2

Context: ... * time_embedding) - 1 + time_embedding)          ode_solver = RungeKutta4ODESolver(function=ode_function, ini...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `orig_dtype`

Occurrences: 2

Context: ...Tensor, freqs: torch.Tensor) -> torch.Tensor:     orig_dtype = tensor.dtype     tensor = tensor.float()     co...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `out_channels`

Occurrences: 21

Context: ...nit__(         self,         in_channels,         out_channels,         kernel_size,         dilation,     ):   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `out_hidden_size`

Occurrences: 2

Context: ...al_patch_size=2,         window_size=112,         out_hidden_size=3584,         fullatt_block_indexes=[7, 15, 23, 3...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...mbed_dim, self.embed_dim, bias=True)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `output_dim`

Occurrences: 6

Context: ... for conv and flash attn in AudioEncoder.         output_dim (`int`, *optional*, defaults to 3584):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...ut_lengths = (input_lengths - 1) // 2 + 1         output_lengths = (input_lengths - 2) // 2 + 1         return inp...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `output_modalities`

Occurrences: 2

Context: ...TalkerConfig     base_model_prefix = "talker"     output_modalities = "audio"      def __init__(self, config: Qwen2_5...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `output_part`

Occurrences: 5

Context: ..., dim=1)):             if i == 0:                 output_part = hidden_part             elif i == 1:           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `output_waveform`

Occurrences: 2

Context: ...lf.activation_post(hidden_representation)         output_waveform = self.conv_post(hidden_representation)         r...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `pad_embedding`

Occurrences: 2

Context: ...type=torch.long, device=input_ids.device)         pad_embedding = thinker_embed_tokens(pad_token).to(input_ids.de...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `pad_left`

Occurrences: 4

Context: ....pad = self.kernel_size // ratio - 1         self.pad_left = self.pad * self.stride + (self.kernel_size - se...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `pad_right`

Occurrences: 4

Context: ...self.kernel_size - self.stride) // 2         self.pad_right = self.pad * self.stride + (self.kernel_size - se...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...d_tokens(eos_token).to(input_ids.device)          pad_token = torch.tensor([[self.talker.text_pad_token]], dt...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ....text_config.vocab_size, bias=False)         self.pad_token_id = self.config.pad_token_id if self.config.pad_tok...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `padded_and_mask_function`

Occurrences: 2

Context: ...eature, padded_mask, padded_mask_after_cnn = self.padded_and_mask_function(             chunk_list, chunk_lengths, padding_v...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `padded_embed`

Occurrences: 8

Context: ...g_value=0, padding_side="right"         )         padded_embed = nn.functional.gelu(self.conv1(padded_feature)) ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `padded_feature`

Occurrences: 2

Context: ...ures.split(chunk_lengths.tolist(), dim=1)         padded_feature, padded_mask, padded_mask_after_cnn = self.padded...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `padded_mask`

Occurrences: 2

Context: ..._lengths.tolist(), dim=1)         padded_feature, padded_mask, padded_mask_after_cnn = self.padded_and_mask_fun...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `padded_mask_after_cnn`

Occurrences: 4

Context: ...st(), dim=1)         padded_feature, padded_mask, padded_mask_after_cnn = self.padded_and_mask_function(             chun...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `padded_tensor`

Occurrences: 5

Context: ...x()         dim = tensor_list[0].shape[0]         padded_tensor = torch.full(             size=(len(tensor_list),...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...ng(config.vocab_size, config.embedding_size, self.padding_idx)   class Qwen2_5OmniTalkerForConditionalGeneratio...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `padding_mode`

Occurrences: 5

Context: ...dilation,             padding="same",             padding_mode="reflect",         )         self.activation = nn...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...      chunk_list, chunk_lengths, padding_value=0, padding_side="right"         )         padded_embed = nn.funct...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `padding_value`

Occurrences: 3

Context: ..._function(             chunk_list, chunk_lengths, padding_value=0, padding_side="right"         )         padded_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `past_key_values`

Occurrences: 22

Context: ..._5_omni_text"     keys_to_ignore_at_inference = ["past_key_values"]      # Default tensor parallel plan for base mo...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `patch_embed`

Occurrences: 1

Context: ..._states.         """         hidden_states = self.patch_embed(hidden_states)         rotary_pos_emb = self.rot_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...3):             Number of input channels.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...rn video_embeds      def get_image_features(self, pixel_values: torch.FloatTensor, image_grid_thw: Optional[torc...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `pixel_values_videos`

Occurrences: 14

Context: ...value)      def get_video_features(         self, pixel_values_videos: torch.FloatTensor, video_grid_thw: Optional[torc...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `pooled_stats`

Occurrences: 4

Context: ...       # Append mean and std of the batch         pooled_stats = torch.cat((mean, std), dim=1)         pooled_st...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...         hidden_states,  # noised input x         position_embeddings=None,  # rotary position embedding for x         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `position_id_per_seconds`

Occurrences: 14

Context: ...o token index to encode the video prompt.         position_id_per_seconds (`int`, *optional*, defaults to 25):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `position_ids`

Occurrences: 66

Context: ... T], here T is for text.                 temporal position_ids: [0, 1, 2, 3, 4]                 height position_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `positional_embedding`

Occurrences: 5

Context: ...is, :]         self.register_buffer(             "positional_embedding",             torch.cat([torch.sin(scaled_time), ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def _freeze_parameters(self):         for ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 4

Context: ... rope_deltas=self.rope_deltas,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 4

Context: ...hod     def from_pretrained(         cls,         pretrained_model_name_or_path,         *model_args,         config=None,       ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `process_audio_info`

Occurrences: 3

Context: ... track in video, should same as the parameter in `process_audio_info`.         video_second_per_grid (`torch.LongTenso...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `process_mel_spectrogram`

Occurrences: 2

Context: ...0(torch.clamp(amplitude, min=min_level))      def process_mel_spectrogram(self, mel_spectrogram):         amplitude_spectru...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `process_vision_info`

Occurrences: 2

Context: ...ort librosa         >>> from qwen_vl_utils import process_vision_info         >>> from transformers import Qwen2_5OmniP...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `processed_spectrogram`

Occurrences: 2

Context: ...      def forward(self, mel_spectrogram):         processed_spectrogram = self.process_mel_spectrogram(mel_spectrogram)  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `processed_thinker_hidden`

Occurrences: 3

Context: ..._scatter_(video_mask, video_mask_tensor)          processed_thinker_hidden = (             (embeds_to_talker,) + thinker_res...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `processor.`

Occurrences: 5

Context: ...>>>         ]},         >>> ]          >>> text = processor.apply_chat_template(conversation, add_generation_p...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `proj_out`

Occurrences: 2

Context: ...fig.hidden_size)  # final modulation         self.proj_out = nn.Linear(config.hidden_size, config.mel_dim)  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half_codec(q) * sin)     k_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `quantized_code`

Occurrences: 11

Context: ...dition_vector,         speaker_embedding,         quantized_code,         time_step,         drop_audio_conditioni...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `query_states`

Occurrences: 11

Context: ...    seq_length, _ = hidden_states.size()          query_states = self.q_proj(hidden_states).reshape(seq_length, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `quick_gelu`

Occurrences: 2

Context: ...     hidden_act (`str`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `qwen_vl_utils`

Occurrences: 1

Context: ...lopen         >>> import librosa         >>> from qwen_vl_utils import process_vision_info         >>> from trans...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `ref_mel`

Occurrences: 1

Context: ...loat(),             reference_mel=speaker_params["ref_mel"].to(input_ids.device).float(),             **tok...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `reference_mel`

Occurrences: 3

Context: ...self,         code,         conditioning,         reference_mel,         num_steps=10,         guidance_scale=0.5...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `reference_mel_spectrogram`

Occurrences: 5

Context: ...       self,         conditioning_vector,         reference_mel_spectrogram,         quantized_code,         num_steps=10,   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...xis] * inv_timescales[np.newaxis, :]         self.register_buffer(             "positional_embedding",             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `remain_audios`

Occurrences: 4

Context: ...= 0                 remain_images, remain_videos, remain_audios = image_nums, video_nums, audio_nums             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `remain_images`

Occurrences: 3

Context: ... list = []                 st = 0                 remain_images, remain_videos, remain_audios = image_nums, video...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `remain_videos`

Occurrences: 4

Context: ...            st = 0                 remain_images, remain_videos, remain_audios = image_nums, video_nums, audio_nu...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `remove_index`

Occurrences: 3

Context: ...ken_indices: torch.Tensor, tokens_per_chunk: int, remove_index: int     ) -> list[tuple[int, int]]:         """ ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ....reshape(seq_len, -1)          cu_seqlens = torch.repeat_interleave(grid_thw[:, 1] * grid_thw[:, 2], grid_thw[:, 0])....

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ..."eos_token_id": talker_eos_token_id,             "repetition_penalty": talker_repetition_penalty,         }         to...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 5

Context: ... of kernel sizes for each residual block.         resblock_dilation_sizes (`list[list[int]]`, *optional*, defaults to `[[1,...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 6

Context: ...channels in the initial upsampling layer.         resblock_kernel_sizes (`list[int]`, *optional*, defaults to `[3, 7, 11]...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `residual_output`

Occurrences: 4

Context: ...ayer_index][0](hidden_representation)             residual_output = sum(                 self.resblocks[layer_index...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `return_audio`

Occurrences: 10

Context: ...        use_audio_in_video: bool = False,         return_audio: Optional[bool] = None,         thinker_max_new_t...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `return_dict`

Occurrences: 14

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         use_audio_in_vide...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...idden_states"] = True             thinker_kwargs["return_dict_in_generate"] = True          thinker_result = self.thinker.g...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...text, audio=audios, images=images, videos=videos, return_tensors="pt", padding=True)          >>> # Generate      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `reverse_indices`

Occurrences: 2

Context: ...idden_states = self.merger(hidden_states)         reverse_indices = torch.argsort(window_index)         hidden_stat...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ... that this model might ever be used with.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `rope_config_validation`

Occurrences: 4

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `rope_deltas`

Occurrences: 26

Context: ...lues` input) to speed up sequential decoding.     rope_deltas (`torch.LongTensor` of shape `(batch_size, )`, *o...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `rope_parameters`

Occurrences: 16

Context: ...ut ratio for the attention probabilities.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `rope_scaling`

Occurrences: 12

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `rope_theta`

Occurrences: 14

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `rot_pos_emb`

Occurrences: 1

Context: ...mbed(hidden_states)         rotary_pos_emb = self.rot_pos_emb(grid_thw)          window_index, cu_window_seqlen...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `rotary_embed`

Occurrences: 2

Context: ...t_embed = DiTInputEmbedding(config)          self.rotary_embed = Qwen2_5OmniDiTRotaryEmbedding(config=config)   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `rotary_pos_emb`

Occurrences: 15

Context: ...Tensor,         cu_seqlens: torch.Tensor,         rotary_pos_emb: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `rotate_half`

Occurrences: 2

Context: ...llama.modeling_llama import LlamaRotaryEmbedding, rotate_half from transformers.models.qwen2_5_vl.configuration...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `rotate_half_codec`

Occurrences: 3

Context: ...g the Rotary Position Embedding.     """      def rotate_half_codec(x):         # x = rearrange(x, "... (d r) -> ... ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `sample`

Occurrences: 3

Context: ...  batch_size = hidden_states.shape[0]          # `sample` projections.         query = self.to_q(hidden_st...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...'] ).read()), sr=self.processor.feature_extractor.sampling_rate) ]         >>> images, videos = process_vision_in...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...vations inside the fully connected layer.         scale_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `scale_mlp`

Occurrences: 4

Context: ...       shift_msa, scale_msa, gate_msa, shift_mlp, scale_mlp, gate_mlp = torch.chunk(emb, 6, dim=1)          h...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `scale_msa`

Occurrences: 2

Context: ... = self.linear(self.silu(emb))         shift_msa, scale_msa, gate_msa, shift_mlp, scale_mlp, gate_mlp = torch...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `scaled_time`

Occurrences: 3

Context: ...nt * torch.arange(channels // 2).float())         scaled_time = torch.arange(length)[:, np.newaxis] * inv_times...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `se_block`

Occurrences: 2

Context: ...1,             dilation=1,         )         self.se_block = SqueezeExcitationBlock(out_channels, se_channel...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `se_channels`

Occurrences: 6

Context: ...k(nn.Module):     def __init__(self, in_channels, se_channels, out_channels):         super().__init__()       ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `second_per_grids`

Occurrences: 4

Context: ...qlens: Optional[torch.LongTensor] = None,         second_per_grids: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `seconds_per_chunk`

Occurrences: 11

Context: ... The increment of position id per second.         seconds_per_chunk (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...ext`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.self_attn_layer_norm(hidden_states)         hidden_states = self.self_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `seq_len`

Occurrences: 17

Context: ...         token_indices (`torch.Tensor` of shape `(seq_len, )`): A monotonically increasing list of         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `seq_length`

Occurrences: 27

Context: ...""Input shape: Batch x Time x Channel"""          seq_length, _ = hidden_states.size()          query_states =...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `sequence_length`

Occurrences: 13

Context: ...lf,         attention_mask: torch.Tensor,         sequence_length: int,         target_length: int,         dtype: ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `set_input_embeddings`

Occurrences: 5

Context: ... -> nn.Module:         return self.conv1      def set_input_embeddings(self, value: nn.Module):         self.conv1 = val...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `shared_kwargs`

Occurrences: 3

Context: ...rt batched inference with audio output")          shared_kwargs = {"use_audio_in_video": use_audio_in_video}     ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `shift_mlp`

Occurrences: 4

Context: ...ilu(emb))         shift_msa, scale_msa, gate_msa, shift_mlp, scale_mlp, gate_mlp = torch.chunk(emb, 6, dim=1)...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `shift_msa`

Occurrences: 2

Context: ...        emb = self.linear(self.silu(emb))         shift_msa, scale_msa, gate_msa, shift_mlp, scale_mlp, gate_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `sinc_filter`

Occurrences: 2

Context: ...type=torch.float32)  # Ensures correct shape      sinc_filter = torch.sinc(2 * cutoff * time_indices)     norma...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...> response = processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...            self.layer_types = [                 "sliding_attention"                 if self.sliding_window is not No...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `sliding_window`

Occurrences: 12

Context: ... Whether to use sliding window attention.         sliding_window (`int`, *optional*, defaults to 32768):          ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `solution_trajectory`

Occurrences: 2

Context: ...de_function, initial_value=initial_state)         solution_trajectory = ode_solver.integrate(time_embedding)          g...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `spatial_merge_size`

Occurrences: 22

Context: ... of the patches extracted from the input.         spatial_merge_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `spatial_merge_unit`

Occurrences: 4

Context: ...en_states = hidden_states.reshape(seq_len // self.spatial_merge_unit, self.spatial_merge_unit, -1)         hidden_stat...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `speaker_embedding`

Occurrences: 11

Context: ...elf,         hidden_states: torch.Tensor,         speaker_embedding: torch.Tensor,         condition_vector: torch.Te...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `speaker_map`

Occurrences: 6

Context: ..._talker = config.enable_audio_output         self.speaker_map = {}         if config.enable_audio_output:      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `speaker_params`

Occurrences: 4

Context: ...            token2wav_kwargs[key] = value         speaker_params = self.speaker_map[speaker]          # 1. Generat...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `special_audio_mask`

Occurrences: 5

Context: ...deo_mask = special_video_mask.all(-1)             special_audio_mask = (                 inputs_embeds                ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `special_image_mask`

Occurrences: 9

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `special_video_mask`

Occurrences: 9

Context: ...age_mask = special_image_mask.all(-1)             special_video_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `spk_dict`

Occurrences: 1

Context: ...      pretrained_model_name_or_path,             "spk_dict.pt",             subfolder=kwargs.pop("subfolder"...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `spk_encoder`

Occurrences: 2

Context: ...       config.hidden_size,         )         self.spk_encoder = ECAPA_TimeDelayNet(config)      def forward(   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `spk_path`

Occurrences: 4

Context: ...hts_only,             **kwargs,         )         spk_path = cached_file(             pretrained_model_name_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `st_idx`

Occurrences: 40

Context: ... _ in range(multimodal_nums):                     st_idx = llm_pos_ids_list[-1].max() + 1 if len(llm_pos_i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `standardize_rope_params`

Occurrences: 4

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `start_idx`

Occurrences: 6

Context: ...get_llm_pos_ids_for_vision(         self,         start_idx: int,         vision_idx: int,         spatial_me...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `sub_configs`

Occurrences: 3

Context: ... "audio_token_id": "audio_token_index",     }     sub_configs = {         "audio_config": Qwen2_5OmniAudioEncod...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `sub_len`

Occurrences: 3

Context: ...ntoken_per_chunk, st_idx)                         sub_len = 0                         for j in range(max(le...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `suppress_tokens`

Occurrences: 1

Context: ...attention_mask=talker_attention_mask,             suppress_tokens=[self.talker.codec_bos_token],             **{k: ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `sway_coefficient`

Occurrences: 6

Context: ...num_steps=10,         guidance_scale=0.5,         sway_coefficient=-1.0,     ):         noise_initialization = torch...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `t_index`

Occurrences: 12

Context: ...dx: int,         spatial_merge_size: int,         t_index: list[int],         grid_hs: list[int],         g...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `t_ntoken_per_chunk`

Occurrences: 6

Context: ...he token values fall within successive ranges of `t_ntoken_per_chunk`.          For example, if `t_ntoken_per_chunk` i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tail_chunk_index`

Occurrences: 2

Context: ...    device=feature_lens.device,         )         tail_chunk_index = F.pad(chunk_num, (1, 0), value=-1).cumsum(0)[1:...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker`

Occurrences: 23

Context: ...ct`, *optional*): Configuration of the underlying talker sub-model.         token2wav_config (`dict`, *opt...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_attention_mask`

Occurrences: 3

Context: ...         ],             dim=1,         )          talker_attention_mask = None         if "attention_mask" in kwargs:    ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_config`

Occurrences: 11

Context: ...tion of the underlying thinker sub-model.         talker_config (`dict`, *optional*): Configuration of the underl...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_do_sample`

Occurrences: 2

Context: ...       talker_max_new_tokens: int = 4096,         talker_do_sample: bool = True,         talker_top_k: int = 40,    ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_eos_token_id`

Occurrences: 2

Context: ...         talker_temperature: float = 0.9,         talker_eos_token_id: list[int] = [8292, 8294],         talker_repetit...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_generate_codes`

Occurrences: 2

Context: ...k, v in talker_kwargs.items()},         )         talker_generate_codes = talker_result[:, talker_input_ids.shape[1] : -1...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_input_ids`

Occurrences: 3

Context: ...        ],             dim=-1,         )          talker_input_ids = torch.cat(             [                 torch....

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_input_text_ids`

Occurrences: 2

Context: ...t_bos_token = speaker_params["bos_token"]         talker_input_text_ids = torch.cat(             [                 input_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_inputs_embeds`

Occurrences: 4

Context: ...orch.cat(thinker_token_embeds[1:], dim=1)         talker_inputs_embeds = thinker_hidden_states[0] + thinker_token_embeds...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_kwargs`

Occurrences: 6

Context: ...okens": thinker_max_new_tokens,         }         talker_kwargs = {             "max_new_tokens": talker_max_new_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_lm_input`

Occurrences: 2

Context: ...eply_part = thinker_reply_part[:, 1:, :]          talker_lm_input = self.thinker_to_talker_proj(inputs_embeds)     ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_max_new_tokens`

Occurrences: 2

Context: ...      thinker_max_new_tokens: int = 1024,         talker_max_new_tokens: int = 4096,         talker_do_sample: bool = Tru...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_repetition_penalty`

Occurrences: 2

Context: ...r_eos_token_id: list[int] = [8292, 8294],         talker_repetition_penalty: float = 1.05,         **kwargs,     ):         r...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_result`

Occurrences: 2

Context: ...dim=1             ).to(input_ids.device)          talker_result = self.talker.generate(             input_ids=tal...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_temperature`

Occurrences: 2

Context: ... = 40,         talker_top_p: float = 0.8,         talker_temperature: float = 0.9,         talker_eos_token_id: list[i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_text_bos_embed`

Occurrences: 2

Context: ...type=torch.long, device=input_ids.device)         talker_text_bos_embed = thinker_embed_tokens(talker_text_bos_token).to(...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_text_bos_token`

Occurrences: 5

Context: ...es in processed_thinker_hidden         ]          talker_text_bos_token = speaker_params["bos_token"]         talker_inpu...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_top_k`

Occurrences: 2

Context: ...6,         talker_do_sample: bool = True,         talker_top_k: int = 40,         talker_top_p: float = 0.8,    ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `talker_top_p`

Occurrences: 2

Context: ...l = True,         talker_top_k: int = 40,         talker_top_p: float = 0.8,         talker_temperature: float =...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `target_length`

Occurrences: 4

Context: ...rch.Tensor,         sequence_length: int,         target_length: int,         dtype: torch.dtype,         device:...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `temporal_patch_size`

Occurrences: 5

Context: ...size used for merging spatial dimensions.         temporal_patch_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tensor_len`

Occurrences: 6

Context: ...  def padded_and_mask_function(self, tensor_list, tensor_len, padding_value=0, padding_side="right"):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tensor_list`

Occurrences: 5

Context: ...en_audio)      def padded_and_mask_function(self, tensor_list, tensor_len, padding_value=0, padding_side="right...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `text_bos_token`

Occurrences: 1

Context: ...en = config.tts_codec_mask_token_id          self.text_bos_token = config.tts_text_start_token_id         self.tex...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `text_config`

Occurrences: 18

Context: ...config dictionary of the vision backbone.         text_config (`dict`, *optional*):             The config dict...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `text_embed`

Occurrences: 3

Context: ...mestepEmbedding(config.hidden_size)          self.text_embed = DiTCodecEmbedding(config.num_embeds, config.emb...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `text_embedding`

Occurrences: 2

Context: ...me_embedding = self.time_embed(time_step)         text_embedding = self.text_embed(quantized_code, drop_code=False...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `text_embedding_unconditioned`

Occurrences: 2

Context: ...p_code=False if apply_cfg else drop_code)         text_embedding_unconditioned = self.text_embed(quantized_code, drop_code=True)...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `text_eos_token`

Occurrences: 2

Context: ...ken = config.tts_text_start_token_id         self.text_eos_token = config.tts_text_end_token_id         self.text_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `text_len`

Occurrences: 18

Context: ...   if min_ed == ed_audio:                         text_len = min_ed - st - 1                         if text...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `text_pad_token`

Occurrences: 2

Context: ...token = config.tts_text_end_token_id         self.text_pad_token = config.tts_text_pad_token_id          self.spat...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `thinker`

Occurrences: 13

Context: ...ct`, *optional*): Configuration of the underlying thinker sub-model.         talker_config (`dict`, *option...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `thinker_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         thinker_config (`dict`, *optional*): Configuration of the underl...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `thinker_embed_tokens`

Occurrences: 4

Context: ...         ],             dim=1,         )          thinker_embed_tokens = self.thinker.get_input_embeddings()         thi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `thinker_generate_ids`

Occurrences: 2

Context: ...     ) + thinker_result.hidden_states[1:]         thinker_generate_ids = thinker_result.sequences[:, input_ids.size(1) :...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `thinker_hidden_states`

Occurrences: 3

Context: ...tes in processed_thinker_hidden         ]         thinker_hidden_states = [             token_hidden_states[-1].to(input_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `thinker_kwargs`

Occurrences: 12

Context: ..."use_audio_in_video": use_audio_in_video}         thinker_kwargs = {             "max_new_tokens": thinker_max_new...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `thinker_max_new_tokens`

Occurrences: 2

Context: ...     return_audio: Optional[bool] = None,         thinker_max_new_tokens: int = 1024,         talker_max_new_tokens: int =...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `thinker_reply_part`

Occurrences: 22

Context: ... between sequence length and multimodal rope.     thinker_reply_part (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `thinker_result`

Occurrences: 7

Context: ...kwargs["return_dict_in_generate"] = True          thinker_result = self.thinker.generate(input_ids=input_ids, **th...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `thinker_to_talker_proj`

Occurrences: 2

Context: ...):         super().__init__(config)          self.thinker_to_talker_proj = nn.Linear(config.embedding_size, config.hidden_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `thinker_token_embeds`

Occurrences: 3

Context: ...input_ids.size(1) :].to(input_ids.device)         thinker_token_embeds = [             token_hidden_states[0].to(input_i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tie_word_embeddings`

Occurrences: 7

Context: ...        use_cache: Optional[bool] = True,         tie_word_embeddings: Optional[bool] = False,         rope_parameters:...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `time_embed`

Occurrences: 4

Context: ...dim=256):         super().__init__()         self.time_embed = SinusPositionEmbedding(freq_embed_dim)         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `time_embedding`

Occurrences: 8

Context: ...batch_size)          # Compute embeddings         time_embedding = self.time_embed(time_step)         text_embeddi...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `time_end`

Occurrences: 12

Context: ... _rk4_step(self, function, time_start, time_step, time_end, value_start, function_value_start=None):        ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `time_hidden`

Occurrences: 6

Context: ... dim)])      def forward(self, timestep):         time_hidden = self.time_embed(timestep)         time_hidden =...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `time_indices`

Occurrences: 3

Context: ...   # Compute time indices     if is_even:         time_indices = torch.arange(-half_size, half_size) + 0.5     e...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `time_mlp`

Occurrences: 2

Context: ...nusPositionEmbedding(freq_embed_dim)         self.time_mlp = nn.ModuleList([nn.Linear(freq_embed_dim, dim), ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `time_point`

Occurrences: 4

Context: ...lf, time_start, time_end, value_start, value_end, time_point):         if time_point == time_start:           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `time_points`

Occurrences: 7

Context: ...value_end - value_start)      def integrate(self, time_points):         solution = torch.empty(             len...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `time_start`

Occurrences: 15

Context: ...thirds = 2 / 3      def _rk4_step(self, function, time_start, time_step, time_end, value_start, function_value...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `time_step`

Occurrences: 21

Context: ... 3      def _rk4_step(self, function, time_start, time_step, time_end, value_start, function_value_start=None...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `to_k`

Occurrences: 2

Context: ...(config.hidden_size, self.inner_dim)         self.to_k = nn.Linear(config.hidden_size, self.inner_dim)  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `to_out`

Occurrences: 3

Context: ...config.hidden_size, self.inner_dim)          self.to_out = nn.ModuleList([nn.Linear(self.inner_dim, config...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `to_q`

Occurrences: 2

Context: ...pout         self.is_causal = False          self.to_q = nn.Linear(config.hidden_size, self.inner_dim)  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `to_v`

Occurrences: 2

Context: ...(config.hidden_size, self.inner_dim)         self.to_v = nn.Linear(config.hidden_size, self.inner_dim)  ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `token_audio`

Occurrences: 2

Context: ...oken_audio_list.append(each_audio_states)         token_audio = torch.cat(token_audio_list, dim=0)         retu...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `token_audio_list`

Occurrences: 3

Context: ...ates.split(aftercnn_lens.tolist(), dim=0)         token_audio_list = []         for each_audio_states in hidden_stat...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `token_hidden_states`

Occurrences: 4

Context: ...ice)         thinker_token_embeds = [             token_hidden_states[0].to(input_ids.device) for token_hidden_states i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `token_indices`

Occurrences: 7

Context: ...pos_ids      def get_chunked_index(         self, token_indices: torch.Tensor, tokens_per_chunk: int, remove_inde...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tokens_per_chunk`

Occurrences: 2

Context: ...index(         self, token_indices: torch.Tensor, tokens_per_chunk: int, remove_index: int     ) -> list[tuple[int, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tokens_per_second`

Occurrences: 3

Context: ...             **kwargs,         )         del self.tokens_per_second   class Qwen2_5OmniAudioEncoderConfig(Qwen2AudioE...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...      "do_sample": talker_do_sample,             "top_k": talker_top_k,             "top_p": talker_top_p...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...,             "top_k": talker_top_k,             "top_p": talker_top_p,             "temperature": talker...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `torch`

Occurrences: 334

Context: ...t Any, Optional, Union  import numpy as np import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...al, Union  import numpy as np import torch import torch.nn.functional as F from torch import nn from torch.n...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...al, Union  import numpy as np import torch import torch.nn.functional as F from torch import nn from torch.nn import Pa...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `total_input_ids`

Occurrences: 2

Context: ... None or video_grid_thw is not None):             total_input_ids = input_ids             if attention_mask is not ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `transformer_block`

Occurrences: 2

Context: ...states)          # Transformer blocks         for transformer_block in self.transformer_blocks:             hidden_st...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `transformer_blocks`

Occurrences: 3

Context: ..._heads = config.num_attention_heads          self.transformer_blocks = nn.ModuleList()         for i in range(config.n...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `transformers`

Occurrences: 18

Context: ...ch import nn from torch.nn import Parameter  from transformers.models.llama.modeling_llama import LlamaRotaryEmb...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `transformers.models.llama.modeling_llama`

Occurrences: 1

Context: ...ch import nn from torch.nn import Parameter  from transformers.models.llama.modeling_llama import LlamaRotaryEmbedding, rotate_half from tra...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `transformers.models.qwen2_5_vl.configuration_qwen2_5_vl`

Occurrences: 1

Context: ...ama import LlamaRotaryEmbedding, rotate_half from transformers.models.qwen2_5_vl.configuration_qwen2_5_vl import Qwen2_5_VLVisionConfig from transformers.m...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `transformers.models.qwen2_5_vl.modeling_qwen2_5_vl`

Occurrences: 1

Context: ...ion_qwen2_5_vl import Qwen2_5_VLVisionConfig from transformers.models.qwen2_5_vl.modeling_qwen2_5_vl import (     Qwen2_5_VisionTransformerPretrainedM...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `transformers.models.qwen2_audio.configuration_qwen2_audio`

Occurrences: 1

Context: ...LVisionBlock,     eager_attention_forward, ) from transformers.models.qwen2_audio.configuration_qwen2_audio import Qwen2AudioEncoderConfig from transformers....

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `transformers.models.qwen2_audio.modeling_qwen2_audio`

Occurrences: 1

Context: ...n_qwen2_audio import Qwen2AudioEncoderConfig from transformers.models.qwen2_audio.modeling_qwen2_audio import Qwen2AudioEncoderLayer from transformers.m...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `transformers.models.qwen2_vl.modeling_qwen2_vl`

Occurrences: 1

Context: ...ng_qwen2_audio import Qwen2AudioEncoderLayer from transformers.models.qwen2_vl.modeling_qwen2_vl import Qwen2VLRotaryEmbedding  from ...cache_util...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 4

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         max...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tts_codec_end_token_id`

Occurrences: 5

Context: ...n index to encode the start of tts codec.         tts_codec_end_token_id (`int`, *optional*, defaults to 8294):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tts_codec_mask_token_id`

Occurrences: 5

Context: ...ken index to encode the pad of tts codec.         tts_codec_mask_token_id (`int`, *optional*, defaults to 8296):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tts_codec_pad_token_id`

Occurrences: 5

Context: ...ken index to encode the end of tts codec.         tts_codec_pad_token_id (`int`, *optional*, defaults to 8292):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tts_codec_start_token_id`

Occurrences: 5

Context: ...oken index to encode the pad of tts text.         tts_codec_start_token_id (`int`, *optional*, defaults to 8293):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tts_text_end_token_id`

Occurrences: 5

Context: ...en index to encode the start of tts text.         tts_text_end_token_id (`int`, *optional*, defaults to 151861):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tts_text_pad_token_id`

Occurrences: 5

Context: ...oken index to encode the end of tts text.         tts_text_pad_token_id (`int`, *optional*, defaults to 151859):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `tts_text_start_token_id`

Occurrences: 5

Context: ...ids` passed when calling [`Qwen2VLModel`]         tts_text_start_token_id (`int`, *optional*, defaults to 151860):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...emb.sin(), emb.cos()), dim=-1)         return emb.type_as(hidden_states)   class DiTTimestepEmbedding(nn.Mo...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `unique_consecutive`

Occurrences: 1

Context: ...nt32,         )         cu_window_seqlens = torch.unique_consecutive(cu_window_seqlens)          seq_len, _ = hidden_s...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `up_kernel_size`

Occurrences: 2

Context: ...io: int = 2,         down_ratio: int = 2,         up_kernel_size: int = 12,         down_kernel_size: int = 12,   ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `up_ratio`

Occurrences: 2

Context: ...init__(         self,         activation,         up_ratio: int = 2,         down_ratio: int = 2,         up...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `upsample_initial_channel`

Occurrences: 10

Context: ...    The dimension of the mel-spectrogram.         upsample_initial_channel (`int`, *optional*, defaults to 1536):           ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 5

Context: ...sampling rates for each upsampling layer.         upsample_kernel_sizes (`list[int]`, *optional*, defaults to `[11, 7, 4,...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `upsample_rates`

Occurrences: 7

Context: ...f dilation sizes for each residual block.         upsample_rates (`list[int]`, *optional*, defaults to `[5, 3, 2, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `urllib.request`

Occurrences: 2

Context: ...      >>> from io import BytesIO         >>> from urllib.request import urlopen         >>> import librosa        ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `urlopen`

Occurrences: 4

Context: ...rt BytesIO         >>> from urllib.request import urlopen         >>> import librosa         >>> from qwen_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `use_audio_in_video`

Occurrences: 23

Context: ...tion_mask: Optional[torch.Tensor] = None,         use_audio_in_video: bool = False,         audio_seqlens: Optional[to...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `use_cache`

Occurrences: 24

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if inputs_embeds is None:             # ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `use_safetensors`

Occurrences: 3

Context: ...     token=None,         revision="main",         use_safetensors=None,         weights_only=True,         **kwargs...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `use_sliding_window`

Occurrences: 10

Context: ...    relevant if `config.is_decoder=True`.         use_sliding_window (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `user_token_id`

Occurrences: 4

Context: ...d token index to encode the audio prompt.         user_token_id (`int, *optional*, defaults to 872):             ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `value_end`

Occurrences: 3

Context: ...polation(self, time_start, time_end, value_start, value_end, time_point):         if time_point == time_start...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `value_start`

Occurrences: 12

Context: ...(self, function, time_start, time_step, time_end, value_start, function_value_start=None):         k1 = functio...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `value_states`

Occurrences: 9

Context: ...).reshape(seq_length, self.num_heads, -1)         value_states = self.v_proj(hidden_states).reshape(seq_length, ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_chunk_index`

Occurrences: 6

Context: ...dio_chunk_indexes))):                             video_chunk_index = video_chunk_indexes[j] if j < len(video_chunk_i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_chunk_indexes`

Occurrences: 4

Context: ...onds * seconds_per_chunk)                         video_chunk_indexes = self.get_chunked_index(video_llm_pos_ids[0], t_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_embeds`

Occurrences: 7

Context: ...xel_values_videos.type(self.visual.dtype)         video_embeds = self.visual(pixel_values_videos, grid_thw=video...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_features`

Occurrences: 5

Context: ...ures: Optional[torch.FloatTensor] = None,         video_features: Optional[torch.FloatTensor] = None,     ):      ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_grid_thw`

Occurrences: 27

Context: ...d_thw: Optional[torch.LongTensor] = None,         video_grid_thw: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_ids_mask`

Occurrences: 3

Context: ...t("pixel_values_videos") is not None:             video_ids_mask = input_ids == self.config.thinker_config.video_t...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_idx`

Occurrences: 11

Context: ..._ids.device,             )             image_idx, video_idx, audio_idx = 0, 0, 0             for i, input_ids...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_len`

Occurrences: 4

Context: ...                        )                         video_len = video_grid_thw[video_idx].prod() // (spatial_me...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_llm_pos_ids`

Occurrences: 3

Context: ...                 ).long()                         video_llm_pos_ids = self.get_llm_pos_ids_for_vision(               ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_mask`

Occurrences: 4

Context: ...mbeds.device, inputs_embeds.dtype)             _, video_mask, _ = self.get_placeholder_mask(                 i...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_mask_tensor`

Occurrences: 2

Context: ...ueeze(-1).expand_as(embeds_to_talker)             video_mask_tensor = torch.zeros(                 [video_ids_mask.su...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_nums`

Occurrences: 4

Context: ...ds[attention_mask[i]]                 image_nums, video_nums, audio_nums = 0, 0, 0                 vision_star...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_second_per_grid`

Occurrences: 12

Context: ...ition: Optional[torch.LongTensor] = None,         video_second_per_grid: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_token_id`

Occurrences: 9

Context: ...  "image_token_id": "image_token_index",         "video_token_id": "video_token_index",         "audio_token_id": ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `video_token_index`

Occurrences: 11

Context: ...e token index to encode the image prompt.         video_token_index (`int`, *optional*, defaults to 151656):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `vision_config`

Occurrences: 16

Context: ...alizing a Qwen2_5OmniVisionEncoder config     >>> vision_config = Qwen2_5OmniVisionEncoderConfig()      >>> # Ini...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `vision_end_token_id`

Occurrences: 4

Context: ...oken index to encode the start of vision.         vision_end_token_id (`int`, *optional*, defaults to 151653):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `vision_idx`

Occurrences: 3

Context: ...on(         self,         start_idx: int,         vision_idx: int,         spatial_merge_size: int,         t_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `vision_start_indices`

Occurrences: 2

Context: ... video_nums, audio_nums = 0, 0, 0                 vision_start_indices = torch.argwhere(input_ids == vision_start_token_...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `vision_start_token_id`

Occurrences: 7

Context: ...en index to encode the mask of tts codec.         vision_start_token_id (`int`, *optional*, defaults to 151652):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `vision_tokens`

Occurrences: 4

Context: ...vision_start_token_id).squeeze(1)                 vision_tokens = input_ids[vision_start_indices + 1]            ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `vocab_size`

Occurrences: 19

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 152064):         ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `w_index`

Occurrences: 2

Context: ...d(len(t_index), -1, llm_grid_w).flatten()         w_index = torch.arange(llm_grid_w).view(1, 1, -1).expand(...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `weights_only`

Occurrences: 4

Context: ...safe()         for key, value in torch.load(path, weights_only=True).items():             self.speaker_map[key] ...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `window_index`

Occurrences: 4

Context: ...ary_pos_emb = self.rot_pos_emb(grid_thw)          window_index, cu_window_seqlens = self.get_window_index(grid_t...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `window_size`

Occurrences: 2

Context: ...ge_size=2,         temporal_patch_size=2,         window_size=112,         out_hidden_size=3584,         fullat...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

### `zeros_like`

Occurrences: 5

Context: ...r_embedding = torch.cat([speaker_embedding, torch.zeros_like(speaker_embedding)], dim=0)             condition...

[View in documentation](modular_qwen2_5_omni.py_docs.md)

