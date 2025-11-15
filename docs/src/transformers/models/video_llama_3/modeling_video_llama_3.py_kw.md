# Keywords: modeling_video_llama_3.py

**File**: `src/transformers/models/video_llama_3/modeling_video_llama_3.py`
**Keywords extracted**: 236

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...h.nn import LayerNorm  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...Output, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...eck_model_inputs from ..auto.modeling_auto import AutoModel from .configuration_video_llama_3 import VideoLla...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_AT...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `BoolTensor`

Occurrences: 6

Context: ...e,         video_compression_mask: Optional[torch.BoolTensor] = None,         cache_position: Optional[torch.L...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_video_llama_3.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `FloatTensor`

Occurrences: 39

Context: ...g.use_cache=True`):         Tuple of `tuple(torch.FloatTensor)` of length `config.n_layers`, with each tuple ha...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ... torch import torch.nn as nn from torch.nn import LayerNorm  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `LongTensor`

Occurrences: 42

Context: ...delOutput]:         r"""         grid_thw (`torch.LongTensor` of shape `(num_images_or_videos, 3)`):          ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([VideoLlama3VisionEncoderLayer(config) for _ in r...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3CausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class VideoLlama3CausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3Config`

Occurrences: 5

Context: ...utoModel from .configuration_video_llama_3 import VideoLlama3Config, VideoLlama3VisionConfig   class VideoLlama3Visio...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3ForConditionalGeneration`

Occurrences: 2

Context: ...tates: Optional[torch.FloatTensor] = None   class VideoLlama3ForConditionalGeneration(VideoLlama3PreTrainedModel, GenerationMixin):    ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3Model`

Occurrences: 3

Context: ...torch.FloatTensor] = None   @auto_docstring class VideoLlama3Model(VideoLlama3PreTrainedModel):     base_model_prefi...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3ModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class VideoLlama3ModelOutputWithPast(ModelOutput):     r"""     past_key_values (`Cach...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3PreTrainedModel`

Occurrences: 5

Context: ...dden_state=hidden_states)   @auto_docstring class VideoLlama3PreTrainedModel(PreTrainedModel):     config: VideoLlama3Config  ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3Projector`

Occurrences: 2

Context: ...tput(last_hidden_state=last_hidden_state)   class VideoLlama3Projector(nn.Module):     def __init__(self, config: VideoL...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3VisionAttention`

Occurrences: 3

Context: ...orig_k_dtype)     return q_embed, k_embed   class VideoLlama3VisionAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3VisionEmbeddings`

Occurrences: 3

Context: ...1)          return (emb.cos(), emb.sin())   class VideoLlama3VisionEmbeddings(nn.Module):     def __init__(self, config: VideoL...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3VisionEncoder`

Occurrences: 2

Context: ...dden_states          return hidden_states   class VideoLlama3VisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3VisionEncoderLayer`

Occurrences: 5

Context: ...         return attn_output, attn_weights   class VideoLlama3VisionEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3VisionMLP`

Occurrences: 2

Context: ...self.embed_dim)         return embeddings   class VideoLlama3VisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3VisionModel`

Occurrences: 2

Context: ...ue     _supports_attention_backend = True   class VideoLlama3VisionModel(VideoLlama3PreTrainedModel):     config: VideoLla...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `VideoLlama3VisionRotaryEmbedding`

Occurrences: 2

Context: ...ideoLlama3Config, VideoLlama3VisionConfig   class VideoLlama3VisionRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, dim: int, theta: float = 10000.0) -> None: ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `_expand_dict_for_generation`

Occurrences: 3

Context: ...)              return dict_to_expand          def _expand_dict_for_generation(dict_to_expand):             for key in dict_to_e...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `_expand_dict_for_generation_visual`

Occurrences: 2

Context: ...s], dim=0)             return result          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = mod...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `_expand_inputs_for_generation`

Occurrences: 1

Context: ...x          return image_nums, video_nums      def _expand_inputs_for_generation(         self,         expand_size: int = 1,     ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `_get_image_nums_and_video_nums`

Occurrences: 2

Context: ...os"] = None          return model_inputs      def _get_image_nums_and_video_nums(         self,         input_ids: Optional[torch....

[View in documentation](modeling_video_llama_3.py_docs.md)

### `_repeat_interleave_samples`

Occurrences: 8

Context: ... "video_compression_mask",         ]          def _repeat_interleave_samples(x, lengths, repeat_times):             samples = ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 1

Context: ...}     # Reference: fix gemma3 grad acc #37208     accepts_loss_kwargs = False     _can_compile_fullgraph = False      d...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `apply_rotary_pos_emb_vision`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def apply_rotary_pos_emb_vision(     q: torch.Tensor, k: torch.Tensor, cos: torch...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout      def forward(     ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `attention_interface`

Occurrences: 4

Context: ...alue_states.transpose(0, 1).unsqueeze(0)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `attention_mask`

Occurrences: 14

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `attn_outputs`

Occurrences: 3

Context: ..._states, value_states)             ]              attn_outputs, attn_weights = [], []             for q, k, v in...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `attn_weight`

Occurrences: 2

Context: ..., v in zip(*splits):                 attn_output, attn_weight = attention_interface(                     self, ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import ch...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...eTrainedModel):     config: VideoLlama3Config     base_model_prefix = "model"     input_modalities = ["image", "video...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...th each tuple having 2 tensors of shape         `(batch_size, num_heads, sequence_length, embed_size_per_head)...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `cache_position`

Occurrences: 11

Context: ..._mask: Optional[torch.BoolTensor] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...erNorm  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import check_model_inputs from ..auto.modeling_auto import AutoModel from ....

[View in documentation](modeling_video_llama_3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `cu_num_features`

Occurrences: 8

Context: ...k.sum(dim=1), video_mask.sum(dim=1)):             cu_num_features = 0             image_idx = start_image_idx      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 1

Context: ...        cu_seq_lens_q=cu_seqlens,                 cu_seq_lens_k=cu_seqlens,                 max_length_q=max_seql...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 1

Context: ...ning else self.attention_dropout,                 cu_seq_lens_q=cu_seqlens,                 cu_seq_lens_k=cu_seql...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `cu_seqlens`

Occurrences: 22

Context: ...elf,         hidden_states: torch.Tensor,         cu_seqlens: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `cu_seqlens_q`

Occurrences: 2

Context: ...owing factors:             #  - FA2 requires that cu_seqlens_q must have dtype int32             #  - torch.onnx...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...n hidden_states   @dataclass @auto_docstring(     custom_intro="""     Base class for VideoLLaMA3 outputs, with ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `dict_to_expand`

