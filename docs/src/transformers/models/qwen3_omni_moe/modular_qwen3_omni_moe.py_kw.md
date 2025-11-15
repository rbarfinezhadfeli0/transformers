# Keywords: modular_qwen3_omni_moe.py

**File**: `src/transformers/models/qwen3_omni_moe/modular_qwen3_omni_moe.py`
**Keywords extracted**: 597

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...audio_utils import AudioInput from ...cac...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ... continue             else:                 raise AssertionError("Expect role id after <|im_start|> (assistant, us...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `AudioInput`

Occurrences: 2

Context: ...ivations import ACT2FN from ...audio_utils import AudioInput from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     CausalLMOutputW...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     CausalLMOutputWithPast,     MoeCausalLMOutpu...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...nedConfig from ...feature_extraction_utils import BatchFeature from ...generation import GenerationMixin from .....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...tils import AudioInput from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...port AudioInput from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...ures(         self,         input_features: torch.FloatTensor,         feature_attention_mask: Optional[torch.L...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ils import BatchFeature from ...generation import GenerationMixin from ...image_utils import ImageInput from ...mas...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...import GenerationMixin from ...image_utils import ImageInput from ...masking_utils import create_causal_mask f...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...orm = use_postshuffle_norm         self.ln_q = nn.LayerNorm(self.hidden_size if use_postshuffle_norm else con...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `LayerScale`

Occurrences: 1

Context: ... defaults to 0.01):             Initial value for LayerScale applied in transformer blocks, helping stabilize ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `LongTensor`

Occurrences: 30

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.L...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `MimiLayerScale`

Occurrences: 2

Context: ...e_batched_videos from ..mimi.modeling_mimi import MimiLayerScale from ..qwen2_5_omni.configuration_qwen2_5_omni im...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `ModuleList`

Occurrences: 13

Context: ...nfig.hidden_size, eps=1e-6)         self.mlp = nn.ModuleList(             [                 nn.Linear(self.hid...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 2

Context: ...utputWithPast,     MoeCausalLMOutputWithPast,     MoeModelOutputWithPast, ) from ...modeling_rope_utils import RopeParamet...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...     if speaker_id is None:                 raise NotImplementedError(f"Speaker {speaker} not implemented")            ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Optional`

Occurrences: 123

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `OutputRecorder`

Occurrences: 5

Context: ...eturn_tuple, logging from ...utils.generic import OutputRecorder, TransformersKwargs, check_model_inputs from ...v...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 13

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeat...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...dardize_rope_params from ...modeling_utils import PreTrainedModel from ...processing_utils import ProcessorMixin, U...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `PretrainedModel`

Occurrences: 1

Context: ...ig.num_experts_per_tok      # Should inherit from PretrainedModel, but cannot inherit multiple classes in modular  ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `ProcessorMixin`

Occurrences: 3

Context: ...t PreTrainedModel from ...processing_utils import ProcessorMixin, Unpack from ...tokenization_utils_base import Te...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...rmissions and # limitations under the License. """PyTorch Qwen3Omni model (Audio, Image, Video)."""  import...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen2MoeSparseMoeBlock`

Occurrences: 2

Context: ...Kwargs from ..qwen2_moe.modeling_qwen2_moe import Qwen2MoeSparseMoeBlock from ..qwen3.configuration_qwen3 import Qwen3Conf...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen2_5OmniProcessor`

Occurrences: 2

Context: ...rom ..qwen2_5_omni.processing_qwen2_5_omni import Qwen2_5OmniProcessor, Qwen2_5OmniProcessorKwargs from ..qwen2_moe.mode...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3Config`

Occurrences: 2

Context: ...eMoeBlock from ..qwen3.configuration_qwen3 import Qwen3Config from ..qwen3.modeling_qwen3 import (     Qwen3Att...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3MoeConfig`

Occurrences: 3

Context: ...) from ..qwen3_moe.configuration_qwen3_moe import Qwen3MoeConfig from ..qwen3_moe.modeling_qwen3_moe import (     ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeAudioAttention`

Occurrences: 1

Context: ...eturn position_ids, mrope_position_deltas   class Qwen3OmniMoeAudioAttention(Qwen2_5OmniAudioAttention):     def __init__(self...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeAudioEncoder`

Occurrences: 1

Context: ...elf.embed_dim, self.embed_dim, bias=True)   class Qwen3OmniMoeAudioEncoder(Qwen2_5OmniAudioEncoder):     def __init__(self, ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeAudioEncoderConfig`

Occurrences: 2

Context: ...hs // 100) * 13     return output_lengths   class Qwen3OmniMoeAudioEncoderConfig(Qwen2_5OmniAudioEncoderConfig):     def __init__(...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCausalConvNet`

Occurrences: 6

Context: ..."] = residual_codes         return inputs   class Qwen3OmniMoeCausalConvNet(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCausalTransConvNet`

Occurrences: 3

Context: ...turn self.conv(hidden_state).contiguous()   class Qwen3OmniMoeCausalTransConvNet(nn.Module):     def __init__(self, in_channels, o...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2Wav`

Occurrences: 3

Context: ...den = block(hidden)         return hidden   class Qwen3OmniMoeCode2Wav(Qwen3OmniMoePreTrainedModel):     input_modalitie...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavAttention`

Occurrences: 3

Context: ...dden_states          return hidden_states   class Qwen3OmniMoeCode2WavAttention(Qwen3Attention):     def __init__(self, config: Q...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavConfig`

Occurrences: 13

Context: ...ker_id         super().__init__(**kwargs)   class Qwen3OmniMoeCode2WavConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavDecoderBlock`

Occurrences: 3

Context: ...e)         return hidden_state + residual   class Qwen3OmniMoeCode2WavDecoderBlock(Qwen3OmniMoePreTrainedModel):     def __init__(se...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavDecoderResidualUnit`

Occurrences: 2

Context: ... )   class SnakeBeta(SnakeBeta):     pass   class Qwen3OmniMoeCode2WavDecoderResidualUnit(nn.Module):     def __init__(self, dim: int = 16,...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavLayerScale`

Occurrences: 3

Context: ...oeCode2WavRMSNorm(Qwen3RMSNorm):     pass   class Qwen3OmniMoeCode2WavLayerScale(MimiLayerScale):     pass   class Qwen3OmniMoeCod...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavMlp`

Occurrences: 2

Context: ...lf.sliding_window = config.sliding_window   class Qwen3OmniMoeCode2WavMlp(Qwen3MLP):     pass   class Qwen3OmniMoeCode2WavR...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavRMSNorm`

Occurrences: 3

Context: ...en3OmniMoeCode2WavMlp(Qwen3MLP):     pass   class Qwen3OmniMoeCode2WavRMSNorm(Qwen3RMSNorm):     pass   class Qwen3OmniMoeCode2...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavTransformerLayer`

Occurrences: 3

Context: ...e2WavLayerScale(MimiLayerScale):     pass   class Qwen3OmniMoeCode2WavTransformerLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavTransformerModel`

Occurrences: 3

Context: ...den_states)          return hidden_states   class Qwen3OmniMoeCode2WavTransformerModel(Qwen3Model):     _can_record_outputs = {         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeConfig`

Occurrences: 6

Context: ...ding_attention"] * self.num_hidden_layers   class Qwen3OmniMoeConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeConvNeXtBlock`

Occurrences: 2

Context: ...         return hidden_state.contiguous()   class Qwen3OmniMoeConvNeXtBlock(nn.Module):     def __init__(self, dim: int):    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeForConditionalGeneration`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`Qwen3OmniMoeForConditionalGeneration`]. It is used to instantiate a Qwen3Omni     mode...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoePreTrainedModel`

Occurrences: 5

Context: ...urn self.thinker_config.get_text_config()   class Qwen3OmniMoePreTrainedModel(Qwen2_5OmniPreTrainedModel, PreTrainedModel):    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoePreTrainedModelForConditionalGeneration`

Occurrences: 4

Context: ...(module.router.weight, mean=0.0, std=std)   class Qwen3OmniMoePreTrainedModelForConditionalGeneration(Qwen2_5OmniPreTrainedModelForConditionalGeneratio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeProcessor`

Occurrences: 2

Context: ...n_attention_mask": True,         },     }   class Qwen3OmniMoeProcessor(Qwen2_5OmniProcessor, ProcessorMixin):     def re...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeProcessorKwargs`

Occurrences: 2

Context: ...ker_result.sequences, talker_wavs.float()   class Qwen3OmniMoeProcessorKwargs(Qwen2_5OmniProcessorKwargs):     _defaults = {   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeRotaryEmbedding`

Occurrences: 1

Context: ...ntion(config=config, layer_idx=layer_idx)   class Qwen3OmniMoeRotaryEmbedding(Qwen3RotaryEmbedding):     pass   class Qwen3Omni...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerCodePredictorAttention`

Occurrences: 4

Context: ...   generation_steps: Optional[int] = None   class Qwen3OmniMoeTalkerCodePredictorAttention(Qwen3Attention):     pass   class Qwen3OmniMoeTal...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerCodePredictorConfig`

Occurrences: 10

Context: ...     self.video_token_id = video_token_id   class Qwen3OmniMoeTalkerCodePredictorConfig(Qwen3Config):     def __init__(         self,    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerCodePredictorDecoderLayer`

Occurrences: 4

Context: ...dictorAttention(Qwen3Attention):     pass   class Qwen3OmniMoeTalkerCodePredictorDecoderLayer(Qwen3DecoderLayer):     def __init__(self, config...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerCodePredictorModel`

Occurrences: 3

Context: ...Embedding(Qwen3RotaryEmbedding):     pass   class Qwen3OmniMoeTalkerCodePredictorModel(Qwen3Model):     config_class = Qwen3OmniMoeTalke...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerCodePredictorModelForConditionalGeneration`

Occurrences: 4

Context: ..._values if use_cache else None,         )   class Qwen3OmniMoeTalkerCodePredictorModelForConditionalGeneration(Qwen3ForCausalLM):     config_class = Qwen3OmniMo...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerConfig`

Occurrences: 11

Context: ...     self.sliding_window = sliding_window   class Qwen3OmniMoeTalkerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerDecoderLayer`

Occurrences: 4

Context: ...oeBlock(Qwen2MoeSparseMoeBlock):     pass   class Qwen3OmniMoeTalkerDecoderLayer(Qwen3MoeDecoderLayer):     def __init__(self, con...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerForConditionalGeneration`

Occurrences: 3

Context: ...elf):         return self.codec_embedding   class Qwen3OmniMoeTalkerForConditionalGeneration(Qwen3MoeForCausalLM):     config_class = Qwen3Omn...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerModel`

Occurrences: 3

Context: ...n3OmniMoeTalkerTextSparseMoeBlock(config)   class Qwen3OmniMoeTalkerModel(Qwen3VLMoeTextModel):     config_class = Qwen3Omn...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerResizeMLP`

Occurrences: 3

Context: ...  rope_deltas=self.rope_deltas,         )   class Qwen3OmniMoeTalkerResizeMLP(nn.Module):     def __init__(self, config: Qwen3O...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerRotaryEmbedding`

Occurrences: 2

Context: ...    generation_step: Optional[int] = None   class Qwen3OmniMoeTalkerRotaryEmbedding(Qwen3OmniMoeThinkerTextRotaryEmbedding):     pass...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerTextConfig`

Occurrences: 8

Context: ...   self.num_code_groups = num_code_groups   class Qwen3OmniMoeTalkerTextConfig(Qwen3MoeConfig):     def __init__(         self, ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerTextMLP`

Occurrences: 1

Context: ...iMoeThinkerTextRotaryEmbedding):     pass   class Qwen3OmniMoeTalkerTextMLP(Qwen3MoeMLP):     pass   class Qwen3OmniMoeTalker...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerTextSparseMoeBlock`

Occurrences: 4

Context: ...niMoeTalkerTextMLP(Qwen3MoeMLP):     pass   class Qwen3OmniMoeTalkerTextSparseMoeBlock(Qwen2MoeSparseMoeBlock):     pass   class Qwen3Om...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTextConfig`

Occurrences: 5

Context: ...rConfig(Qwen3VLMoeVisionConfig):     pass   class Qwen3OmniMoeTextConfig(Qwen3MoeConfig):     def __init__(         self, ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerConfig`

Occurrences: 10

Context: ...on", "interleaved", "mrope_interleaved"})   class Qwen3OmniMoeThinkerConfig(Qwen2_5OmniThinkerConfig):     r"""     This is t...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerForConditionalGeneration`

Occurrences: 3

Context: ...deltas: Optional[torch.LongTensor] = None   class Qwen3OmniMoeThinkerForConditionalGeneration(Qwen2_5OmniThinkerForConditionalGeneration):     ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerModel`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import Qwen3OmniMoeThinkerModel, Qwen3OmniMoeThinkerConfig      >>> # Initializin...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextAttention`

Occurrences: 7

Context: ...Config):         super().__init__(config)   class Qwen3OmniMoeThinkerTextAttention(Qwen3MoeAttention):     def __init__(self, config...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextDecoderLayer`

Occurrences: 5

Context: ...r_idx)         self.sliding_window = None   class Qwen3OmniMoeThinkerTextDecoderLayer(Qwen3MoeDecoderLayer):     def __init__(self, con...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextExperts`

Occurrences: 1

Context: ...(Qwen3VLMoeTextRotaryEmbedding):     pass   class Qwen3OmniMoeThinkerTextExperts(Qwen3MoeExperts):     """     ModuleList of exper...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextModel`

Occurrences: 2

Context: ...onfig     config = Qwen3OmniMoeTextConfig   class Qwen3OmniMoeThinkerTextModel(Qwen3VLMoeTextModel):     config_class = Qwen3Omn...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextPreTrainedModel`

Occurrences: 2

Context: ...oeThinkerTextAttention(config, layer_idx)   class Qwen3OmniMoeThinkerTextPreTrainedModel(Qwen3MoePreTrainedModel):     config_class = Qwen...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextRotaryEmbedding`

Occurrences: 3

Context: ...st(self):         return self.merger_list   class Qwen3OmniMoeThinkerTextRotaryEmbedding(Qwen3VLMoeTextRotaryEmbedding):     pass   class ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerTextSparseMoeBlock`

Occurrences: 4

Context: ...g.initializer_range         if isinstance(module, Qwen3OmniMoeThinkerTextSparseMoeBlock):             init.normal_(module.experts.gate_up...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionAttention`

Occurrences: 1

Context: ...elOutput(last_hidden_state=hidden_states)   class Qwen3OmniMoeVisionAttention(Qwen3VLMoeVisionAttention):     def __init__(self...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionEncoder`

Occurrences: 1

Context: ...den = layer(hidden)         return hidden   class Qwen3OmniMoeVisionEncoder(Qwen3VLMoeVisionModel):     config: Qwen3OmniMoeV...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionEncoderConfig`

Occurrences: 4

Context: ...mple_hidden_size = downsample_hidden_size   class Qwen3OmniMoeVisionEncoderConfig(Qwen3VLMoeVisionConfig):     pass   class Qwen3Om...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionPatchMerger`

Occurrences: 2

Context: ...Config):         super().__init__(config)   class Qwen3OmniMoeVisionPatchMerger(nn.Module):     def __init__(self, config: Qwen3O...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `Qwen3VLMoeVisionConfig`

Occurrences: 2

Context: ... ..qwen3_vl_moe.configuration_qwen3_vl_moe import Qwen3VLMoeVisionConfig from ..qwen3_vl_moe.modeling_qwen3_vl_moe import ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `RopeParameters`

Occurrences: 8

Context: ...putWithPast, ) from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `SnakeBeta`

Occurrences: 7

Context: ...  Qwen2_5OmniThinkerForConditionalGeneration,     SnakeBeta, ) from ..qwen2_5_omni.processing_qwen2_5_omni im...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `TextInput`

Occurrences: 2

Context: ...in, Unpack from ...tokenization_utils_base import TextInput from ...utils import auto_docstring, can_return_t...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ging from ...utils.generic import OutputRecorder, TransformersKwargs, check_model_inputs from ...video_utils import Vi...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...      if input_ids is not None:             raise ValueError("`input_ids` is expected to be `None`")          ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: ...gs, check_model_inputs from ...video_utils import VideoInput, make_batched_videos from ..mimi.modeling_mimi im...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 2

Context: ...rds the `audio` and `kwargs` arguments to         WhisperFeatureExtractor's [`~WhisperFeatureExtractor.__call__`] if `audio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...nd(sample)         return processed_text      def __call__(         self,         text: TextInput = None,   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `__init__`

Occurrences: 72

Context: ...derConfig(Qwen2_5OmniAudioEncoderConfig):     def __init__(         self,         num_mel_bins: Optional[int...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `_get_extra_padding_for_conv1d`

Occurrences: 2

Context: ...padding = self.kernel_size - self.stride      def _get_extra_padding_for_conv1d(self, hidden_state: torch.Tensor) -> int:        ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 6

Context: ..., )   logger = logging.get_logger(__name__)   def _get_feat_extract_output_lengths(input_lengths):     """     Computes the output l...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `_get_talker_assistant_parts`

Occurrences: 2

Context: ...t_hidden         return user_talker_part      def _get_talker_assistant_parts(         self, im_start_index, segment_end_index,...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `_get_talker_user_parts`

Occurrences: 2

Context: ...code2wav         self.has_talker = False      def _get_talker_user_parts(         self, im_start_index, segment_end_index,...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...l, PreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `_update_model_kwargs_for_generation`

Occurrences: 4

Context: ...on_steps=generation_steps + 1,         )      def _update_model_kwargs_for_generation(self, outputs, model_kwargs, is_encoder_decoder=F...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `accept_hidden_layer`

Occurrences: 6

Context: ...ch token in the codec-generated sequence.         accept_hidden_layer (`int`, *optional*, defaults to 18):             ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ....text_config.hidden_size, bias=True)         self.act_fn = ACT2FN[config.text_config.hidden_act]      def ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `activation_dropout`

Occurrences: 2

Context: ...ivation_function: Optional[int] = "gelu",         activation_dropout: Optional[int] = 0,         scale_embedding: Opti...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `activation_function`

Occurrences: 3

Context: ...    attention_dropout: Optional[int] = 0,         activation_function: Optional[int] = "gelu",         activation_dropo...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `aftercnn_lens`

Occurrences: 4

Context: ...nput_features,         feature_lens=None,         aftercnn_lens=None,     ):         aftercnn_lens = _get_feat_ex...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `apply_chat_template`

Occurrences: 2

Context: ...=kwargs.get("return_tensors"),         )      def apply_chat_template(self, conversations, chat_template=None, **kwargs...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `assistant_codec_hidden`

Occurrences: 2

Context: ...,             dtype=torch.long,         )         assistant_codec_hidden = torch.cat(             (                 torch....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `assistant_hidden`

Occurrences: 4

Context: ...mbed, tts_bos_embed, tts_eos_embed     ):         assistant_hidden = self.talker.text_projection(thinker_embed[:, im...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `assistant_text_hidden`

Occurrences: 4

Context: ...tts_pad_embed.device         )  # [1 t d]         assistant_text_hidden = torch.cat(             (                 assist...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `assistant_token_id`

Occurrences: 5

Context: ...token_id=8948,         user_token_id=872,         assistant_token_id=77091,         **kwargs,     ):         if thinke...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `attention_bias`

Occurrences: 10

Context: ...ters | dict[str, RopeParameters]] = None,         attention_bias: Optional[bool] = False,         sliding_window: ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `attention_dropout`

Occurrences: 12

Context: ...1280,         dropout: Optional[int] = 0,         attention_dropout: Optional[int] = 0,         activation_function: ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `attention_mask`

Occurrences: 46

Context: ...d_thw: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         use_audio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ... attention_mask=causal_mask_mapping[decoder_layer.attention_type],                 position_ids=position_ids,     ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `attribute_map`

Occurrences: 2

Context: ... "qwen3_omni_moe_thinker"     # Override parent's attribute_map as we use audio_token_id directly, not audio_toke...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_bos_eos_token`

Occurrences: 1

Context: ...proj         del self.avg_pooler         del self.audio_bos_eos_token         del self.conv1         del self.conv2    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_bos_token`

Occurrences: 1

Context: ...placeholder_string = self.vision_bos_token + self.audio_bos_token                         while video_data_index < ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_config`

Occurrences: 3

Context: ...Config`] for more information.      Args:         audio_config (`dict`, *optional*):             The config dict...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_data_index`

Occurrences: 14

Context: ...      )                         video_data_index, audio_data_index = 0, 0                         while (           ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_end_token_id`

Occurrences: 1

Context: ...      del self.video_token_index         del self.audio_end_token_id         self.audio_token_id = audio_token_id     ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_eos_token`

Occurrences: 1

Context: ...                       placeholder_string += self.audio_eos_token + self.vision_eos_token                         s...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_feature_lengths`

Occurrences: 16

Context: ..._mask: Optional[torch.LongTensor] = None,         audio_feature_lengths: Optional[torch.LongTensor] = None,     ):       ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_features`

Occurrences: 6

Context: ...     feature_lens=feature_lens,         )         audio_features = audio_outputs.last_hidden_state          return...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_idx`

Occurrences: 5

Context: ...,             )             image_idx, video_idx, audio_idx = 0, 0, 0             for i, input_ids in enumera...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_inputs`

Occurrences: 8

Context: ..., 1.0)          if audio is not None:             audio_inputs = self.feature_extractor(audio, **output_kwargs["...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_kwargs`

Occurrences: 2

Context: ...768 * 32 * 32,             },         },         "audio_kwargs": {             "sampling_rate": 16000,          ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_len`

Occurrences: 6

Context: ...min_ed == ed_audio_start:                         audio_len = _get_feat_extract_output_lengths(audio_seqlens[...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_lengths`

Occurrences: 6

Context: ...ecial_tokens(         self,         text,         audio_lengths,         image_grid_thw,         video_grid_thw, ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_llm_pos_ids`

Occurrences: 7

Context: ...audio_seqlens[audio_idx])                         audio_llm_pos_ids = torch.arange(audio_len).view(1, -1).expand(3, -...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_mask`

Occurrences: 2

Context: ...ds.device, inputs_embeds.dtype)             _, _, audio_mask = self.get_placeholder_mask(input_ids, inputs_emb...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_nums`

Occurrences: 5

Context: ..._mask[i]]                 image_nums, video_nums, audio_nums = 0, 0, 0                 vision_start_indices = ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_outputs`

Occurrences: 2

Context: ... None else feature_attention_mask.sum(-1)         audio_outputs = self.audio_tower(             input_features,  ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_placeholder`

Occurrences: 4

Context: ...     sample = sample.replace(self.audio_token, "<|audio_placeholder|>" * next(audio_lengths), 1)                 elif...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_seqlens`

Occurrences: 6

Context: ...        use_audio_in_video: bool = False,         audio_seqlens: Optional[torch.LongTensor] = None,         secon...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_start_token_id`

Occurrences: 12

Context: ... The increment of position id per second.         audio_start_token_id (`int`, *optional*, defaults to 151647):         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_token`

Occurrences: 4

Context: ...special_tokens = [re.escape(tok) for tok in [self.audio_token, self.image_token, self.video_token]]            ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_token_id`

Occurrences: 13

Context: ...e config dictionary of the text backbone.         audio_token_id (`int`, *optional*, defaults to 151646):         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_token_index`

Occurrences: 2

Context: ...ribute_map as we use audio_token_id directly, not audio_token_index     attribute_map = {}      def __init__(        ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_token_indices`

Occurrences: 5

Context: ...                    else:                         audio_token_indices = np.arange(next(audio_lengths))                 ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_tower`

Occurrences: 1

Context: ...tention_mask.sum(-1)         audio_outputs = self.audio_tower(             input_features,             feature_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...audio_utils import AudioInput from ...cache_utils import Cach...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ..._utils_base import TextInput from ...utils import auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `aux_loss`

Occurrences: 10

Context: ...t_text_config().vocab_size             )          aux_loss = None         if output_router_logits:          ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `avg_pooler`

Occurrences: 1

Context: ...__(config)         del self.proj         del self.avg_pooler         del self.audio_bos_eos_token         del ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `base_model_prefix`

Occurrences: 4

Context: ...class = Qwen3OmniMoeTalkerCodePredictorConfig     base_model_prefix = "talker.code_predictor.model"     _can_record_o...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `batch_first`

Occurrences: 2

Context: ...d_feature = nn.utils.rnn.pad_sequence(chunk_list, batch_first=True).transpose(1, 2)         feature_lens_after_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `bos_len`

Occurrences: 8

Context: ...rt + 1 == ed_audio_start:                         bos_len, eos_len = 2, 2                     else:        ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `broadcast_to`

Occurrences: 1

Context: ...                         video_token_indices = np.broadcast_to(                             video_token_indices,...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `cache_position`

Occurrences: 36

Context: ... = None,         use_audio_in_video=None,         cache_position=None,         video_second_per_grid=None,        ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...2FN from ...audio_utils import AudioInput from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...rt TextInput from ...utils import auto_docstring, can_return_tuple, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...     def apply_chat_template(self, conversations, chat_template=None, **kwargs):         return ProcessorMixin.ap...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...eneric import OutputRecorder, TransformersKwargs, check_model_inputs from ...video_utils import VideoInput, make_batch...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `chunk_lengths`

Occurrences: 6

Context: ...ature_lens / (self.n_window * 2)).long()          chunk_lengths = torch.tensor(             [self.n_window * 2] *...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `chunk_list`

Occurrences: 2

Context: ...[chunk_lengths == 0] = self.n_window * 2          chunk_list = input_features.T.split(chunk_lengths.tolist(), ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `chunk_num`

Occurrences: 3

Context: ...feat_extract_output_lengths(feature_lens)         chunk_num = torch.ceil(feature_lens / (self.n_window * 2))....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `chunk_size`

Occurrences: 3

Context: ...n=-1, max=1)      def chunked_decode(self, codes, chunk_size=300, left_context_size=25):         wavs = []    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `chunked_decode`

Occurrences: 2

Context: ...         return wav.clamp(min=-1, max=1)      def chunked_decode(self, codes, chunk_size=300, left_context_size=25...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `class`

Occurrences: 59

Context: ..._lengths // 100) * 13     return output_lengths   class Qwen3OmniMoeAudioEncoderConfig(Qwen2_5OmniAudioEn...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `cnn_len`

Occurrences: 3

Context: ..._window_infer // (self.n_window * 2))         for cnn_len in aftercnn_lens:             cu_chunk_lens += [w...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `code_embedding`

Occurrences: 2

Context: ...ransformerModel._from_config(config)         self.code_embedding = nn.Embedding(config.codebook_size * config.num_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `code_offset`

Occurrences: 2

Context: ..._size)         self.register_buffer(             "code_offset", torch.arange(config.num_quantizers).view(1, -1,...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `code_predictor`

Occurrences: 5

Context: ...dePredictorConfig     base_model_prefix = "talker.code_predictor.model"     _can_record_outputs = {         "atten...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `code_predictor_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         code_predictor_config (`dict`, *optional*):             A dictionary of...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codebook_size`

Occurrences: 6

Context: ...Config`] for more information.      Args:         codebook_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codec_bos_id`

Occurrences: 5

Context: ...g token ID used in codec input sequences.         codec_bos_id (`int`, *optional*, defaults to 4197):           ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codec_embedding`

Occurrences: 4

Context: ...dden_layers)             ]         )         self.codec_embedding = nn.ModuleList(             [nn.Embedding(config...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codec_eos_token_id`

Occurrences: 6

Context: ... latent planning before audio generation.         codec_eos_token_id (`int`, *optional*, defaults to 4198):           ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codec_head`

Occurrences: 2

Context: ... Qwen3OmniMoeTalkerResizeMLP(config)         self.codec_head = nn.Linear(config.text_config.hidden_size, confi...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codec_hiddens`

Occurrences: 2

Context: ...          ).to(last_id_hidden.device)             codec_hiddens = torch.cat(                 [last_id_hidden] + m...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codec_nothink_id`

Occurrences: 5

Context: ...ed tokens during think-and-speak process.         codec_nothink_id (`int`, *optional*, defaults to 4203):           ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codec_pad_id`

Occurrences: 5

Context: ...D marking the end of a thinking sequence.         codec_pad_id (`int`, *optional*, defaults to 4196):           ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codec_special_tokens`

Occurrences: 2

Context: ...          ),             dim=1,         )         codec_special_tokens = torch.tensor(             [                 [  ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codec_think_bos_id`

Occurrences: 5

Context: ...nking step is required during generation.         codec_think_bos_id (`int`, *optional*, defaults to 4204):           ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codec_think_eos_id`

Occurrences: 5

Context: ...ing the beginning of a thinking sequence.         codec_think_eos_id (`int`, *optional*, defaults to 4205):           ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `codes_chunk`

Occurrences: 2

Context: ...eft_context_size > 0 else start_index             codes_chunk = codes[..., start_index - context_size : end_ind...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `config_class`

Occurrences: 7

Context: ...TextPreTrainedModel(Qwen3MoePreTrainedModel):     config_class = Qwen3OmniMoeTextConfig     config = Qwen3OmniMo...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig from ...feature_extractio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `context_size`

Occurrences: 3

Context: ..._index + chunk_size, codes.shape[-1])             context_size = left_context_size if start_index - left_context...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `conv_chunksize`

Occurrences: 6

Context: ...     n_window_infer: Optional[int] = 400,         conv_chunksize: Optional[int] = 500,         downsample_hidden_s...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `conv_out`

Occurrences: 2

Context: ...sample_hidden_size, 3, 2, padding=1)         self.conv_out = nn.Linear(             config.downsample_hidden...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ls import ImageInput from ...masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `cu_chunk_lens`

Occurrences: 4

Context: ...tes = padded_embed[padded_mask_after_cnn]         cu_chunk_lens = [0]         window_aftercnn = padded_mask_after...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `cu_seqlens`

Occurrences: 2

Context: ...             cu_chunk_lens += [remainder]         cu_seqlens = torch.tensor(cu_chunk_lens, device=aftercnn_len...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `curr_video_grid_thw`

Occurrences: 4

Context: ...ange(next(audio_lengths))                         curr_video_grid_thw = next(video_grid_thw)                         he...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...   encoder_ffn_dim: Optional[int] = 5120,         d_model: Optional[int] = 1280,         dropout: Optional[...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...""  import math import re from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...io, Image, Video)."""  import math import re from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...nput_ids)          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `decoder_dim`

Occurrences: 8

Context: ...sively upsample feature maps to waveform.         decoder_dim (`int`, *optional*, defaults to 1536):           ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 4

Context: ...    attention_dropout: Optional[int] = 0,         decoder_sparse_step: Optional[int] = 1,         moe_intermediate_size...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `deepstack_merger_list`

Occurrences: 2

Context: ...nit__(config, *inputs, **kwargs)         del self.deepstack_merger_list      @property     def deepstack_merger_list(self...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `deepstack_visual_embeds`

Occurrences: 1

Context: ...       cache_position=cache_position,             deepstack_visual_embeds=visual_embeds_multiscale,             visual_pos_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `deepstack_visual_indexes`

Occurrences: 1

Context: ...      )                 for _ in range(len(config.deepstack_visual_indexes))             ]         )         super().__init_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `disable_talker`

Occurrences: 1

Context: ...from_config(self.config.code2wav_config)      def disable_talker(self):         if hasattr(self, "talker"):       ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...=self.config.num_code_groups - 1,                 do_sample=True,                 top_k=50,                 t...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ... std=std)             init.normal_(module.experts.down_proj, mean=0.0, std=std)             init.normal_(modu...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `downsample_hidden_size`

Occurrences: 9

Context: ...     conv_chunksize: Optional[int] = 500,         downsample_hidden_size: Optional[int] = 480,         **kwargs,     ):   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `ed_audio_start`

Occurrences: 6

Context: ...ns and remain_audios > 0:                         ed_audio_start = input_tokens.index(audio_start_token_id, st)   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `ed_vision_start`

Occurrences: 11

Context: ... 0                     ):                         ed_vision_start = input_tokens.index(vision_start_token_id, st)  ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ...it__(config)         self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=True)   class Qwen3OmniMoeA...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `embed_joint`

Occurrences: 4

Context: ...iscale, video_embeds_multiscale):                 embed_joint = img_embed.new_zeros(visual_pos_masks.sum(), img...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...        super().__init__(config)         del self.embed_tokens         self.layers = nn.ModuleList(             ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `enable_audio_output`

Occurrences: 5

Context: ...ion of the underlying code2wav sub-model.         enable_audio_output (`bool`, *optional*, defaults to `True`): Whether...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `enable_talker`

Occurrences: 4

Context: ...tput         if self.has_talker:             self.enable_talker()         self.post_init()      def enable_talker...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ...      encoder_layers: Optional[int] = 32,         encoder_attention_heads: Optional[int] = 20,         encoder_ffn_dim: Opt...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...oder_attention_heads: Optional[int] = 20,         encoder_ffn_dim: Optional[int] = 5120,         d_model: Optional[...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...evice).cumsum(-1, dtype=torch.int32)          for encoder_layer in self.layers:             layer_outputs = encod...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ...       num_mel_bins: Optional[int] = 128,         encoder_layers: Optional[int] = 32,         encoder_attention_he...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `end_index`

Occurrences: 3

Context: ... while start_index < codes.shape[-1]:             end_index = min(start_index + chunk_size, codes.shape[-1]) ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `eos_len`

Occurrences: 7

Context: ... ed_audio_start:                         bos_len, eos_len = 2, 2                     else:                 ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...new_tokens": thinker_max_new_tokens,             "eos_token_id": thinker_eos_token_id,         }          talker...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `extra_padding`

Occurrences: 2

Context: ...gth      def forward(self, hidden_state):         extra_padding = self._get_extra_padding_for_conv1d(hidden_state...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `feat_lengths`

Occurrences: 2

Context: ...    input_lengths_leave = input_lengths % 100     feat_lengths = (input_lengths_leave - 1) // 2 + 1     output_l...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `feature_attention_mask`

Occurrences: 15

Context: ...       input_features: torch.FloatTensor,         feature_attention_mask: Optional[torch.LongTensor] = None,         audio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeature from ...generation import Gen...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...udio is not None:             audio_inputs = self.feature_extractor(audio, **output_kwargs["audio_kwargs"])          ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `feature_lens`

Occurrences: 8

Context: ...rd(         self,         input_features,         feature_lens=None,         aftercnn_lens=None,     ):         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `feature_lens_after_cnn`

Occurrences: 2

Context: ...k_list, batch_first=True).transpose(1, 2)         feature_lens_after_cnn = _get_feat_extract_output_lengths(chunk_lengths)...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ... (1, assistant_text_hidden.shape[1]),             fill_value=self.config.tts_pad_token_id,             dtype=t...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `forward`

Occurrences: 18

Context: ... to 3072):             Dimensionality of the feed-forward (intermediate) layer in each transformer block.  ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `from`

Occurrences: 52

Context: ... (Audio, Image, Video)."""  import math import re from dataclasses import dataclass from typing import O...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...         causal_mask_mapping = {                 "full_attention": create_causal_mask(**mask_kwargs),             ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `functional`

Occurrences: 1

Context: ...t torch from torch import nn from torch.nn import functional as F  from ... import initialization as init from...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...oeBlock):             init.normal_(module.experts.gate_up_proj, mean=0.0, std=std)             init.normal_(modu...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `generate`

Occurrences: 5

Context: ...     # It may already have been prepared by e.g. `generate`         if not isinstance(causal_mask_mapping :=...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `generate_audio`

Occurrences: 3

Context: ...        # 1. Generate from thinker module         generate_audio = return_audio and self.has_talker         if gen...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `generation_step`

Occurrences: 13

Context: ...WithPast(MoeCausalLMOutputWithPast):     r"""     generation_step (`int`, *optional*):         Current generation s...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `generation_steps`

Occurrences: 11

Context: ...putWithPast(CausalLMOutputWithPast):     r"""     generation_steps (`int`, *optional*)         Current generation st...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `get_audio_features`

Occurrences: 2

Context: ... config.text_config.router_aux_loss_coef      def get_audio_features(         self,         input_features: torch.Floa...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `get_image_features`

Occurrences: 1

Context: ...     image_embeds, image_embeds_multiscale = self.get_image_features(pixel_values, image_grid_thw)             image_e...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `get_input_embeddings`

Occurrences: 12

Context: ...input embeddings             inputs_embeds = self.get_input_embeddings()(input_ids)          visual_embeds_multiscale = ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `get_llm_pos_ids_for_vision`

Occurrences: 6

Context: ...PreTrainedModelForConditionalGeneration):     def get_llm_pos_ids_for_vision(         self,         start_idx: int,         vi...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...,     Qwen3VLMoeVisionModel, )   logger = logging.get_logger(__name__)   def _get_feat_extract_output_lengths(...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...embeds.dtype)             _, _, audio_mask = self.get_placeholder_mask(input_ids, inputs_embeds=inputs_embeds)          ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `get_rope_index`

Occurrences: 5

Context: ..._list, dim=1)         return llm_pos_ids      def get_rope_index(         self,         input_ids: Optional[torch....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `get_text_config`

Occurrences: 3

Context: ...en_id         super().__init__(**kwargs)      def get_text_config(self, decoder=False) -> "PreTrainedConfig":      ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `get_video_features`

Occurrences: 1

Context: ...     video_embeds, video_embeds_multiscale = self.get_video_features(pixel_values_videos, video_grid_thw)             ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `grid_hs`

Occurrences: 10

Context: ...int,         t_index: list[torch.Tensor],         grid_hs: list[torch.Tensor],         grid_ws: list[torch....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `grid_t`

Occurrences: 6

Context: ...t + 1] == image_token_id:                         grid_t = image_grid_thw[image_idx][0]                   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `grid_ws`

Occurrences: 10

Context: ...or],         grid_hs: list[torch.Tensor],         grid_ws: list[torch.Tensor],     ):         llm_pos_ids_l...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `h_index`

Occurrences: 2

Context: ...grid_ws[vision_idx] // spatial_merge_size         h_index = torch.arange(llm_grid_h).view(1, -1, 1).expand(...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `has_talker`

Occurrences: 6

Context: ...._from_config(config.thinker_config)         self.has_talker = config.enable_audio_output         if self.has_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...  num_key_value_heads: Optional[int] = 8,         head_dim: Optional[int] = 128,         hidden_act: Optiona...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `hidden_act`

Occurrences: 11

Context: ...  num_key_value_heads: Optional[int] = 4,         hidden_act: Optional[str] = "silu",         max_position_emb...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `hidden_projection`

Occurrences: 2

Context: ... Qwen3OmniMoeTalkerResizeMLP(config)         self.hidden_projection = Qwen3OmniMoeTalkerResizeMLP(config)         sel...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `hidden_size`

Occurrences: 35

Context: ...        vocab_size: Optional[int] = 3584,         hidden_size: Optional[int] = 2048,         intermediate_size:...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `hidden_state`

Occurrences: 27

Context: ...ig.text_config.hidden_act]      def forward(self, hidden_state):         return self.linear_fc2(self.act_fn(self...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `hidden_states`

Occurrences: 90

Context: ...bed = padded_embed + positional_embedding         hidden_states = padded_embed[padded_mask_after_cnn]         cu_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `ideal_length`

Occurrences: 2

Context: ...el_size + self.padding) / self.stride + 1         ideal_length = (math.ceil(n_frames) - 1) * self.stride + (self...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...=rope_theta)         rope_config_validation(self, ignore_keys={"mrope_section", "interleaved", "mrope_interleav...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `im_end_token_id`

Occurrences: 3

Context: ...t=True,         im_start_token_id=151644,         im_end_token_id=151645,         tts_pad_token_id=151671,         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `im_start`

Occurrences: 1

Context: ...     raise AssertionError("Expect role id after <|im_start|> (assistant, user, system)")         talker_inpu...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `im_start_index`

Occurrences: 12

Context: ...se      def _get_talker_user_parts(         self, im_start_index, segment_end_index, multimodal_mask, thinker_hidd...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `im_start_indexes`

Occurrences: 6

Context: ...        ).to(input_ids.device)  # [1 t d]         im_start_indexes = torch.cat(             (                 torch....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `im_start_token_id`

Occurrences: 4

Context: ...g=None,         enable_audio_output=True,         im_start_token_id=151644,         im_end_token_id=151645,         t...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_embeds`

Occurrences: 5

Context: ...         if pixel_values is not None:             image_embeds, image_embeds_multiscale = self.get_image_feature...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_embeds_multiscale`

Occurrences: 3

Context: ...xel_values is not None:             image_embeds, image_embeds_multiscale = self.get_image_features(pixel_values, image_gri...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_features`

Occurrences: 1

Context: ...          input_ids, inputs_embeds=inputs_embeds, image_features=image_embeds             )             inputs_emb...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_grid_thw`

Occurrences: 22

Context: ...t_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         video...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_idx`

Occurrences: 5

Context: ...evice=input_ids.device,             )             image_idx, video_idx, audio_idx = 0, 0, 0             for i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_len`

Occurrences: 2

Context: ...                        )                         image_len = image_grid_thw[image_idx].prod() // (spatial_me...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_mask`

Occurrences: 12

Context: ...le = None         visual_pos_masks = None         image_mask, video_mask = None, None         # 2. Merge text ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_mask_joint`

Occurrences: 2

Context: ...  visual_embeds_multiscale_joint = ()             image_mask_joint = image_mask[visual_pos_masks]             video_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_nums`

Occurrences: 5

Context: ...ds = input_ids[attention_mask[i]]                 image_nums, video_nums, audio_nums = 0, 0, 0                ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_placeholder`

Occurrences: 2

Context: ...     sample = sample.replace(self.image_token, "<|image_placeholder|>" * image_seq_length, 1)                 elif sp...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...mm token length         merge_length_image = self.image_processor.merge_size**2         merge_length_video = self.v...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_seq_length`

Occurrences: 2

Context: ...al_token == self.image_token:                     image_seq_length = next(image_grid_thw).prod() // merge_length_ima...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_token`

Occurrences: 4

Context: ...re.escape(tok) for tok in [self.audio_token, self.image_token, self.video_token]]             pattern = "|".joi...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_token_id`

Occurrences: 14

Context: ...udio token id to encode the audio prompt.         image_token_id (`int`, *optional*, defaults to 151655):         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_token_index`

Occurrences: 1

Context: ...      del self.audio_token_index         del self.image_token_index         del self.video_token_index         del se...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...image_utils import ImageInput from ...masking_utils import cr...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `images_inputs`

Occurrences: 4

Context: ...r([])          if images is not None:             images_inputs = self.image_processor(images=images, **output_kw...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             image_grid_thw = iter(images_input...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `img_embed`

Occurrences: 4

Context: ...nt = video_mask[visual_pos_masks]             for img_embed, vid_embed in zip(image_embeds_multiscale, video_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ....Module):     def __init__(         self,         in_channels,         out_channels,         kernel_size,      ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `in_dim`

Occurrences: 3

Context: ...er_idx):         super().__init__(config)         in_dim = config.decoder_dim // 2**layer_idx         out_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          seconds...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `initialization`

Occurrences: 2

Context: ... torch.nn import functional as F  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `initializer_range`

Occurrences: 12

Context: ...  scale_embedding: Optional[int] = False,         initializer_range: Optional[int] = 0.02,         max_source_positio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `input_features`

Occurrences: 14

Context: ...chunksize      def forward(         self,         input_features,         feature_lens=None,         aftercnn_lens...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `input_ids`

Occurrences: 69

Context: ...ds      def get_rope_index(         self,         input_ids: Optional[torch.LongTensor] = None,         image...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...lp = Qwen3OmniMoeCode2WavMlp(config)         self.input_layernorm = Qwen3OmniMoeCode2WavRMSNorm(config.hidden_size,...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `input_lengths`

Occurrences: 3

Context: ...(__name__)   def _get_feat_extract_output_lengths(input_lengths):     """     Computes the output length of the c...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `input_lengths_leave`

Occurrences: 2

Context: ...e output length of the audio encoder     """      input_lengths_leave = input_lengths % 100     feat_lengths = (input_l...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...OmniMoeCode2Wav(Qwen3OmniMoePreTrainedModel):     input_modalities = "audio"      def __init__(self, config: Qwen3Om...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `input_tokens`

Occurrences: 10

Context: ...token_id).sum()                 )                 input_tokens = input_ids.tolist()                 llm_pos_ids_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 57

Context: ...n_ids=None,         past_key_values=None,         inputs_embeds=None,         rope_deltas=None,         labels=No...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `intermediate_size`

Occurrences: 12

Context: ...       hidden_size: Optional[int] = 2048,         intermediate_size: Optional[int] = 18944,         num_hidden_layers...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...wargs_for_generation(self, outputs, model_kwargs, is_encoder_decoder=False, num_new_tokens=1):         model_kwargs = ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `k_norm`

Occurrences: 1

Context: ...         self.q_norm = nn.Identity()         self.k_norm = nn.Identity()         self.sliding_window = con...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `kernel_size`

Occurrences: 13

Context: ...       in_channels,         out_channels,         kernel_size,         dilation=1,         stride=1,         gr...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `key_sequence_length`

Occurrences: 1

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.             outpu...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...oj2(hidden_states)         return BaseModelOutput(last_hidden_state=hidden_states)   class Qwen3OmniMoeVisionAttentio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `last_id_hidden`

Occurrences: 6

Context: ...d_embed = kwargs.get("tts_pad_embed")             last_id_hidden = self.get_input_embeddings()(input_ids)         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `last_residual_hidden`

Occurrences: 2

Context: ...n predictor_result.hidden_states[1:]]             last_residual_hidden = self.code_predictor.get_input_embeddings()[-1](...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `layer_idx`

Occurrences: 28

Context: ...wen3MoeAttention):     def __init__(self, config, layer_idx):         super().__init__(config, layer_idx)    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...    for encoder_layer in self.layers:             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `layer_scale_initial_scale`

Occurrences: 4

Context: ...pports `"silu"`, `"relu"`, `"gelu"`, etc.         layer_scale_initial_scale (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `layer_types`

Occurrences: 3

Context: ...    sliding_window: Optional[int] = None,         layer_types: Optional[list[str]] = None,         attention_dr...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `left_context_size`

Occurrences: 4

Context: ...  def chunked_decode(self, codes, chunk_size=300, left_context_size=25):         wavs = []         start_index = 0   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `left_pad`

Occurrences: 3

Context: ...          pad = kernel_size - stride         self.left_pad = math.ceil(pad)         self.right_pad = pad = s...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `llm_grid_h`

Occurrences: 4

Context: ...or],     ):         llm_pos_ids_list = []         llm_grid_h = grid_hs[vision_idx] // spatial_merge_size      ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `llm_grid_w`

Occurrences: 4

Context: ...grid_hs[vision_idx] // spatial_merge_size         llm_grid_w = grid_ws[vision_idx] // spatial_merge_size      ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `llm_pos_ids`

Occurrences: 8

Context: ...ids_list.append(_llm_pos_ids + start_idx)         llm_pos_ids = torch.cat(llm_pos_ids_list, dim=1)         retu...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `llm_pos_ids_list`

Occurrences: 22

Context: ...      grid_ws: list[torch.Tensor],     ):         llm_pos_ids_list = []         llm_grid_h = grid_hs[vision_idx] // ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `llm_positions`

Occurrences: 3

Context: ...w(1, -1).expand(3, -1) + st_idx)                  llm_positions = torch.cat([item.float() for item in llm_pos_ids...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ... hidden_states = outputs[0]         logits = self.lm_head(hidden_states)          loss = None         if la...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `ln_post`

Occurrences: 1

Context: ... = layer_outputs[0]          hidden_states = self.ln_post(hidden_states)         hidden_states = self.proj1...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `ln_q`

Occurrences: 2

Context: ...tshuffle_norm = use_postshuffle_norm         self.ln_q = nn.LayerNorm(self.hidden_size if use_postshuffl...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 3

Context: ...ePreTrainedModel,     Qwen3MoeSparseMoeBlock,     load_balancing_loss_func, ) from ..qwen3_vl_moe.configuration_qwen3_vl_moe...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ... "shortest_edge": 128 * 32 * 32,                 "longest_edge": 768 * 32 * 32,             },         },       ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `loss_function`

Occurrences: 3

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `make_batched_videos`

Occurrences: 2

Context: ...del_inputs from ...video_utils import VideoInput, make_batched_videos from ..mimi.modeling_mimi import MimiLayerScale f...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `mask_kwargs`

Occurrences: 2

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...k.float().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             position_ids ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `masked_scatter`

Occurrences: 3

Context: ...embeds)             inputs_embeds = inputs_embeds.masked_scatter(audio_mask, audio_features)          if pixel_val...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...xin from ...image_utils import ImageInput from ...masking_utils import create_causal_mask from ...modeling_layers...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `math`

Occurrences: 3

Context: ...Qwen3Omni model (Audio, Image, Video)."""  import math import re from dataclasses import dataclass from ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ..._hidden, last_id_hidden), dim=1),                 max_new_tokens=self.config.num_code_groups - 1,                 ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 11

Context: ...      hidden_act: Optional[str] = "silu",         max_position_embeddings: Optional[int] = 32768,         initializer_range...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `max_position_ids`

Occurrences: 2

Context: ...(3, -1, -1).to(attention_mask.device)             max_position_ids = position_ids.max(0, keepdim=False)[0].max(-1, k...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `max_source_positions`

Occurrences: 2

Context: ... initializer_range: Optional[int] = 0.02,         max_source_positions: Optional[int] = 1500,         n_window: Optional...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `max_window_layers`

Occurrences: 1

Context: ...     del self.use_sliding_window         del self.max_window_layers         self.sliding_window = sliding_window     ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `merge_length_image`

Occurrences: 2

Context: ...,     ):         # Extend mm token length         merge_length_image = self.image_processor.merge_size**2         merg...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `merge_length_video`

Occurrences: 2

Context: ...mage = self.image_processor.merge_size**2         merge_length_video = self.video_processor.merge_size**2          pro...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `merge_size`

Occurrences: 4

Context: ...        merge_length_image = self.image_processor.merge_size**2         merge_length_video = self.video_proces...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `merger_list`

Occurrences: 2

Context: ...__(self, config, *inputs, **kwargs):         self.merger_list = nn.ModuleList(             [                 Qw...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `mid_residual_hiddens`

Occurrences: 2

Context: ...ences.to(input_ids.device)), dim=-1)              mid_residual_hiddens = [hid[0].to(last_id_hidden.device) for hid in pr...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `min_ed`

Occurrences: 7

Context: ...start = len(input_tokens) + 1                     min_ed = min(ed_vision_start, ed_audio_start)           ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `mlp_layer_scale`

Occurrences: 2

Context: ...en3OmniMoeCode2WavLayerScale(config)         self.mlp_layer_scale = Qwen3OmniMoeCode2WavLayerScale(config)         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `mlp_only_layers`

Occurrences: 4

Context: ...r_aux_loss_coef: Optional[float] = 0.001,         mlp_only_layers: Optional[list[int]] = None,         **kwargs,   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `mm_hidden`

Occurrences: 2

Context: ...ndex:segment_end_index][user_mm_mask]             mm_hidden = self.talker.hidden_projection(user_thinker_hidd...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `model_kwargs`

Occurrences: 11

Context: ...update_model_kwargs_for_generation(self, outputs, model_kwargs, is_encoder_decoder=False, num_new_tokens=1):    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "qwen3_omni_moe_thinker"     # Override parent'...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `modeling_mimi`

Occurrences: 1

Context: ...mport VideoInput, make_batched_videos from ..mimi.modeling_mimi import MimiLayerScale from ..qwen2_5_omni.configu...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...utWithPast,     MoeModelOutputWithPast, ) from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 4

Context: ...  decoder_sparse_step: Optional[int] = 1,         moe_intermediate_size: Optional[int] = 768,         num_experts_per_tok...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `mrope_interleaved`

Occurrences: 1

Context: ...lf, ignore_keys={"mrope_section", "interleaved", "mrope_interleaved"})   class Qwen3OmniMoeThinkerConfig(Qwen2_5OmniT...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `mrope_position_deltas`

Occurrences: 8

Context: ...e `(3, batch_size, sequence_length)`)             mrope_position_deltas (`torch.Tensor` of shape `(batch_size)`)         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section", "interleaved", "mrope_interleaved"})   class Qw...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `multimodal_mask`

Occurrences: 4

Context: ...         self, im_start_index, segment_end_index, multimodal_mask, thinker_hidden, thinker_embed     ):         use...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `multimodal_nums`

Occurrences: 2

Context: ...mage_nums, video_nums, audio_nums                 multimodal_nums = (                     image_nums + audio_nums i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `n_frames`

Occurrences: 2

Context: ...:         length = hidden_state.shape[-1]         n_frames = (length - self.kernel_size + self.padding) / se...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `n_starts`

Occurrences: 1

Context: ...       ),             dim=-1,         )  # Shape [n_starts + 1]; Take batch 0 since batched inference is not...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `n_window`

Occurrences: 7

Context: ...x_source_positions: Optional[int] = 1500,         n_window: Optional[int] = 100,         output_dim: Optiona...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `n_window_infer`

Occurrences: 6

Context: ...        output_dim: Optional[int] = 3584,         n_window_infer: Optional[int] = 400,         conv_chunksize: Opt...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...tiscale):                 embed_joint = img_embed.new_zeros(visual_pos_masks.sum(), img_embed.shape[-1])     ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...OmniPreTrainedModel, PreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         Pr...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 4

Context: ...        num_experts: Optional[int] = 128,         norm_topk_prob: Optional[bool] = True,         output_router_log...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...   num_hidden_layers: Optional[int] = 28,         num_attention_heads: Optional[int] = 28,         num_key_value_heads:...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_audios`

Occurrences: 3

Context: ...     audio_seqlens (`torch.LongTensor` of shape `(num_audios)`, *optional*):                 The length of fea...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_code_groups`

Occurrences: 12

Context: ...    attention_dropout: Optional[int] = 0,         num_code_groups: Optional[int] = 32,         **kwargs,     ):    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_experts`

Occurrences: 10

Context: ...  num_experts_per_tok: Optional[int] = 8,         num_experts: Optional[int] = 128,         norm_topk_prob: Opt...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 10

Context: ...e_intermediate_size: Optional[int] = 768,         num_experts_per_tok: Optional[int] = 8,         num_experts: Optional...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 16

Context: ...intermediate_size: Optional[int] = 18944,         num_hidden_layers: Optional[int] = 28,         num_attention_heads:...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_images`

Occurrences: 2

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 10

Context: ... num_attention_heads: Optional[int] = 28,         num_key_value_heads: Optional[int] = 4,         hidden_act: Optional[...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_mel_bins`

Occurrences: 3

Context: ...rConfig):     def __init__(         self,         num_mel_bins: Optional[int] = 128,         encoder_layers: Opt...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_new_tokens`

Occurrences: 4

Context: ... outputs, model_kwargs, is_encoder_decoder=False, num_new_tokens=1):         model_kwargs = super()._update_model_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_quantizers`

Occurrences: 8

Context: ...mer blocks in the autoregressive decoder.         num_quantizers (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `num_videos`

Occurrences: 4

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `out_channels`

Occurrences: 4

Context: ...nit__(         self,         in_channels,         out_channels,         kernel_size,         dilation=1,        ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `out_dim`

Occurrences: 3

Context: ..._dim = config.decoder_dim // 2**layer_idx         out_dim = config.decoder_dim // 2 ** (layer_idx + 1)     ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `out_hidden_size`

Occurrences: 1

Context: ...               nn.Linear(self.hidden_size, config.out_hidden_size),             ]         )      def forward(self, ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...ength)` if default attention is used.             output_attentions (`bool`, *optional*):                 Whether or ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `output_dim`

Occurrences: 6

Context: ...0,         n_window: Optional[int] = 100,         output_dim: Optional[int] = 3584,         n_window_infer: Op...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ..._k=50,                 top_p=0.8,                 output_hidden_states=True,                 return_dict_in_generate=Tru...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `output_kwargs`

Occurrences: 9

Context: ...cify either a `text` input to process.")          output_kwargs = self._merge_kwargs(             Qwen3OmniMoePro...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ..._lengths = (input_lengths_leave - 1) // 2 + 1     output_lengths = ((feat_lengths - 1) // 2 + 1 - 1) // 2 + 1 + (i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...Mixin):     config_class = Qwen3OmniMoeConfig     output_modalities = ["text", "audio"]      def __init__(self, confi...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `output_router_logits`

Occurrences: 16

Context: ...   norm_topk_prob: Optional[bool] = True,         output_router_logits: Optional[bool] = False,         router_aux_loss_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `pad_sequence`

Occurrences: 2

Context: ...t(), dim=0)         padded_feature = nn.utils.rnn.pad_sequence(chunk_list, batch_first=True).transpose(1, 2)    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `padded_embed`

Occurrences: 15

Context: ...re.split(self.conv_chunksize, dim=0):             padded_embed = F.gelu(self.conv2d1(chunk))             padded_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `padded_embeds`

Occurrences: 3

Context: ... to chunk to avoid OOM during convolution         padded_embeds = []         for chunk in padded_feature.split(se...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `padded_feature`

Occurrences: 5

Context: ...es.T.split(chunk_lengths.tolist(), dim=0)         padded_feature = nn.utils.rnn.pad_sequence(chunk_list, batch_fir...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `padded_mask_after_cnn`

Occurrences: 3

Context: ...eat_extract_output_lengths(chunk_lengths)         padded_mask_after_cnn = nn.utils.rnn.pad_sequence(             [torch.o...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...fig)         del self.vocab_size         del self.padding_idx         del self.embed_tokens         self.window...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...gs": {             "padding": False,             "padding_side": "left",         },         "videos_kwargs": {  ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `past_hidden`

Occurrences: 2

Context: ...lf.get_input_embeddings()(input_ids)              past_hidden = hidden_states[0][-1][:, -1:].to(last_id_hidden....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `past_key_values`

Occurrences: 36

Context: ..._lengths=None,         position_ids=None,         past_key_values=None,         inputs_embeds=None,         rope_de...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...ut_ids=None,         input_features=None,         pixel_values=None,         pixel_values_videos=None,         i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `pixel_values_videos`

Occurrences: 3

Context: ...features=None,         pixel_values=None,         pixel_values_videos=None,         image_grid_thw=None,         video_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `placeholder_string`

Occurrences: 7

Context: ..., audio_data_index = 0, 0                         placeholder_string = self.vision_bos_token + self.audio_bos_token   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...ds          hidden_states = inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids)   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `position_id_per_seconds`

Occurrences: 19

Context: ...ideo token id to encode the video prompt.         position_id_per_seconds (`int`, *optional*, defaults to 25):             ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `position_ids`

Occurrences: 61

Context: ... T], here T is for text.                 temporal position_ids: [0, 1, 2, 3, 4]                 height position_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `positional_embedding`

Occurrences: 4

Context: ...3, 1, 2).contiguous().view(b, t, c * f))          positional_embedding = (             self.positional_embedding.positio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...ig.hidden_size, config.rms_norm_eps)         self.post_attention_layernorm = Qwen3OmniMoeCode2WavRMSNorm(config.hidden_size,...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...lf.decoder = nn.ModuleList(decoder)          self.post_init()      def forward(self, codes):         if codes...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `pre_transformer`

Occurrences: 2

Context: ...le_rates + config.upsampling_ratios)         self.pre_transformer = Qwen3OmniMoeCode2WavTransformerModel._from_conf...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `predictor_result`

Occurrences: 4

Context: ...ce)  # hidden, last layer, last token             predictor_result = self.code_predictor.generate(                 i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...eration_step         return model_kwargs      def prepare_inputs_for_generation(         self, input_ids, past_key_values=None, a...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `processed_text`

Occurrences: 3

Context: ...deo = self.video_processor.merge_size**2          processed_text = []         for sample in text:             posi...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import ProcessorMixin, Unpack from ...tokenizatio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `q_norm`

Occurrences: 1

Context: ... super().__init__(config, layer_idx)         self.q_norm = nn.Identity()         self.k_norm = nn.Identity...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ....num_quantizers, config.hidden_size)         self.register_buffer(             "code_offset", torch.arange(config.n...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `remain_audios`

Occurrences: 4

Context: ...= 0                 remain_images, remain_videos, remain_audios = image_nums, video_nums, audio_nums             ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `remain_images`

Occurrences: 3

Context: ... list = []                 st = 0                 remain_images, remain_videos, remain_audios = image_nums, video...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `remain_videos`

Occurrences: 4

Context: ...            st = 0                 remain_images, remain_videos, remain_audios = image_nums, video_nums, audio_nu...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ...alker_config.codec_eos_token_id,                 "repetition_penalty": talker_repetition_penalty,                 "sup...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `replace_multimodal_special_tokens`

Occurrences: 2

Context: ...or(Qwen2_5OmniProcessor, ProcessorMixin):     def replace_multimodal_special_tokens(         self,         text,         audio_length...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `residual_codes`

Occurrences: 7

Context: ...logits=None,         cache_position=None,         residual_codes=None,         trailing_text_hidden=None,         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...ue,             "truncation": False,             "return_attention_mask": True,         },     }   class Qwen3OmniMoeProc...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `return_audio`

Occurrences: 6

Context: ...        use_audio_in_video: bool = False,         return_audio: Optional[bool] = None,         thinker_max_new_t...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `return_dict_in_generate`

Occurrences: 3

Context: ...       output_hidden_states=True,                 return_dict_in_generate=True,             )             residual_codes = ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...udio_inputs},             tensor_type=kwargs.get("return_tensors"),         )      def apply_chat_template(self, c...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `right_pad`

Occurrences: 2

Context: ...      self.left_pad = math.ceil(pad)         self.right_pad = pad = self.left_pad      def forward(self, hidd...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 12

Context: ...nitializer_range: Optional[float] = 0.02,         rms_norm_eps: Optional[float] = 1e-6,         use_cache: Optio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `role_token`

Occurrences: 5

Context: ...t_end_index = im_start_indexes[i + 1]             role_token = input_ids[0][im_start_index + 1]             # ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `rope_config_validation`

Occurrences: 3

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `rope_deltas`

Occurrences: 20

Context: ...usalLMOutputWithPast):     r"""     Args:         rope_deltas (`torch.LongTensor` of shape `(batch_size, )`, *o...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `rope_parameters`

Occurrences: 11

Context: ..._word_embeddings: Optional[bool] = False,         rope_parameters: Optional[RopeParameters | dict[str, RopeParamete...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...ropout = attention_dropout          # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `rope_theta`

Occurrences: 9

Context: ... of rotary position embeddings parameters         rope_theta = kwargs.get("rope_theta", 1000000.0)         sta...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `rotary_emb`

Occurrences: 3

Context: ...config.num_hidden_layers)]         )         self.rotary_emb = Qwen3OmniMoeThinkerTextRotaryEmbedding(config) ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 10

Context: ...ut_router_logits: Optional[bool] = False,         router_aux_loss_coef: Optional[float] = 0.001,         mlp_only_layers...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `router_logits`

Occurrences: 6

Context: ...ions": Qwen3OmniMoeThinkerTextAttention,         "router_logits": OutputRecorder(Qwen3OmniMoeThinkerTextSparseMoe...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...        },         "audio_kwargs": {             "sampling_rate": 16000,             "padding": True,            ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `scale_embedding`

Occurrences: 2

Context: ...   activation_dropout: Optional[int] = 0,         scale_embedding: Optional[int] = False,         initializer_range...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `second_per_grids`

Occurrences: 6

Context: ...qlens: Optional[torch.LongTensor] = None,         second_per_grids: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `seconds_per_chunk`

Occurrences: 7

Context: ...             **kwargs,         )         del self.seconds_per_chunk         del self.audio_token_index         del se...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `segment_end_index`

Occurrences: 11

Context: ..._talker_user_parts(         self, im_start_index, segment_end_index, multimodal_mask, thinker_hidden, thinker_embed  ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ... super().__init__(config, layer_idx)         self.self_attn = Qwen3OmniMoeThinkerTextAttention(config, layer_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `self_attn_layer_scale`

Occurrences: 2

Context: ...ig.hidden_size, config.rms_norm_eps)         self.self_attn_layer_scale = Qwen3OmniMoeCode2WavLayerScale(config)         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...tas             else:                 batch_size, seq_length = input_ids.shape                 delta = cache_p...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of input sequence tok...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `shared_kwargs`

Occurrences: 3

Context: ...          return_audio = self.has_talker          shared_kwargs = {"use_audio_in_video": use_audio_in_video}     ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...o": False,             "size": {                 "shortest_edge": 128 * 32 * 32,                 "longest_edge": ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...be sliding attention         """         return ["sliding_attention"] * self.num_hidden_layers   class Qwen3OmniMoeCo...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `sliding_window`

Occurrences: 20

Context: ...  attention_bias: Optional[bool] = False,         sliding_window: Optional[int] = None,         attention_dropout:...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `spatial_merge_size`

Occurrences: 16

Context: ... start_idx: int,         vision_idx: int,         spatial_merge_size: int,         t_index: list[torch.Tensor],       ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `speaker_id`

Occurrences: 10

Context: ...n audio generation segment in the output.         speaker_id (`dict`, *optional*):             Speaker name to...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `special_token`

Occurrences: 4

Context: ...ions.sort(key=lambda x: x[0])              for _, special_token in positions:                 if special_token ==...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...e in text:             positions = []             special_tokens = [re.escape(tok) for tok in [self.audio_token, s...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `st_idx`

Occurrences: 14

Context: ... _ in range(multimodal_nums):                     st_idx = llm_pos_ids_list[-1].max() + 1 if len(llm_pos_i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `standardize_rope_params`

Occurrences: 3

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `start_idx`

Occurrences: 4

Context: ...get_llm_pos_ids_for_vision(         self,         start_idx: int,         vision_idx: int,         spatial_me...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `start_index`

Occurrences: 7

Context: ... left_context_size=25):         wavs = []         start_index = 0         while start_index < codes.shape[-1]: ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `sub_configs`

Occurrences: 2

Context: ...cess code predictor configuration     ```"""      sub_configs = {         "code_predictor_config": Qwen3OmniMoe...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `suppress_tokens`

Occurrences: 1

Context: ...lty": talker_repetition_penalty,                 "suppress_tokens": talker_supppressed_tokens,                 "out...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `system_token_id`

Occurrences: 4

Context: ...=151672,         tts_eos_token_id=151673,         system_token_id=8948,         user_token_id=872,         assistan...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `t_index`

Occurrences: 14

Context: ...dx: int,         spatial_merge_size: int,         t_index: list[torch.Tensor],         grid_hs: list[torch....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tail_chunk_index`

Occurrences: 2

Context: ...    device=feature_lens.device,         )         tail_chunk_index = F.pad(chunk_num, (1, 0), value=-1).cumsum(0)[1:...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_assistant_embeds`

Occurrences: 2

Context: ...d i == len(im_start_indexes) - 2:                 talker_assistant_embeds, talker_assistant_ids, trailing_text_hidden = sel...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_assistant_ids`

Occurrences: 2

Context: ...es) - 2:                 talker_assistant_embeds, talker_assistant_ids, trailing_text_hidden = self._get_talker_assistan...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_codes`

Occurrences: 2

Context: ...nd             **talker_kwargs,         )         talker_codes = (             torch.stack([hid[-1] for hid in t...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_config`

Occurrences: 22

Context: ...tion of the underlying thinker sub-model.         talker_config (`dict`, *optional*): Configuration of the underl...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_do_sample`

Occurrences: 2

Context: ...       talker_max_new_tokens: int = 4096,         talker_do_sample: bool = True,         talker_top_k: int = 50,    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_input_embed`

Occurrences: 2

Context: ... <|im_start|> (assistant, user, system)")         talker_input_embed = torch.cat([embed.to(input_ids.device) for embed...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_input_embeds`

Occurrences: 4

Context: ...chunk(3, dim=1)         )  # 3 * [1 1 d]          talker_input_embeds = []  # [1 t d]         talker_input_ids = []    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_input_id`

Occurrences: 2

Context: ...for embed in talker_input_embeds], dim=1)         talker_input_id = torch.cat([embed.to(input_ids.device) for embed...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_input_ids`

Occurrences: 8

Context: ...embed=None,         generation_step=None,         talker_input_ids=None,         **kwargs,     ):         r"""      ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_kwargs`

Occurrences: 7

Context: ...ken_id": thinker_eos_token_id,         }          talker_kwargs = {}         token2wav_kwargs = {}         if ret...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_max_new_tokens`

Occurrences: 2

Context: ...      thinker_eos_token_id: int = 151645,         talker_max_new_tokens: int = 4096,         talker_do_sample: bool = Tru...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_repetition_penalty`

Occurrences: 2

Context: ...         talker_temperature: float = 0.9,         talker_repetition_penalty: float = 1.05,         **kwargs,     ):         i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_result`

Occurrences: 2

Context: ...e) for embed in talker_input_ids], dim=1)         talker_result = self.talker.generate(             inputs_embeds...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_special_tokens`

Occurrences: 2

Context: ...o(input_ids.device)  # [1 t] # fmt: skip          talker_special_tokens = torch.tensor(             [[self.config.tts_bos...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_supppressed_tokens`

Occurrences: 2

Context: ...batched inference with audio output")             talker_supppressed_tokens = [                 i                 for i in ra...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_temperature`

Occurrences: 2

Context: ... = 50,         talker_top_p: float = 1.0,         talker_temperature: float = 0.9,         talker_repetition_penalty: ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_top_k`

Occurrences: 2

Context: ...6,         talker_do_sample: bool = True,         talker_top_k: int = 50,         talker_top_p: float = 1.0,    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_top_p`

Occurrences: 2

Context: ...l = True,         talker_top_k: int = 50,         talker_top_p: float = 1.0,         talker_temperature: float =...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_user_part`

Occurrences: 2

Context: ...ken == self.config.user_token_id:                 talker_user_part = self._get_talker_user_parts(                   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `talker_wavs`

Occurrences: 2

Context: ...      .to(self.code2wav.device)         )         talker_wavs = self.code2wav.chunked_decode(talker_codes, chun...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `temporal_patch_size`

Occurrences: 3

Context: ...defines the temporal granularity.                 temporal_patch_size: The number of frames that compose one temporal p...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ts, **videos_inputs, **audio_inputs},             tensor_type=kwargs.get("return_tensors"),         )      def ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `text_config`

Occurrences: 35

Context: ...config dictionary of the vision backbone.         text_config (`dict`, *optional*):             The config dict...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...5OmniProcessorKwargs):     _defaults = {         "text_kwargs": {             "padding": False,             "pa...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `text_len`

Occurrences: 10

Context: ...ision_start, ed_audio_start)                      text_len = min_ed - st                     if text_len != ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `text_projection`

Occurrences: 4

Context: ...del._from_config(config.text_config)         self.text_projection = Qwen3OmniMoeTalkerResizeMLP(config)         sel...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `texts_inputs`

Occurrences: 2

Context: ...s_per_chunk=seconds_per_chunk,         )          texts_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `thinker`

Occurrences: 12

Context: ...will yield a similar configuration to that of the thinker component of the Qwen3-Omni     architecture.    ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `thinker_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         thinker_config (`dict`, *optional*): Configuration of the underl...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `thinker_embed`

Occurrences: 7

Context: ...gment_end_index, multimodal_mask, thinker_hidden, thinker_embed     ):         user_talker_part = torch.empty(   ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `thinker_eos_token_id`

Occurrences: 2

Context: ...      thinker_max_new_tokens: int = 1024,         thinker_eos_token_id: int = 151645,         talker_max_new_tokens: int...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `thinker_hidden`

Occurrences: 7

Context: ..._start_index, segment_end_index, multimodal_mask, thinker_hidden, thinker_embed     ):         user_talker_part = ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `thinker_hidden_size`

Occurrences: 6

Context: ...ding to multi-codebook VQ representation.         thinker_hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `thinker_kwargs`

Occurrences: 9

Context: ..."use_audio_in_video": use_audio_in_video}         thinker_kwargs = {             "max_new_tokens": thinker_max_new...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `thinker_max_new_tokens`

Occurrences: 2

Context: ...     return_audio: Optional[bool] = None,         thinker_max_new_tokens: int = 1024,         thinker_eos_token_id: int = ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `thinker_result`

Occurrences: 10

Context: ...kwargs["return_dict_in_generate"] = True          thinker_result = self.thinker.generate(input_ids=input_ids, **th...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...        use_cache: Optional[bool] = True,         tie_word_embeddings: Optional[bool] = False,         rope_parameters:...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...ssing_utils import ProcessorMixin, Unpack from ...tokenization_utils_base import TextInput from ...utils import auto_docstr...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...         Qwen3OmniMoeProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tokens_per_second`

Occurrences: 2

Context: ...e frame is processed each second.                 tokens_per_second: This is a crucial parameter. It dictates how man...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `top_k`

Occurrences: 2

Context: ...,                 do_sample=True,                 top_k=50,                 top_p=0.8,                 ou...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `top_p`

Occurrences: 2

Context: ...e=True,                 top_k=50,                 top_p=0.8,                 output_hidden_states=True,  ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `torch`

Occurrences: 134

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import functio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn import functional as F  from ... import initializ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `total_input_ids`

Occurrences: 2

Context: ... None or video_grid_thw is not None):             total_input_ids = input_ids             if attention_mask is not ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `total_upsample`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.total_upsample = np.prod(config.upsample_rates + config.upsampli...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `trailing_text_hidden`

Occurrences: 13

Context: ...    Current generation step, used to track which `trailing_text_hidden` should be used.     """      generation_step: Op...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...trices.      Example:      ```python     >>> from transformers import Qwen3OmniMoeThinkerModel, Qwen3OmniMoeThin...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tts_bos_embed`

Occurrences: 4

Context: ..._index, speaker_id, thinker_embed, tts_pad_embed, tts_bos_embed, tts_eos_embed     ):         assistant_hidden = ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tts_bos_token_id`

Occurrences: 4

Context: ...=151645,         tts_pad_token_id=151671,         tts_bos_token_id=151672,         tts_eos_token_id=151673,         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tts_eos_embed`

Occurrences: 4

Context: ..._id, thinker_embed, tts_pad_embed, tts_bos_embed, tts_eos_embed     ):         assistant_hidden = self.talker.tex...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tts_eos_token_id`

Occurrences: 4

Context: ...=151671,         tts_bos_token_id=151672,         tts_eos_token_id=151673,         system_token_id=8948,         use...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tts_pad_embed`

Occurrences: 15

Context: ...=None,         trailing_text_hidden=None,         tts_pad_embed=None,         generation_step=None,         talke...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `tts_pad_token_id`

Occurrences: 6

Context: ...d=151644,         im_end_token_id=151645,         tts_pad_token_id=151671,         tts_bos_token_id=151672,         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import re from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `upsample_rate`

Occurrences: 3

Context: ...onfig.decoder_dim // 2 ** (layer_idx + 1)         upsample_rate = config.upsample_rates[layer_idx]          block...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `upsample_rates`

Occurrences: 8

Context: ...er for fine-grained audio reconstruction.         upsample_rates (`Tuple[int]`, *optional*, defaults to `(8, 5, 4,...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `upsampling_ratios`

Occurrences: 6

Context: ...ed in the final waveform synthesis stage.         upsampling_ratios (`Tuple[int]`, *optional*, defaults to `(2, 2)`):...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `use_audio_in_video`

Occurrences: 21

Context: ...tion_mask: Optional[torch.Tensor] = None,         use_audio_in_video: bool = False,         audio_seqlens: Optional[to...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `use_cache`

Occurrences: 26

Context: ...    rms_norm_eps: Optional[float] = 1e-6,         use_cache: Optional[bool] = True,         tie_word_embeddin...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `use_postshuffle_norm`

Occurrences: 6

Context: ...__(self, config: Qwen3OmniMoeVisionEncoderConfig, use_postshuffle_norm=False) -> None:         super().__init__()       ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `use_sliding_window`

Occurrences: 3

Context: ...             **kwargs,         )         del self.use_sliding_window         self.sliding_window = sliding_window     ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `user_mm_mask`

Occurrences: 6

Context: ...      dtype=self.talker.dtype,         )          user_mm_mask = multimodal_mask[:, im_start_index:segment_end_i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `user_talker_part`

Occurrences: 4

Context: ...ask, thinker_hidden, thinker_embed     ):         user_talker_part = torch.empty(             (1, segment_end_index ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `user_text_hidden`

Occurrences: 2

Context: ...t_index:segment_end_index][~user_mm_mask]         user_text_hidden = self.talker.text_projection(user_thinker_embed)...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `user_thinker_embed`

Occurrences: 2

Context: ...ser_talker_part[user_mm_mask] = mm_hidden         user_thinker_embed = thinker_embed[:, im_start_index:segment_end_ind...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `user_thinker_hidden_mm`

Occurrences: 2

Context: ...exists         if user_mm_mask.any():             user_thinker_hidden_mm = thinker_hidden[:, im_start_index:segment_end_in...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `user_token_id`

Occurrences: 7

Context: ...tart token id to encode the audio prompt.         user_token_id (`int`, *optional*, defaults to 872):            ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `vid_embed`

Occurrences: 2

Context: ...mask[visual_pos_masks]             for img_embed, vid_embed in zip(image_embeds_multiscale, video_embeds_mult...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_data_index`

Occurrences: 14

Context: ...                        )                         video_data_index, audio_data_index = 0, 0                         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_embeds`

Occurrences: 5

Context: ...  if pixel_values_videos is not None:             video_embeds, video_embeds_multiscale = self.get_video_feature...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_embeds_multiscale`

Occurrences: 3

Context: ...ues_videos is not None:             video_embeds, video_embeds_multiscale = self.get_video_features(pixel_values_videos, vi...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_features`

Occurrences: 1

Context: ...          input_ids, inputs_embeds=inputs_embeds, video_features=video_embeds             )             inputs_emb...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_grid_thw`

Occurrences: 27

Context: ...d_thw: Optional[torch.LongTensor] = None,         video_grid_thw: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_idx`

Occurrences: 11

Context: ..._ids.device,             )             image_idx, video_idx, audio_idx = 0, 0, 0             for i, input_ids...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_len`

Occurrences: 4

Context: ...                        )                         video_len = video_grid_thw[video_idx].prod() // (spatial_me...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_llm_pos_ids`

Occurrences: 7

Context: ...                ).float()                         video_llm_pos_ids = self.get_llm_pos_ids_for_vision(               ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_mask`

Occurrences: 12

Context: ...      visual_pos_masks = None         image_mask, video_mask = None, None         # 2. Merge text , audios , i...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_mask_joint`

Occurrences: 2

Context: ..._joint = image_mask[visual_pos_masks]             video_mask_joint = video_mask[visual_pos_masks]             for im...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_nums`

Occurrences: 4

Context: ...ds[attention_mask[i]]                 image_nums, video_nums, audio_nums = 0, 0, 0                 vision_star...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_placeholder`

Occurrences: 4

Context: ...     sample = sample.replace(self.video_token, "<|video_placeholder|>" * video_seq_length, 1)                     els...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_processor`

Occurrences: 5

Context: ...r.merge_size**2         merge_length_video = self.video_processor.merge_size**2          processed_text = []       ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_second_per_grid`

Occurrences: 14

Context: ..._video=None,         cache_position=None,         video_second_per_grid=None,         **kwargs,     ) -> Union[tuple, Qwe...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_seq_length`

Occurrences: 2

Context: ...f not use_audio_in_video:                         video_seq_length = next(video_grid_thw).prod() // merge_length_vid...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_token`

Occurrences: 5

Context: ... tok in [self.audio_token, self.image_token, self.video_token]]             pattern = "|".join(special_tokens) ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_token_id`

Occurrences: 14

Context: ...mage token id to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 151656):         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_token_index`

Occurrences: 1

Context: ...      del self.image_token_index         del self.video_token_index         del self.audio_end_token_id         self....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_token_indices`

Occurrences: 10

Context: ...ideo_processor.merge_size                         video_token_indices = np.arange(curr_video_grid_thw[0]).reshape(-1, 1...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...r, TransformersKwargs, check_model_inputs from ...video_utils import VideoInput, make_batched_videos from ..mim...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `videos_inputs`

Occurrences: 6

Context: ... videos = make_batched_videos(videos)             videos_inputs = self.video_processor(videos=videos, **output_kw...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `videos_kwargs`

Occurrences: 6

Context: ...      "padding_side": "left",         },         "videos_kwargs": {             "seconds_per_chunk": 2.0,        ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `vision_bos_token`

Occurrences: 2

Context: ...                        placeholder_string = self.vision_bos_token + self.audio_bos_token                         wh...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ... config dictionary of the audio backbone.         vision_config (`dict`, *optional*):             The config dict...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `vision_eos_token`

Occurrences: 2

Context: ...placeholder_string += self.audio_eos_token + self.vision_eos_token                         sample = sample.replace( ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `vision_idx`

Occurrences: 5

Context: ...on(         self,         start_idx: int,         vision_idx: int,         spatial_merge_size: int,         t_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `vision_infos`

Occurrences: 2

Context: ... vision inputs,         this method forwards the `vision_infos` and `kwargs` arguments to Qwen2VLImageProcessor'...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `vision_start_indices`

Occurrences: 2

Context: ... video_nums, audio_nums = 0, 0, 0                 vision_start_indices = torch.argwhere(input_ids == vision_start_token_...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `vision_start_token_id`

Occurrences: 8

Context: ... token ID used to represent video inputs.         vision_start_token_id (`int`, *optional*, defaults to 151652):         ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `vision_tokens`

Occurrences: 4

Context: ...vision_start_token_id).squeeze(1)                 vision_tokens = input_ids[vision_start_indices + 1]            ...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `visual_embeds_multiscale`

Occurrences: 5

Context: ...= self.get_input_embeddings()(input_ids)          visual_embeds_multiscale = None         visual_pos_masks = None         im...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `visual_embeds_multiscale_joint`

Occurrences: 4

Context: ...l_pos_masks = video_mask | image_mask             visual_embeds_multiscale_joint = ()             image_mask_joint = image_mask[vi...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `visual_pos_masks`

Occurrences: 9

Context: ...          visual_embeds_multiscale = None         visual_pos_masks = None         image_mask, video_mask = None, Non...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `vocab_size`

Occurrences: 21

Context: ...eConfig):     def __init__(         self,         vocab_size: Optional[int] = 3584,         hidden_size: Optio...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `w_index`

Occurrences: 2

Context: ...index), -1, llm_grid_w).flatten().float()         w_index = torch.arange(llm_grid_w).view(1, 1, -1).expand(...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `wav_chunk`

Occurrences: 2

Context: ...art_index - context_size : end_index]             wav_chunk = self(codes_chunk)             wavs.append(wav_c...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `window_aftercnn`

Occurrences: 4

Context: ...sk_after_cnn]         cu_chunk_lens = [0]         window_aftercnn = padded_mask_after_cnn.shape[-1] * (self.n_windo...

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...ng_idx         del self.embed_tokens         self.window_size = config.sliding_window         self.layers = nn....

[View in documentation](modular_qwen3_omni_moe.py_docs.md)

