# Keywords: modular_glm4v.py

**File**: `src/transformers/models/glm4v/modular_glm4v.py`
**Keywords extracted**: 402

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...h.nn import LayerNorm  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_glm4v.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...to...

[View in documentation](modular_glm4v.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, Glm4vForConditionalGeneration          >>> model...

[View in documentation](modular_glm4v.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_glm4v.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...nedConfig from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...mas...

[View in documentation](modular_glm4v.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_glm4v.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...nse. import itertools from collections.abc import Callable from typing import Optional, Union  import numpy ...

[View in documentation](modular_glm4v.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_glm4v.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_glm4v.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...r] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4MLP`

Occurrences: 2

Context: ...mport VideoInput from ..glm4.modeling_glm4 import Glm4MLP, Glm4RMSNorm, Glm4RotaryEmbedding, eager_attentio...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4VisionMlp`

Occurrences: 2

Context: ...class Glm4vRMSNorm(Glm4RMSNorm):     pass   class Glm4VisionMlp(Qwen2_5_VLMLP):     def __init__(self, config, bi...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vCausalLMOutputWithPast`

Occurrences: 3

Context: ...  rope_deltas=self.rope_deltas,         )   class Glm4vCausalLMOutputWithPast(Qwen2_5_VLCausalLMOutputWithPast):     pass   cla...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vConfig`

Occurrences: 6

Context: ...     >>> from transformers import Glm4vTextModel, Glm4vConfig      >>> # Initializing a GLM-4.1V style configur...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vForConditionalGeneration`

Occurrences: 6

Context: ....      ```python     >>> from transformers import Glm4vForConditionalGeneration, Glm4vConfig      >>> # Initializing a GLM-4.1V s...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`Glm4vModel`]. It is used to instantiate a     GLM-4.1V model...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vModelOutputWithPast`

Occurrences: 3

Context: ...dden_states          return hidden_states   class Glm4vModelOutputWithPast(Qwen2_5_VLModelOutputWithPast):     pass   class ...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vPreTrainedModel`

Occurrences: 3

Context: ...(Qwen2_5_VLModelOutputWithPast):     pass   class Glm4vPreTrainedModel(Qwen2_5_VLPreTrainedModel):     _no_split_modules...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vProcessor`

Occurrences: 5

Context: ...kwargs": {"return_metadata": True},     }   class Glm4vProcessor(Qwen2VLProcessor):     r"""     Constructs a GLM-...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vProcessorKwargs`

Occurrences: 3

Context: ...        return image_counts, video_counts   class Glm4vProcessorKwargs(Qwen2VLProcessorKwargs):     _defaults = {       ...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vRMSNorm`

Occurrences: 10

Context: ...be used for both Text and Vision modalities class Glm4vRMSNorm(Glm4RMSNorm):     pass   class Glm4VisionMlp(Qwen...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vTextAttention`

Occurrences: 3

Context: ...ss], dim=-1)      return q_embed, k_embed   class Glm4vTextAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vTextConfig`

Occurrences: 7

Context: ...elf.attention_dropout = attention_dropout   class Glm4vTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vTextDecoderLayer`

Occurrences: 5

Context: ...s   class Glm4vTextMLP(Glm4MLP):     pass   class Glm4vTextDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vTextMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Glm4vTextMLP(Glm4MLP):     pass   class Glm4vTextDecoderLayer(...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vTextModel`

Occurrences: 4

Context: ....      ```python     >>> from transformers import Glm4vTextModel, Glm4vConfig      >>> # Initializing a GLM-4.1V s...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vTextRotaryEmbedding`

Occurrences: 2

Context: ...f.mlp = Glm4VisionMlp(config, bias=False)   class Glm4vTextRotaryEmbedding(Glm4RotaryEmbedding):     # Ignore copy     def f...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vVisionAttention`

Occurrences: 2

Context: ...apted_pos_embed         return embeddings   class Glm4vVisionAttention(Qwen2_5_VLVisionAttention):     def __init__(self...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vVisionBlock`

Occurrences: 5

Context: ...den_size, config.hidden_size, bias=False)   class Glm4vVisionBlock(Qwen2_5_VLVisionBlock):     def __init__(self, co...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vVisionConfig`

Occurrences: 10

Context: ...)   logger = logging.get_logger(__name__)   class Glm4vVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vVisionEmbeddings`

Occurrences: 2

Context: ...den_state)) * self.up_proj(hidden_state))   class Glm4vVisionEmbeddings(nn.Module):     def __init__(self, config: Glm4vV...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vVisionModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`Glm4vVisionModel`]. It is used to instantiate an Glm4vVisionModel ...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vVisionPatchEmbed`

Occurrences: 2

Context: ...ntermediate_size = config.out_hidden_size   class Glm4vVisionPatchEmbed(Qwen2_5_VisionPatchEmbed):     def __init__(self,...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vVisionPatchMerger`

Occurrences: 2

Context: ...(Qwen2_5_VisionRotaryEmbedding):     pass   class Glm4vVisionPatchMerger(nn.Module):     def __init__(self, dim: int, cont...

[View in documentation](modular_glm4v.py_docs.md)

### `Glm4vVisionRotaryEmbedding`

Occurrences: 2

Context: ...nel_size=kernel_size, stride=kernel_size)   class Glm4vVisionRotaryEmbedding(Qwen2_5_VisionRotaryEmbedding):     pass   class ...

[View in documentation](modular_glm4v.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_glm4v.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2025 The ZhipuAI Inc. team and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_glm4v.py_docs.md)

### `Image`

Occurrences: 7

Context: ...:             raise ValueError(                 f"Image features and image tokens do not match: tokens: {...

[View in documentation](modular_glm4v.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...masking_utils import create_causal_mask f...

[View in documentation](modular_glm4v.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...ort torch.nn.functional as F from torch.nn import LayerNorm  from ...activations import ACT2FN from ...cache_...

[View in documentation](modular_glm4v.py_docs.md)

### `LongTensor`

Occurrences: 38

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_glm4v.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...mbedding(head_dim // 2)          self.blocks = nn.ModuleList([Glm4vVisionBlock(config) for _ in range(config.d...

[View in documentation](modular_glm4v.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](modular_glm4v.py_docs.md)

### `Optional`

Occurrences: 71

Context: ...ollections.abc import Callable from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modular_glm4v.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...ort Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import TransformersKwarg...

[View in documentation](modular_glm4v.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeat...

[View in documentation](modular_glm4v.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 3

Context: ...ocessor is a required input.         tokenizer ([`PreTrainedTokenizerFast`], *optional*):             The tokenizer is a re...

[View in documentation](modular_glm4v.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](modular_glm4v.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...OutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_glm4v.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ed.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](modular_glm4v.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_glm4v.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...PreTokenizedInput, TextInput from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo...

[View in documentation](modular_glm4v.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...tokenization_utils_base import PreTokeniz...

[View in documentation](modular_glm4v.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_glm4v.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: ...ort check_model_inputs from ...video_utils import VideoInput from ..glm4.modeling_glm4 import Glm4MLP, Glm4RMS...

[View in documentation](modular_glm4v.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...er into a single processor.     [`~Glm4vProcessor.__call__`] and [`~Glm4vProcessor.decode`] for more informa...

[View in documentation](modular_glm4v.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...v"     base_config_key = "vision_config"      def __init__(         self,         depth=24,         hidden_s...

[View in documentation](modular_glm4v.py_docs.md)

### `_get_image_nums_and_video_nums`

Occurrences: 1

Context: ...os"] = None          return model_inputs      def _get_image_nums_and_video_nums(         self,         input_ids: Optional[torch....

[View in documentation](modular_glm4v.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...=bias)         self.act1 = nn.GELU()         self.act_fn = ACT2FN[hidden_act]      def forward(self, hidde...

[View in documentation](modular_glm4v.py_docs.md)

### `adapted_pos_embed`

Occurrences: 3

Context: ...uence case         if total_seq == 0:             adapted_pos_embed = torch.empty(0, hidden_size, device=device, dtyp...

[View in documentation](modular_glm4v.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...sor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)         >>> inputs = processor(text=[text],...

[View in documentation](modular_glm4v.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...              pos_embed_2d, grid, mode="bicubic", align_corners=False, padding_mode="border"             )       ...

[View in documentation](modular_glm4v.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ..., stream=True).raw)          >>> text = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=T...

[View in documentation](modular_glm4v.py_docs.md)

### `apply_multimodal_rotary_pos_emb`

Occurrences: 2

Context: ... torch.stack((-x2, x1), dim=-1).flatten(-2)   def apply_multimodal_rotary_pos_emb(q, k, cos, sin, mrope_section, unsqueeze_dim=1): ...

[View in documentation](modular_glm4v.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](modular_glm4v.py_docs.md)

### `attention_bias`

Occurrences: 5

Context: ...   Number of layers (depth) in the model.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_glm4v.py_docs.md)

### `attention_dropout`

Occurrences: 13

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_glm4v.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_glm4v.py_docs.md)

### `attention_mask`

Occurrences: 38

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_glm4v.py_docs.md)

### `attention_mask_tensor`

Occurrences: 12

Context: ...ds)          if position_ids is None:             attention_mask_tensor = (                 attention_mask if not isinsta...

[View in documentation](modular_glm4v.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ...reqs), dim=-1)             cos = emb.cos() * self.attention_scaling             sin = emb.sin() * self.attention_scal...

[View in documentation](modular_glm4v.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_glm4v.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_glm4v.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...extInput from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling, logg...

[View in documentation](modular_glm4v.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...l.config     ```"""      model_type = "glm4v"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](modular_glm4v.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...icate here due to the `chunk` operation     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_glm4v.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...t tensor parallel plan for base model `Glm4v`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_glm4v.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_glm4v.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...    image_shapes (torch.Tensor): Tensor of shape [batch_size, 3] representing the image shapes (t, h, w).     ...

[View in documentation](modular_glm4v.py_docs.md)

### `begin_of_image`

Occurrences: 1

Context: ...dx]                         frame_structure = f"<|begin_of_image|>{self.image_token}<|end_of_image|>{int(timestamp...

[View in documentation](modular_glm4v.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...      if past_key_values is not None:             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_glm4v.py_docs.md)

### `cache_position`

Occurrences: 29

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_glm4v.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...erNorm  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_glm4v.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling, logging from ...utils....

[View in documentation](modular_glm4v.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...ids,         }         # Create the masks         causal_mask = create_causal_mask(**mask_kwargs)          hidd...

[View in documentation](modular_glm4v.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ... The video processor is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](modular_glm4v.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...o_compiling, logging from ...utils.generic import check_model_inputs from ...video_utils import VideoInput from ..glm4...

[View in documentation](modular_glm4v.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "The image shows a street scene...

[View in documentation](modular_glm4v.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...itations under the License. import itertools from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_glm4v.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ... "rowwise",         "layers.*.mlp.gate_up_proj": "colwise_rep",  # we need to replicate here due to the `chunk`...

[View in documentation](modular_glm4v.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig from ...feature_extractio...

[View in documentation](modular_glm4v.py_docs.md)

### `context_dim`

Occurrences: 5

Context: ...rger(nn.Module):     def __init__(self, dim: int, context_dim: int, hidden_act: str, bias: bool = False) -> Non...

[View in documentation](modular_glm4v.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ls import ImageInput from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_glm4v.py_docs.md)

### `cu_seqlens`

Occurrences: 7

Context: ...tion_embeddings = (emb.cos(), emb.sin())          cu_seqlens = torch.repeat_interleave(grid_thw[:, 1] * grid_t...

[View in documentation](modular_glm4v.py_docs.md)

### `cu_seqlens_q`

Occurrences: 2

Context: ...owing factors:             #  - FA2 requires that cu_seqlens_q must have dtype int32             #  - torch.onnx...

[View in documentation](modular_glm4v.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers:             layer_outputs = decod...

[View in documentation](modular_glm4v.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...].float()  # shape (3, bs, 1, positions)          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_glm4v.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ...ue to the `chunk` operation         "layers.*.mlp.down_proj": "rowwise_rep",  # we need to replicate here due...

[View in documentation](modular_glm4v.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...import Glm4MLP, Glm4RMSNorm, Glm4RotaryEmbedding, eager_attention_forward from ..qwen2_5_vl.modeling_qwen2_5_vl import (   ...

[View in documentation](modular_glm4v.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...elf.in_channels = config.in_channels         self.embed_dim = config.hidden_size          kernel_size = [self...

[View in documentation](modular_glm4v.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...eration     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_glm4v.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ...= 1                 for modality_type, start_idx, end_idx in input_type_group:                     st_idx =...

[View in documentation](modular_glm4v.py_docs.md)

### `end_index`

Occurrences: 2

Context: ...    start_index = group[0][0]                     end_index = group[-1][0] + 1                     input_type...

[View in documentation](modular_glm4v.py_docs.md)

### `end_of_image`

Occurrences: 1

Context: ...ructure = f"<|begin_of_image|>{self.image_token}<|end_of_image|>{int(timestamp_sec)}"                         vi...

[View in documentation](modular_glm4v.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modular_glm4v.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](modular_glm4v.py_docs.md)

### `flattened_video_grid_thw`

Occurrences: 2

Context: ...      temp_frames_hw.append(repeated_row)         flattened_video_grid_thw = torch.cat(temp_frames_hw, dim=0)         video_...

[View in documentation](modular_glm4v.py_docs.md)

### `forward`

Occurrences: 13

Context: ... Dimensionality of the "intermediate" (i.e., feed-forward) layer in the Transformer encoder.         hidden...

[View in documentation](modular_glm4v.py_docs.md)

### `frame_idx`

Occurrences: 3

Context: ...ected_timestamps else 0)                      for frame_idx in range(num_frames):                         tim...

[View in documentation](modular_glm4v.py_docs.md)

### `frame_structure`

Occurrences: 2

Context: ...ted_timestamps[frame_idx]                         frame_structure = f"<|begin_of_image|>{self.image_token}<|end_of_...

[View in documentation](modular_glm4v.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...        >>> model = Glm4vForConditionalGeneration.from_pretrained("THUDM/GLM-4.1V-9B-Thinking")         >>> process...

[View in documentation](modular_glm4v.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...stance(attention_mask, dict) else attention_mask["full_attention"]             )             if attention_mask_ten...

[View in documentation](modular_glm4v.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...ost_projection_norm = LayerNorm(dim)         self.gate_proj = nn.Linear(dim, context_dim, bias=bias)         ...

[View in documentation](modular_glm4v.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_up_proj": "colwise_rep",  # we need to replicate here due...

[View in documentation](modular_glm4v.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](modular_glm4v.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...ision_infos])          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_glm4v.py_docs.md)

### `get_image_features`

Occurrences: 1

Context: ...lues is not None:             image_embeds = self.get_image_features(pixel_values, image_grid_thw)             image_e...

[View in documentation](modular_glm4v.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...       special_image_mask = inputs_embeds == self.get_input_embeddings()(                 torch.tensor(self.config.image...

[View in documentation](modular_glm4v.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...     Qwen2VLProcessorKwargs, )   logger = logging.get_logger(__name__)   class Glm4vVisionConfig(PreTrainedCon...

[View in documentation](modular_glm4v.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...split_sizes)         return video_embeds      def get_placeholder_mask(         self,         input_ids: torch.LongTenso...

[View in documentation](modular_glm4v.py_docs.md)

### `get_rope_index`

Occurrences: 3

Context: ...tion ids         #    are prepared by the model (`get_rope_index`) as `[4, bs, seq-len]` tensor. Text-only positio...

[View in documentation](modular_glm4v.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_glm4v.py_docs.md)

### `get_video_features`

Occurrences: 2

Context: ...turn position_ids, mrope_position_deltas      def get_video_features(         self, pixel_values_videos: torch.FloatTe...

[View in documentation](modular_glm4v.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...dden_size, eps=config.rms_norm_eps)          self.gradient_checkpointing = False         self.post_init()      def rot_pos...

[View in documentation](modular_glm4v.py_docs.md)

### `grid_sample`

Occurrences: 2

Context: ...     # Normalize coordinates to [-1, 1] range for grid_sample             h_coords = h_coords.to(device=device,...

[View in documentation](modular_glm4v.py_docs.md)

### `grid_thw`

Occurrences: 13

Context: ...      self.post_init()      def rot_pos_emb(self, grid_thw):         pos_ids = []         for t, h, w in gri...

[View in documentation](modular_glm4v.py_docs.md)

### `h_coords`

Occurrences: 8

Context: ... forward(self, embeddings, lengths, image_shapes, h_coords, w_coords) -> torch.Tensor:         """         F...

[View in documentation](modular_glm4v.py_docs.md)

### `h_index`

Occurrences: 4

Context: ...h * llm_grid_w).flatten()                         h_index = torch.arange(llm_grid_h).view(1, -1, 1).expand(...

[View in documentation](modular_glm4v.py_docs.md)

### `has_sliding_layers`

Occurrences: 1

Context: ...   del self._attn_implementation         del self.has_sliding_layers      @auto_docstring     @check_model_inputs()   ...

[View in documentation](modular_glm4v.py_docs.md)

### `head_dim`

Occurrences: 14

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modular_glm4v.py_docs.md)

### `hidden_act`

Occurrences: 12

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_glm4v.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_glm4v.py_docs.md)

### `hidden_size`

Occurrences: 38

Context: ...o/THUDM/GLM-4.1V-9B-Thinking).      Args:         hidden_size (`int`, *optional*, defaults to 1536):           ...

[View in documentation](modular_glm4v.py_docs.md)

### `hidden_state`

Occurrences: 7

Context: ...ct_fn = ACT2FN[hidden_act]      def forward(self, hidden_state: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modular_glm4v.py_docs.md)

### `hidden_states`

Occurrences: 67

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_glm4v.py_docs.md)

### `hpos_ids`

Occurrences: 8

Context: ...= []         for t, h, w in grid_thw:             hpos_ids = torch.arange(h).unsqueeze(1).expand(-1, w)     ...

[View in documentation](modular_glm4v.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...=rope_theta)         rope_config_validation(self, ignore_keys={"mrope_section"})         self.image_token_id = ...

[View in documentation](modular_glm4v.py_docs.md)

### `image_counts`

Occurrences: 2

Context: ...~inside_video)          # Count per batch         image_counts = standalone_images.sum(dim=1)         video_coun...

[View in documentation](modular_glm4v.py_docs.md)

### `image_embeds`

Occurrences: 5

Context: ...         if pixel_values is not None:             image_embeds = self.get_image_features(pixel_values, image_gri...

[View in documentation](modular_glm4v.py_docs.md)

### `image_end_token_id`

Occurrences: 4

Context: ...token index to encode the start of image.         image_end_token_id (`int`, *optional*, defaults to 151340):         ...

[View in documentation](modular_glm4v.py_docs.md)

### `image_features`

Occurrences: 5

Context: ...        inputs_embeds: torch.FloatTensor,         image_features: Optional[torch.FloatTensor] = None,         vide...

[View in documentation](modular_glm4v.py_docs.md)

### `image_grid_thw`

Occurrences: 23

Context: ...t_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         video...

[View in documentation](modular_glm4v.py_docs.md)

### `image_index`

Occurrences: 5

Context: ...evice=input_ids.device,             )             image_index, video_index = 0, 0             video_group_index...

[View in documentation](modular_glm4v.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...     )         if images is not None:             image_inputs = self.image_processor(images=images, **output_kw...

[View in documentation](modular_glm4v.py_docs.md)

### `image_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             image_mask, _ = self.get_placeholder_mask(input_ids, inputs_...

[View in documentation](modular_glm4v.py_docs.md)

### `image_nums`

Occurrences: 1

Context: ... in the vocabulary.          Returns:             image_nums (`torch.LongTensor` of shape `(batch_size, num_im...

[View in documentation](modular_glm4v.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ....decode`] for more information.     Args:         image_processor ([`Glm4vProcessor`], *optional*):             The...

[View in documentation](modular_glm4v.py_docs.md)

### `image_shapes`

Occurrences: 7

Context: ...alse)      def forward(self, embeddings, lengths, image_shapes, h_coords, w_coords) -> torch.Tensor:         """...

[View in documentation](modular_glm4v.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...zer for initializing all weight matrices.         image_size (`int` or `list[int]`, *optional*, defaults to `[...

[View in documentation](modular_glm4v.py_docs.md)

### `image_start_token_id`

Occurrences: 6

Context: ...o token index to encode the image prompt.         image_start_token_id (`int`, *optional*, defaults to 151339):         ...

[View in documentation](modular_glm4v.py_docs.md)

### `image_token`

Occurrences: 10

Context: ...cessor, chat_template=chat_template)         self.image_token = "<|image|>" if not hasattr(tokenizer, "image_to...

[View in documentation](modular_glm4v.py_docs.md)

### `image_token_id`

Occurrences: 16

Context: ...   with longer `max_position_embeddings`.         image_token_id (`int`, *optional*):             Token index used...

[View in documentation](modular_glm4v.py_docs.md)

### `image_type_ids`

Occurrences: 3

Context: ...layernorm(hidden_states)          rotary_pos_emb, image_type_ids = self.rot_pos_emb(grid_thw)         emb = torch....

[View in documentation](modular_glm4v.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...masking_utils import cr...

[View in documentation](modular_glm4v.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             image_grid_thw = image_inputs["ima...

[View in documentation](modular_glm4v.py_docs.md)

### `in_channels`

Occurrences: 7

Context: ...ention_dropout=0.0,         num_heads=12,         in_channels=3,         image_size=336,         patch_size=14,...

[View in documentation](modular_glm4v.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         if image...

[View in documentation](modular_glm4v.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...out probability for the projection layer.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_glm4v.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...{             "config": self.config,             "input_embeds": inputs_embeds,             "attention_mask": at...

[View in documentation](modular_glm4v.py_docs.md)

### `input_ids`

Occurrences: 56

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_glm4v.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...     self.mlp = Glm4vTextMLP(config)         self.input_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_glm4v.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...eTrainedModel):     config: Glm4vVisionConfig     input_modalities = ["image", "video"]     _no_split_modules = ["Gl...

[View in documentation](modular_glm4v.py_docs.md)

### `input_token_type`

Occurrences: 5

Context: ...nput_tokens = input_ids.tolist()                  input_token_type = []                 video_check_flg = False     ...

[View in documentation](modular_glm4v.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...input_ids[attention_mask[i] == 1]                 input_tokens = input_ids.tolist()                  input_token...

[View in documentation](modular_glm4v.py_docs.md)

### `input_type_group`

Occurrences: 3

Context: ... input_token_type.append("text")                  input_type_group = []                 for key, group in itertools....

[View in documentation](modular_glm4v.py_docs.md)

### `inputs`

Occurrences: 6

Context: ...weight.dtype)         else:             # Convert inputs to tensors if needed             if isinstance(le...

[View in documentation](modular_glm4v.py_docs.md)

### `inputs_embeds`

Occurrences: 59

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_glm4v.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Glm4vModel`]         hidde...

[View in documentation](modular_glm4v.py_docs.md)

### `inside_video`

Occurrences: 2

Context: ..._start.int() - is_video_end.int(), dim=1)         inside_video = video_level > 0  # shape (batch_size, seq_lengt...

[View in documentation](modular_glm4v.py_docs.md)

### `interface`

Occurrences: 1

Context: ...the processor to avoid unpredictable impacts from interface modifications.          Args:             input_i...

[View in documentation](modular_glm4v.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...d a bias to the queries, keys and values.         intermediate_size (`int`, *optional*, defaults to 13696):          ...

[View in documentation](modular_glm4v.py_docs.md)

### `inv_freq`

Occurrences: 2

Context: ...tion ids for the grids         # So we expand the inv_freq to shape (3, ...)         inv_freq_expanded = sel...

[View in documentation](modular_glm4v.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ... we expand the inv_freq to shape (3, ...)         inv_freq_expanded = self.inv_freq[None, None, :, None].float().expa...

[View in documentation](modular_glm4v.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...um_heads // self.num_key_value_heads         self.is_causal = True         self.attention_dropout = config.at...

[View in documentation](modular_glm4v.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](modular_glm4v.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...s)                 if attention_mask_tensor.dtype.is_floating_point:                     attention_mask_tensor = atte...

[View in documentation](modular_glm4v.py_docs.md)

### `is_image`

Occurrences: 3

Context: ...        if inputs_embeds is not None:             is_image = (                 inputs_embeds                ...

[View in documentation](modular_glm4v.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](modular_glm4v.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 3

Context: ...sformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling, logging from ...utils.generic import check_model...

[View in documentation](modular_glm4v.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...ion             dtype=grid_thw.dtype if torch.jit.is_tracing() else torch.int32,         )         cu_seqlens ...

[View in documentation](modular_glm4v.py_docs.md)

### `is_video_end`

Occurrences: 3

Context: ...              )             )[..., 0]             is_video_end = (                 inputs_embeds                ...

[View in documentation](modular_glm4v.py_docs.md)

### `is_video_start`

Occurrences: 4

Context: ...              )             )[..., 0]             is_video_start = (                 inputs_embeds                ...

[View in documentation](modular_glm4v.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...sions and # limitations under the License. import itertools from collections.abc import Callable from typing ...

[View in documentation](modular_glm4v.py_docs.md)

### `k_embed`

Occurrences: 4

Context: ...q_rot * cos) + (rotate_half_llm(q_rot) * sin)     k_embed = (k_rot * cos) + (rotate_half_llm(k_rot) * sin) ...

[View in documentation](modular_glm4v.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ......, :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:]      #...

[View in documentation](modular_glm4v.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_glm4v.py_docs.md)

### `k_rot`

Occurrences: 3

Context: ...ss = q[..., :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:...

[View in documentation](modular_glm4v.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...     self.embed_dim = config.hidden_size          kernel_size = [self.temporal_patch_size, self.patch_size, sel...

[View in documentation](modular_glm4v.py_docs.md)

### `key_states`

Occurrences: 8

Context: ...query_states = self.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modular_glm4v.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 2):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_glm4v.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 2

Context: ...m4v_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](modular_glm4v.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...eeze(0).expand(3, -1, -1)          outputs = self.language_model(             input_ids=None,             position...

[View in documentation](modular_glm4v.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_glm4v.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...      def __init__(self, config: Glm4vTextConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_glm4v.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...    for decoder_layer in self.layers:             layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modular_glm4v.py_docs.md)

### `llm_grid_h`

Occurrences: 8

Context: ...            )                         llm_grid_t, llm_grid_h, llm_grid_w = (                             t.ite...

[View in documentation](modular_glm4v.py_docs.md)

### `llm_grid_t`

Occurrences: 6

Context: ...                        )                         llm_grid_t, llm_grid_h, llm_grid_w = (                      ...

[View in documentation](modular_glm4v.py_docs.md)

### `llm_grid_w`

Occurrences: 8

Context: ...)                         llm_grid_t, llm_grid_h, llm_grid_w = (                             t.item(),        ...

[View in documentation](modular_glm4v.py_docs.md)

### `llm_pos_ids_list`

Occurrences: 7

Context: ...d((key, start_index, end_index))                  llm_pos_ids_list = []                 video_frame_num = 1         ...

[View in documentation](modular_glm4v.py_docs.md)

### `llm_positions`

Occurrences: 3

Context: ...             video_frame_num = 1                  llm_positions = torch.cat(llm_pos_ids_list, dim=1).reshape(3, -...

[View in documentation](modular_glm4v.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_glm4v.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_glm4v.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_glm4v.py_docs.md)

### `mask_kwargs`

Occurrences: 2

Context: ...ids             text_position_ids = None          mask_kwargs = {             "config": self.config,           ...

[View in documentation](modular_glm4v.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...ong().cumsum(-1) - 1                 position_ids.masked_fill_(attention_mask == 0, 1)                 position_...

[View in documentation](modular_glm4v.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...embeds)             inputs_embeds = inputs_embeds.masked_scatter(image_mask, image_embeds)          if pixel_value...

[View in documentation](modular_glm4v.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modular_glm4v.py_docs.md)

### `max_grid_size`

Occurrences: 2

Context: ...      pos_ids = torch.cat(pos_ids, dim=0)         max_grid_size = grid_thw[:, 1:].max()         rotary_pos_emb_fu...

[View in documentation](modular_glm4v.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_glm4v.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](modular_glm4v.py_docs.md)

### `max_position_ids`

Occurrences: 2

Context: ...-1, -1).to(attention_mask.device)                 max_position_ids = position_ids.max(0, keepdim=False)[0].max(-1, k...

[View in documentation](modular_glm4v.py_docs.md)

### `merge_length`

Occurrences: 4

Context: ...       if image_grid_thw is not None:             merge_length = self.image_processor.merge_size**2             ...

[View in documentation](modular_glm4v.py_docs.md)

### `merge_size`

Occurrences: 2

Context: ...:             merge_length = self.image_processor.merge_size**2             index = 0             for i in ran...

[View in documentation](modular_glm4v.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](modular_glm4v.py_docs.md)

### `modality_type`

Occurrences: 3

Context: ...          video_frame_num = 1                 for modality_type, start_idx, end_idx in input_type_group:         ...

[View in documentation](modular_glm4v.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](modular_glm4v.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_glm4v.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "glm4v"     base_config_key = "vision_config"  ...

[View in documentation](modular_glm4v.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_glm4v.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_glm4v.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_r...

[View in documentation](modular_glm4v.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_glm4v.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_glm4v.py_docs.md)

### `mrope_position_deltas`

Occurrences: 9

Context: ...e `(3, batch_size, sequence_length)`)             mrope_position_deltas (`torch.Tensor` of shape `(batch_size)`)         ...

[View in documentation](modular_glm4v.py_docs.md)

### `mrope_section`

Occurrences: 8

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section"})         self.image_token_id = image_token_id  ...

[View in documentation](modular_glm4v.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modular_glm4v.py_docs.md)

### `n_video_tokens`

Occurrences: 2

Context: ...{image_features.shape[0]}"             )          n_video_tokens = special_video_mask.sum()         special_video_...

[View in documentation](modular_glm4v.py_docs.md)

### `norm_h`

Occurrences: 2

Context: ...((w_coords + 0.5) / target_w) * 2 - 1             norm_h = ((h_coords + 0.5) / target_h) * 2 - 1          ...

[View in documentation](modular_glm4v.py_docs.md)

### `norm_w`

Occurrences: 2

Context: ...o(device=device, dtype=torch.float32)             norm_w = ((w_coords + 0.5) / target_w) * 2 - 1          ...

[View in documentation](modular_glm4v.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_glm4v.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_glm4v.py_docs.md)

### `num_frames`

Occurrences: 5

Context: ... self.video_token in text[i]:                     num_frames = video_grid_thw[video_index][0]                 ...

[View in documentation](modular_glm4v.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ...ias=False,         attention_dropout=0.0,         num_heads=12,         in_channels=3,         image_size=336...

[View in documentation](modular_glm4v.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 40):             ...

[View in documentation](modular_glm4v.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ... self.image_token in text[i]:                     num_image_tokens = image_grid_thw[index].prod() // merge_length   ...

[View in documentation](modular_glm4v.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_glm4v.py_docs.md)

### `num_images_or_videos`

Occurrences: 1

Context: ....             grid_thw (`torch.Tensor` of shape `(num_images_or_videos, 3)`):                 The temporal, height and w...

[View in documentation](modular_glm4v.py_docs.md)

### `num_images_sample`

Occurrences: 1

Context: ...e_nums (`torch.LongTensor` of shape `(batch_size, num_images_sample)`)             video_nums (`torch.LongTensor` of ...

[View in documentation](modular_glm4v.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ...e_heads = config.num_key_value_heads         self.num_key_value_groups = self.num_heads // self.num_key_value_heads     ...

[View in documentation](modular_glm4v.py_docs.md)

### `num_key_value_heads`

Occurrences: 13

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_glm4v.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...self.patch_size = config.patch_size          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modular_glm4v.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches         self.position_embeddin...

[View in documentation](modular_glm4v.py_docs.md)

### `num_videos`

Occurrences: 4

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_glm4v.py_docs.md)

### `num_videos_sample`

Occurrences: 1

Context: ...o_nums (`torch.LongTensor` of shape `(batch_size, num_videos_sample)`)         """          if inputs_embeds is not N...

[View in documentation](modular_glm4v.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...llable from typing import Optional, Union  import numpy as np import torch import torch.nn as nn import t...

[View in documentation](modular_glm4v.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_up_proj":...

[View in documentation](modular_glm4v.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...k is None:                 attention_mask = torch.ones_like(total_input_ids)             position_ids = torch...

[View in documentation](modular_glm4v.py_docs.md)

### `orig_size`

Occurrences: 3

Context: ...g_size_sq = pos_embed_weight.shape[0]             orig_size = int(orig_size_sq**0.5)             pos_embed_2d...

[View in documentation](modular_glm4v.py_docs.md)

### `orig_size_sq`

Occurrences: 2

Context: ...      # Prepare 2D position embedding             orig_size_sq = pos_embed_weight.shape[0]             orig_size...

[View in documentation](modular_glm4v.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...      in_channels=config.hidden_size,             out_channels=config.out_hidden_size,             kernel_size=c...

[View in documentation](modular_glm4v.py_docs.md)

### `out_hidden_size`

Occurrences: 8

Context: ...            The number of input channels.         out_hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_glm4v.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ... when `videos` is not `None`.         """         output_kwargs = self._merge_kwargs(             Glm4vProcessorK...

[View in documentation](modular_glm4v.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...ed_2d, grid, mode="bicubic", align_corners=False, padding_mode="border"             )              # Reshape and...

[View in documentation](modular_glm4v.py_docs.md)

### `past_key_values`

Occurrences: 34

Context: ..."text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](modular_glm4v.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_glm4v.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...ings = Glm4vVisionEmbeddings(config)         self.patch_embed = Glm4vVisionPatchEmbed(config)          head_dim...

[View in documentation](modular_glm4v.py_docs.md)

### `patch_size`

Occurrences: 13

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to `14`):           ...

[View in documentation](modular_glm4v.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...beds: Optional[torch.FloatTensor] = None,         pixel_values: Optional[torch.Tensor] = None,         pixel_val...

[View in documentation](modular_glm4v.py_docs.md)

### `pixel_values_videos`

Occurrences: 16

Context: ...deltas      def get_video_features(         self, pixel_values_videos: torch.FloatTensor, video_grid_thw: Optional[torc...

[View in documentation](modular_glm4v.py_docs.md)

### `pos_embed_weight`

Occurrences: 7

Context: ...      # Get position embedding parameters         pos_embed_weight = self.position_embedding.weight         hidden_s...

[View in documentation](modular_glm4v.py_docs.md)

### `pos_ids`

Occurrences: 6

Context: ...t()      def rot_pos_emb(self, grid_thw):         pos_ids = []         for t, h, w in grid_thw:            ...

[View in documentation](modular_glm4v.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...elf.num_positions = self.num_patches         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modular_glm4v.py_docs.md)

### `position_embeddings`

Occurrences: 11

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_glm4v.py_docs.md)

### `position_ids`

Occurrences: 75

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modular_glm4v.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...).expand(3, position_ids.shape[1], -1, 1)         position_ids_expanded = position_ids[:, :, None, :].float()  # shape (3...

[View in documentation](modular_glm4v.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_glm4v.py_docs.md)

### `post_conv_layernorm`

Occurrences: 2

Context: ...den_act=config.hidden_act         )          self.post_conv_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_glm4v.py_docs.md)

### `post_init`

Occurrences: 1

Context: ... self.gradient_checkpointing = False         self.post_init()      def rot_pos_emb(self, grid_thw):         p...

[View in documentation](modular_glm4v.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...config.spatial_merge_size,         )         self.post_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_glm4v.py_docs.md)

### `post_mlp_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_mlp_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_glm4v.py_docs.md)

### `post_projection_norm`

Occurrences: 2

Context: ...roj = nn.Linear(dim, dim, bias=bias)         self.post_projection_norm = LayerNorm(dim)         self.gate_proj = nn.Line...

[View in documentation](modular_glm4v.py_docs.md)

### `post_self_attn_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_self_attn_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_glm4v.py_docs.md)

### `prefill_compiled_stage`

Occurrences: 2

Context: ...urrently cannot do asssisted decoding             prefill_compiled_stage = is_torchdynamo_compiling() and (               ...

[View in documentation](modular_glm4v.py_docs.md)

### `prefill_noncompiled_stage`

Occurrences: 2

Context: ...s_embeds.shape[1] != 1)             )             prefill_noncompiled_stage = not is_torchdynamo_compiling() and (           ...

[View in documentation](modular_glm4v.py_docs.md)

### `prepare_input_for_generation`

Occurrences: 1

Context: ...cause incorrect mask construction, do not change `prepare_input_for_generation`         if position_ids.ndim == 3 and position_i...

[View in documentation](modular_glm4v.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...pe_deltas=outputs.rope_deltas,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_glm4v.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...tokenization_utils_base imp...

[View in documentation](modular_glm4v.py_docs.md)

### `projection_dropout`

Occurrences: 1

Context: ...ropout probability for attention weights.         projection_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_glm4v.py_docs.md)

### `q_embed`

Occurrences: 4

Context: ...y embeddings on the first half or full tensor     q_embed = (q_rot * cos) + (rotate_half_llm(q_rot) * sin) ...

[View in documentation](modular_glm4v.py_docs.md)

### `q_len`

Occurrences: 5

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modular_glm4v.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...enation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:]     k_...

[View in documentation](modular_glm4v.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_glm4v.py_docs.md)

### `q_rot`

Occurrences: 3

Context: ... concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:...

[View in documentation](modular_glm4v.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...    bsz, q_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modular_glm4v.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](modular_glm4v.py_docs.md)

### `repeat_interleave`

Occurrences: 4

Context: ...al shape     cos = cos[..., : cos.shape[-1] // 2].repeat_interleave(2, dim=-1)     sin = sin[..., : sin.shape[-1] // ...

[View in documentation](modular_glm4v.py_docs.md)

### `repeated_row`

Occurrences: 2

Context: ...       for t, h, w in video_grid_thw:             repeated_row = torch.tensor([1, h.item(), w.item()]).unsqueeze...

[View in documentation](modular_glm4v.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_glm4v.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](modular_glm4v.py_docs.md)

### `return_metadata`

Occurrences: 2

Context: ...ds": False,         },         "videos_kwargs": {"return_metadata": True},     }   class Glm4vProcessor(Qwen2VLProc...

[View in documentation](modular_glm4v.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...     "return_token_type_ids": False,             "return_mm_token_type_ids": False,         },         "videos_kwargs": {"re...

[View in documentation](modular_glm4v.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ... channels-last formats are supported.             return_tensors (`str` or [`~utils.TensorType`], *optional*):    ...

[View in documentation](modular_glm4v.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...gs": {             "padding": False,             "return_token_type_ids": False,             "return_mm_token_type_ids": ...

[View in documentation](modular_glm4v.py_docs.md)

### `rms_norm_eps`

Occurrences: 17

Context: ...e output hidden size of the vision model.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_glm4v.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_glm4v.py_docs.md)

### `rope_deltas`

Occurrences: 12

Context: ...d_thw: Optional[torch.LongTensor] = None,         rope_deltas: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modular_glm4v.py_docs.md)

### `rope_parameters`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_glm4v.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_glm4v.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_glm4v.py_docs.md)

### `rot_pos_emb`

Occurrences: 2

Context: ...ointing = False         self.post_init()      def rot_pos_emb(self, grid_thw):         pos_ids = []         for...

[View in documentation](modular_glm4v.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ...p half or full tensor for later concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotar...

[View in documentation](modular_glm4v.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Glm4vTextRotaryEmbedding(config=config)        ...

[View in documentation](modular_glm4v.py_docs.md)

### `rotary_pos_emb`

Occurrences: 7

Context: ...nfig.hidden_size // config.num_heads         self.rotary_pos_emb = Glm4vVisionRotaryEmbedding(head_dim // 2)      ...

[View in documentation](modular_glm4v.py_docs.md)

### `rotary_pos_emb_full`

Occurrences: 2

Context: ...    max_grid_size = grid_thw[:, 1:].max()         rotary_pos_emb_full = self.rotary_pos_emb(max_grid_size)         rota...

[View in documentation](modular_glm4v.py_docs.md)

### `rotate_half_llm`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half_llm(x):     """Rotates half the hidden dims of the in...

[View in documentation](modular_glm4v.py_docs.md)

### `rowwise_rep`

Occurrences: 1

Context: ...unk` operation         "layers.*.mlp.down_proj": "rowwise_rep",  # we need to replicate here due to the `chunk`...

[View in documentation](modular_glm4v.py_docs.md)

### `selected_timestamps`

Occurrences: 6

Context: ...amps.append(timestamps[idx])                      selected_timestamps = unique_timestamps[:num_frames]                 ...

[View in documentation](modular_glm4v.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...m4v`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_glm4v.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modular_glm4v.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...ids             else:                 batch_size, seq_length, _ = inputs_embeds.shape                 delta = ...

[View in documentation](modular_glm4v.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of input sequence tok...

[View in documentation](modular_glm4v.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_glm4v.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_glm4v.py_docs.md)

### `spatial_merge_size`

Occurrences: 25

Context: ...lon used by the rms normalization layers.         spatial_merge_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_glm4v.py_docs.md)

### `special_image_mask`

Occurrences: 10

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_glm4v.py_docs.md)

### `special_video_mask`

Occurrences: 10

Context: ...age_mask = special_image_mask.all(-1)             special_video_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_glm4v.py_docs.md)

### `split_sizes`

Occurrences: 2

Context: ...ideos, grid_thw=flattened_video_grid_thw)         split_sizes = (video_grid_thw.prod(-1) // self.visual.spatial...

[View in documentation](modular_glm4v.py_docs.md)

### `st_idx`

Occurrences: 4

Context: ... end_idx in input_type_group:                     st_idx = llm_pos_ids_list[-1].max() + 1 if len(llm_pos_i...

[View in documentation](modular_glm4v.py_docs.md)

### `standalone_images`

Occurrences: 2

Context: ... image tokens that are inside video spans         standalone_images = is_image & (~inside_video)          # Count per...

[View in documentation](modular_glm4v.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_glm4v.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ..._frame_num = 1                 for modality_type, start_idx, end_idx in input_type_group:                    ...

[View in documentation](modular_glm4v.py_docs.md)

### `start_index`

Occurrences: 2

Context: ...          group = list(group)                     start_index = group[0][0]                     end_index = gro...

[View in documentation](modular_glm4v.py_docs.md)

### `sub_configs`

Occurrences: 5

Context: ...l.config     ```"""      model_type = "glm4v"     sub_configs = {"vision_config": Glm4vVisionConfig, "text_conf...

[View in documentation](modular_glm4v.py_docs.md)

### `t_idx`

Occurrences: 2

Context: ...                   )                          for t_idx in range(llm_grid_t):                            ...

[View in documentation](modular_glm4v.py_docs.md)

### `t_index`

Occurrences: 4

Context: ...                       )                          t_index = torch.arange(llm_grid_t).view(-1, 1).expand(-1,...

[View in documentation](modular_glm4v.py_docs.md)

### `target_h`

Occurrences: 2

Context: ...late target dimensions for each patch             target_h = torch.cat([image_shapes[i, 1].repeat(lengths[i]...

[View in documentation](modular_glm4v.py_docs.md)

### `target_w`

Occurrences: 2

Context: ...ce, dtype=torch.float32             )             target_w = torch.cat([image_shapes[i, 2].repeat(lengths[i]...

[View in documentation](modular_glm4v.py_docs.md)

### `temp_frames_hw`

Occurrences: 3

Context: ..._grid_thw -> [b, 3] -> [1, h, w] * frames         temp_frames_hw = []         for t, h, w in video_grid_thw:      ...

[View in documentation](modular_glm4v.py_docs.md)

### `temporal_patch_size`

Occurrences: 9

Context: ...size used for merging spatial dimensions.         temporal_patch_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_glm4v.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...{**text_inputs, **image_inputs, **videos_inputs}, tensor_type=return_tensors)   __all__ = [     "Glm4vConfig", ...

[View in documentation](modular_glm4v.py_docs.md)

### `text_config`

Occurrences: 12

Context: ... model_type = "glm4v_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](modular_glm4v.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](modular_glm4v.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...en2VLProcessorKwargs):     _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](modular_glm4v.py_docs.md)

### `text_len`

Occurrences: 2

Context: ...                    else:                         text_len = end_idx - start_idx                         llm...

[View in documentation](modular_glm4v.py_docs.md)

### `text_position_ids`

Occurrences: 3

Context: ... == 3 and position_ids.shape[0] == 4:             text_position_ids = position_ids[0]             position_ids = posi...

[View in documentation](modular_glm4v.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_glm4v.py_docs.md)

### `timestamp_sec`

Occurrences: 2

Context: ...idx in range(num_frames):                         timestamp_sec = selected_timestamps[frame_idx]                 ...

[View in documentation](modular_glm4v.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...NS from ...processing_utils import Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](modular_glm4v.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...gs(             Glm4vProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](modular_glm4v.py_docs.md)

### `tokens_per_second`

Occurrences: 2

Context: ...e frame is processed each second.                 tokens_per_second: This is a crucial parameter. It dictates how man...

[View in documentation](modular_glm4v.py_docs.md)

### `torch`

Occurrences: 172

Context: ...import Optional, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_glm4v.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional as F from torch....

[View in documentation](modular_glm4v.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...y as np import torch import torch.nn as nn import torch.nn.functional as F from torch.nn import LayerNorm  from ...acti...

[View in documentation](modular_glm4v.py_docs.md)

### `total_input_ids`

Occurrences: 5

Context: ... None or video_grid_thw is not None):             total_input_ids = input_ids             if attention_mask is None...

[View in documentation](modular_glm4v.py_docs.md)

### `total_seq`

Occurrences: 4

Context: ...        h_coords (torch.Tensor): Tensor of shape [total_seq] representing the h coordinate for each patch.   ...

[View in documentation](modular_glm4v.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...mension.     Example:      ```python     >>> from transformers import Glm4vVisionConfig, Glm4vVisionModel      >...

[View in documentation](modular_glm4v.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ima...

[View in documentation](modular_glm4v.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ertools from collections.abc import Callable from typing import Optional, Union  import numpy as np import...

[View in documentation](modular_glm4v.py_docs.md)

### `unique_timestamps`

Occurrences: 3

Context: ...ata.timestamps[::2]  # mrope                      unique_timestamps = []                     for idx in range(0, len(...

[View in documentation](modular_glm4v.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...dal_rotary_pos_emb(q, k, cos, sin, mrope_section, unsqueeze_dim=1):     """Applies Rotary Position Embedding with...

[View in documentation](modular_glm4v.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ....Linear(dim, context_dim, bias=bias)         self.up_proj = nn.Linear(dim, context_dim, bias=bias)         ...

[View in documentation](modular_glm4v.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_glm4v.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_glm4v.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          query_state...

[View in documentation](modular_glm4v.py_docs.md)

### `video_check_flg`

Occurrences: 5

Context: ...            input_token_type = []                 video_check_flg = False                 for token in input_tokens...

[View in documentation](modular_glm4v.py_docs.md)

### `video_counts`

Occurrences: 2

Context: ...age_counts = standalone_images.sum(dim=1)         video_counts = is_video_start.sum(dim=1)          return image...

[View in documentation](modular_glm4v.py_docs.md)

### `video_embeds`

Occurrences: 9

Context: ...id_thw = torch.cat(temp_frames_hw, dim=0)         video_embeds = self.visual(pixel_values_videos, grid_thw=flatt...

[View in documentation](modular_glm4v.py_docs.md)

### `video_end_token_id`

Occurrences: 9

Context: ...token index to encode the start of video.         video_end_token_id (`int`, *optional*, defaults to 151342):         ...

[View in documentation](modular_glm4v.py_docs.md)

### `video_features`

Occurrences: 5

Context: ...ures: Optional[torch.FloatTensor] = None,         video_features: Optional[torch.FloatTensor] = None,     ):      ...

[View in documentation](modular_glm4v.py_docs.md)

### `video_frame_num`

Occurrences: 5

Context: ...            llm_pos_ids_list = []                 video_frame_num = 1                 for modality_type, start_idx,...

[View in documentation](modular_glm4v.py_docs.md)

### `video_grid_thw`

Occurrences: 30

Context: ...d_thw: Optional[torch.LongTensor] = None,         video_grid_thw: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_glm4v.py_docs.md)

### `video_group_index`

Occurrences: 4

Context: ...      image_index, video_index = 0, 0             video_group_index = 0             attention_mask = attention_mask.t...

[View in documentation](modular_glm4v.py_docs.md)

### `video_index`

Occurrences: 11

Context: ...ds.device,             )             image_index, video_index = 0, 0             video_group_index = 0         ...

[View in documentation](modular_glm4v.py_docs.md)

### `video_level`

Occurrences: 2

Context: ...ideo tags (i.e. matching starts and ends)         video_level = torch.cumsum(is_video_start.int() - is_video_en...

[View in documentation](modular_glm4v.py_docs.md)

### `video_mask`

Occurrences: 2

Context: ...mbeds.device, inputs_embeds.dtype)             _, video_mask = self.get_placeholder_mask(input_ids, inputs_emb...

[View in documentation](modular_glm4v.py_docs.md)

### `video_metadata`

Occurrences: 7

Context: ...ot kwargs.get("return_metadata"):                 video_metadata = videos_inputs.pop("video_metadata")            ...

[View in documentation](modular_glm4v.py_docs.md)

### `video_nums`

Occurrences: 1

Context: ...pe `(batch_size, num_images_sample)`)             video_nums (`torch.LongTensor` of shape `(batch_size, num_vi...

[View in documentation](modular_glm4v.py_docs.md)

### `video_processor`

Occurrences: 5

Context: ...       The tokenizer is a required input.         video_processor ([`Glm4vVideoProcessor`], *optional*):           ...

[View in documentation](modular_glm4v.py_docs.md)

### `video_start_token_id`

Occurrences: 9

Context: ...d token index to encode the end of image.         video_start_token_id (`int`, *optional*, defaults to 151341):         ...

[View in documentation](modular_glm4v.py_docs.md)

### `video_structure`

Occurrences: 3

Context: ...ideo_grid_thw[video_index][0]                     video_structure = ""                      metadata = video_metada...

[View in documentation](modular_glm4v.py_docs.md)

### `video_token`

Occurrences: 5

Context: ...e_token") else tokenizer.image_token         self.video_token = "<|video|>" if not hasattr(tokenizer, "video_to...

[View in documentation](modular_glm4v.py_docs.md)

### `video_token_id`

Occurrences: 9

Context: ...used as placeholder for image embeddings.         video_token_id (`int`, *optional*):             Token index used...

[View in documentation](modular_glm4v.py_docs.md)

### `video_utils`

Occurrences: 1

Context: .....utils.generic import check_model_inputs from ...video_utils import VideoInput from ..glm4.modeling_glm4 impor...

[View in documentation](modular_glm4v.py_docs.md)

### `videos_inputs`

Occurrences: 6

Context: ... None          if videos is not None:             videos_inputs = self.video_processor(videos=videos, **output_kw...

[View in documentation](modular_glm4v.py_docs.md)

### `videos_kwargs`

Occurrences: 2

Context: ...rn_mm_token_type_ids": False,         },         "videos_kwargs": {"return_metadata": True},     }   class Glm4vP...

[View in documentation](modular_glm4v.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...      model_type = "glm4v"     base_config_key = "vision_config"      def __init__(         self,         depth=2...

[View in documentation](modular_glm4v.py_docs.md)

### `vision_infos`

Occurrences: 2

Context: ...> inputs = processor(text=[text], images=[image], vision_infos=[vision_infos])          >>> # Generate         >...

[View in documentation](modular_glm4v.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 151552):         ...

[View in documentation](modular_glm4v.py_docs.md)

### `w_coords`

Occurrences: 7

Context: ...elf, embeddings, lengths, image_shapes, h_coords, w_coords) -> torch.Tensor:         """         Forward pas...

[View in documentation](modular_glm4v.py_docs.md)

### `w_index`

Occurrences: 4

Context: ...-1, llm_grid_w).flatten()                         w_index = torch.arange(llm_grid_w).view(1, 1, -1).expand(...

[View in documentation](modular_glm4v.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...adata.fps is None:                         logger.warning_once(                             "SmolVLM requires fr...

[View in documentation](modular_glm4v.py_docs.md)

### `wpos_ids`

Occurrences: 8

Context: ...       hpos_ids = hpos_ids.flatten()              wpos_ids = torch.arange(w).unsqueeze(0).expand(h, -1)     ...

[View in documentation](modular_glm4v.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](modular_glm4v.py_docs.md)