Occurrences: 24

Context: ...t          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = model_kwargs.get("...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...hidden_states)         return hidden_states   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `embed_dim`

Occurrences: 21

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.patch_size = co...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `embed_size_per_head`

Occurrences: 2

Context: ...        `(batch_size, num_heads, sequence_length, embed_size_per_head)`)          Contains pre-computed hidden-states (...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}     _can_compile_fullgraph = False      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...ngs for vision attention.         """         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...embeddings(pixel_values.type(self.dtype))         encoder_outputs: BaseModelOutput = self.encoder(             hidd...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `expand_size`

Occurrences: 11

Context: ...pand_inputs_for_generation(         self,         expand_size: int = 1,         is_encoder_decoder: bool = Fals...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `forward`

Occurrences: 11

Context: ...("inv_freq", inv_freq, persistent=False)      def forward(self, grid_thw, merge_sizes) -> tuple[torch.Tenso...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `from`

Occurrences: 21

Context: ...#           This file was automatically generated from src/transformers/models/video_llama_3/modular_vid...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_model = AutoModel.from_config(config.vision_config)         self.projector = Vi...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `get_image_features`

Occurrences: 5

Context: ...ch video feature.         """         return self.get_image_features(pixel_values_videos, video_grid_thw, video_merge_...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `get_input_embeddings`

Occurrences: 10

Context: ...ayer_norm_eps)          self.post_init()      def get_input_embeddings(self) -> VideoLlama3VisionEmbeddings:         ret...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...s.tolist())          return image_embeds      def get_placeholder_mask(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `get_video_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_video_features(         self,         pixel_values_videos: torch...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      # Ignore copy     @can_return_tuple ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `grid_thw`

Occurrences: 16

Context: ...nv_freq, persistent=False)      def forward(self, grid_thw, merge_sizes) -> tuple[torch.Tensor, torch.Tensor...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `head_dim`

Occurrences: 16

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ...f.config = config         self.embed_dim = config.hidden_size         self.patch_size = config.patch_size      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `hidden_states`

Occurrences: 72

Context: ...padding="valid",         )      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `hidden_states_chunks`

Occurrences: 2

Context: ...        merge_sizes: torch.Tensor,     ):         hidden_states_chunks = hidden_states.split(grid_thw.prod(dim=1).tolist...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `hpos_ids`

Occurrences: 8

Context: ...e_size in zip(grid_thw, merge_sizes):             hpos_ids = torch.arange(h).unsqueeze(1).expand(-1, w)     ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `image_embeds`

Occurrences: 13

Context: ... ratio of each image feature.         """         image_embeds = self.vision_model(             pixel_values=pix...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `image_features`

Occurrences: 5

Context: ...        inputs_embeds: torch.FloatTensor,         image_features: Optional[torch.FloatTensor] = None,         vide...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `image_grid_thw`

Occurrences: 28

Context: ...         pixel_values: torch.FloatTensor,         image_grid_thw: torch.LongTensor,         image_merge_sizes: tor...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `image_idx`

Occurrences: 6

Context: ...=1)):             cu_num_features = 0             image_idx = start_image_idx             while image_idx < l...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `image_mask`

Occurrences: 5

Context: ...s_embeds.device, inputs_embeds.dtype)             image_mask, _ = self.get_placeholder_mask(                 i...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `image_merge_sizes`

Occurrences: 20

Context: ...        image_grid_thw: torch.LongTensor,         image_merge_sizes: torch.LongTensor,     ):         """         Enc...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `image_nums`

Occurrences: 8

Context: ... in the vocabulary.          Returns:             image_nums (`torch.LongTensor` of shape `(batch_size, num_im...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The tensors corre...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `in_hidden_size`

Occurrences: 2

Context: ...nfig) -> None:         super().__init__()         in_hidden_size = config.vision_config.hidden_size         out_hi...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ...  def get_placeholder_mask(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.F...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...oLlama3Config     base_model_prefix = "model"     input_modalities = ["image", "video", "text"]     supports_gradien...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `inputs_embeds`

Occurrences: 43

Context: ...elf,         input_ids: torch.LongTensor,         inputs_embeds: torch.FloatTensor,         image_features: Optio...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `interface`

Occurrences: 1

Context: ...the processor to avoid unpredictable impacts from interface modifications.          Args:             input_i...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `inv_freq`

Occurrences: 7

Context: ... VideoLlama3VisionRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...f" {self.num_heads})."             )         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...      self,         expand_size: int = 1,         is_encoder_decoder: bool = False,         input_ids: Optional[torch....

[View in documentation](modeling_video_llama_3.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...ion             dtype=grid_thw.dtype if torch.jit.is_tracing() else torch.int32,         )         cu_seqlens ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `k_embed`

Occurrences: 4

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     q_embed ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...   )         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `language_model`

Occurrences: 9

Context: ...ector = VideoLlama3Projector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `last_hidden_state`

Occurrences: 12

Context: ...gs,             )          return BaseModelOutput(last_hidden_state=hidden_states)   @auto_docstring class VideoLlama...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.self_attn = VideoLlama3VisionAttent...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...onversion_mapping = {}     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...edModel):     config: VideoLlama3VisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(image_mask, image_embeds)          video_embeds =...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `max_grid_thw`

Occurrences: 2

Context: ...      pos_ids = torch.cat(pos_ids, dim=0)         max_grid_thw = grid_thw[:, 1:].max()          seq = torch.aran...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `max_length_k`

Occurrences: 1

Context: ...         max_length_q=max_seqlen,                 max_length_k=max_seqlen,                 is_causal=False,     ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `max_length_q`

Occurrences: 1

Context: ...        cu_seq_lens_k=cu_seqlens,                 max_length_q=max_seqlen,                 max_length_k=max_seql...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `max_seqlen`

Occurrences: 3

Context: ...seqlens for variable length attention             max_seqlen = (cu_seqlens[1:] - cu_seqlens[:-1]).max()       ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `merge_size`

Occurrences: 18

Context: ...sor]:         pos_ids = []         for (t, h, w), merge_size in zip(grid_thw, merge_sizes):             hpos_i...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `merge_sizes`

Occurrences: 11

Context: ...ersistent=False)      def forward(self, grid_thw, merge_sizes) -> tuple[torch.Tensor, torch.Tensor]:         po...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `model_kwargs`

Occurrences: 16

Context: ...ids: Optional[torch.LongTensor] = None,         **model_kwargs,     ) -> tuple[torch.LongTensor, dict[str, Any]]...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...ils.generic import check_model_inputs from ..auto.modeling_auto import AutoModel from .configuration_video_llama_...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput from ...model...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.video_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...e of `tuple(torch.FloatTensor)` of length `config.n_layers`, with each tuple having 2 tensors of shape      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...=-1)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `n_video_tokens`

Occurrences: 2

Context: ...{image_features.shape[0]}"             )          n_video_tokens = special_video_mask.sum()         special_video_...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_heads`

Occurrences: 11

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Vid...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_image_features`

Occurrences: 4

Context: ...       if image_grid_thw is not None:             num_image_features = image_grid_thw.prod(dim=1) // (image_merge_size...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...rt_image_idx, start_video_idx = 0, 0          for num_image_tokens, num_video_tokens in zip(image_mask.sum(dim=1), v...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_images`

Occurrences: 7

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):                 The temporal, ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_images_features`

Occurrences: 2

Context: ...tional*):         A `torch.FloatTensor` of size `(num_images_features, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_images_or_videos`

Occurrences: 5

Context: ...            cu_seqlens (`torch.Tensor` of shape `(num_images_or_videos + 1,)`):                 The cumulative sequence ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_images_sample`

Occurrences: 1

Context: ...e_nums (`torch.LongTensor` of shape `(batch_size, num_images_sample)`)             video_nums (`torch.LongTensor` of ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...s (`tuple(torch.Tensor, torch.Tensor)` of shape `(num_patches, head_dim // 2)`):                 The cosine and...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_video_features`

Occurrences: 12

Context: ...tional*):         A `torch.FloatTensor` of size `(num_video_features, hidden_size)`.         video_hidden_states of th...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_video_tokens`

Occurrences: 3

Context: ...t_video_idx = 0, 0          for num_image_tokens, num_video_tokens in zip(image_mask.sum(dim=1), video_mask.sum(dim=...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_videos`

Occurrences: 6

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `num_videos_sample`

Occurrences: 1

Context: ...o_nums (`torch.LongTensor` of shape `(batch_size, num_videos_sample)`)         """         image_token_id = self.conf...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `orig_k_dtype`

Occurrences: 2

Context: ...or, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q.float(), k.float()     cos...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `orig_q_dtype`

Occurrences: 2

Context: ...ensor ) -> tuple[torch.Tensor, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `out_hidden_size`

Occurrences: 4

Context: ...n_size = config.vision_config.hidden_size         out_hidden_size = config.text_config.hidden_size         self.rea...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `past_key_values`

Occurrences: 20

Context: ...EncoderLayer"]     _skip_keys_device_placement = "past_key_values"     _supports_flash_attn = True     _supports_sd...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `patch_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...annels, self.patch_size, self.patch_size)         patch_embeds = self.patch_embedding(hidden_states)         emb...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ... self.embed_dim = config.hidden_size         self.patch_size = config.patch_size          self.patch_embedding...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `pixel_unshuffle`

Occurrences: 2

Context: ...  return self.embeddings.patch_embedding      def pixel_unshuffle(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...g: VideoLlama3VisionConfig     main_input_name = "pixel_values"     input_modalities = "image"     _can_record_o...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `pixel_values_videos`

Occurrences: 18

Context: ...    def get_video_features(         self,         pixel_values_videos: torch.FloatTensor,         video_grid_thw: torch...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `pos_ids`

Occurrences: 5

Context: ...es) -> tuple[torch.Tensor, torch.Tensor]:         pos_ids = []         for (t, h, w), merge_size in zip(gri...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `position_embeddings`

Occurrences: 14

Context: ...Tensor,         cu_seqlens: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         **kwa...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...en_size, eps=config.layer_norm_eps)          self.post_init()      def get_input_embeddings(self) -> VideoLla...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...r = VideoLlama3VisionEncoder(config)         self.post_layernorm = LayerNorm(config.hidden_size, eps=config.layer_...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.video_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `q_embed`

Occurrences: 4

Context: ...queeze(-2).float(), sin.unsqueeze(-2).float()     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `query_states`

Occurrences: 7

Context: ...      seq_length = hidden_states.shape[0]         query_states = self.q_proj(hidden_states).view(seq_length, sel...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, dim: int, theta: float =...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `repeat_args`

Occurrences: 2

Context: ...    samples = torch.split(x, lengths)             repeat_args = [repeat_times] + [1] * (x.dim() - 1)           ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `repeat_interleave`

Occurrences: 4

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...t: float = 0.0,     **kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_state...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `repeat_times`

Occurrences: 9

Context: ...       def _repeat_interleave_samples(x, lengths, repeat_times):             samples = torch.split(x, lengths)  ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...       merge_sizes=image_merge_sizes,             return_dict=True,         ).last_hidden_state         image_e...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `rotary_pos_emb`

Occurrences: 5

Context: ...mb_full = torch.outer(seq, self.inv_freq)         rotary_pos_emb = rotary_pos_emb_full[pos_ids].flatten(1)        ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `rotary_pos_emb_full`

Occurrences: 2

Context: ...v_freq.device, dtype=self.inv_freq.dtype)         rotary_pos_emb_full = torch.outer(seq, self.inv_freq)         rotary_...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...ous()      return attn_output, attn_weights   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `second_per_grid_t`

Occurrences: 1

Context: ...ge_grid_thw, pixel_values_videos, video_grid_thw, second_per_grid_t         # pixel_values.shape[0] is sum(seqlen_ima...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.self_attn = VideoLlama3VisionAttention(config=config)      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...`):                 Input to the layer of shape `(seq_len, embed_dim)`.             cu_seqlens (`torch.Tens...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...eddings for vision attention.         """         seq_length = hidden_states.shape[0]         query_states = s...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `seqlen_images`

Occurrences: 1

Context: ...per_grid_t         # pixel_values.shape[0] is sum(seqlen_images for samples)         # image_grid_thw.shape[0] is...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...tensors of shape         `(batch_size, num_heads, sequence_length, embed_size_per_head)`)          Contains pre-com...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `special_image_mask`

Occurrences: 9

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `special_video_mask`

Occurrences: 9

Context: ...age_mask = special_image_mask.all(-1)             special_video_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `split_sizes`

Occurrences: 2

Context: ...ge_embeds = self.projector(image_embeds)          split_sizes = image_grid_thw.prod(dim=1) // (image_merge_size...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `start_image_idx`

Occurrences: 4

Context: ...          image_nums, video_nums = [], []         start_image_idx, start_video_idx = 0, 0          for num_image_to...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `start_video_idx`

Occurrences: 4

Context: ...ums, video_nums = [], []         start_image_idx, start_video_idx = 0, 0          for num_image_tokens, num_video_t...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...input_modalities = ["image", "video", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["VideoLlama3Visio...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...nfig.hidden_size         out_hidden_size = config.text_config.hidden_size         self.readout = nn.Sequential(...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...orch.cat(outputs, dim=0)      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `torch`

Occurrences: 203

Context: ...s from typing import Any, Optional, Union  import torch import torch.nn as nn from torch.nn import LayerN...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ... import Any, Optional, Union  import torch import torch.nn as nn from torch.nn import LayerNorm  from ...act...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `use_cache`

Occurrences: 13

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `value_states`

Occurrences: 7

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `video_compression_mask`

Occurrences: 20

Context: ...sizes: Optional[torch.LongTensor] = None,         video_compression_mask: Optional[torch.BoolTensor] = None,         cache...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `video_embeds`

Occurrences: 10

Context: ...masked_scatter(image_mask, image_embeds)          video_embeds = None         if pixel_values_videos is not None...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `video_features`

Occurrences: 5

Context: ...ures: Optional[torch.FloatTensor] = None,         video_features: Optional[torch.FloatTensor] = None,     ):      ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `video_grid_thw`

Occurrences: 27

Context: ...  pixel_values_videos: torch.FloatTensor,         video_grid_thw: torch.LongTensor,         video_merge_sizes: tor...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `video_hidden_states`

Occurrences: 9

Context: ...r and after projecting the last hidden state.     video_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `video_idx`

Occurrences: 6

Context: ..._idx              cu_num_features = 0             video_idx = start_video_idx             while video_idx < l...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `video_mask`

Occurrences: 5

Context: ...sion_mask.to(video_embeds.device)]             _, video_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `video_merge_sizes`

Occurrences: 22

Context: ...        video_grid_thw: torch.LongTensor,         video_merge_sizes: torch.LongTensor,     ):         """         Enc...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `video_nums`

Occurrences: 10

Context: ...pe `(batch_size, num_images_sample)`)             video_nums (`torch.LongTensor` of shape `(batch_size, num_vi...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `video_token_id`

Occurrences: 6

Context: ...dings()(                 torch.tensor(self.config.video_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...uper().__init__()         in_hidden_size = config.vision_config.hidden_size         out_hidden_size = config.text...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `vision_model`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.vision_model = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `visual_keys`

Occurrences: 2

Context: ...          return input_ids, model_kwargs          visual_keys = [             "pixel_values",             "imag...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_video_llama_3.py_docs.md)

### `wpos_ids`

Occurrences: 8

Context: ...       hpos_ids = hpos_ids.flatten()              wpos_ids = torch.arange(w).unsqueeze(0).expand(h, -1)     ...

[View in documentation](modeling_video_llama_3.py_docs.md)

