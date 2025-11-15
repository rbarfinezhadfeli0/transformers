# Keywords: modeling_florence2.py

**File**: `src/transformers/models/florence2/modeling_florence2.py`
**Keywords extracted**: 237

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...ch.nn.functional as F  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_florence2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ... Seq2SeqModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_florence2.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...e, is_torch_available, logging from ..auto import AutoModel from .configuration_florence2 import Florence2Con...

[View in documentation](modeling_florence2.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, Florence2ForConditionalGeneration          >>> m...

[View in documentation](modeling_florence2.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_florence2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ... License. import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_florence2.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_florence2.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...Output):     r"""     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2Config`

Occurrences: 8

Context: ...rt AutoModel from .configuration_florence2 import Florence2Config, Florence2VisionConfig   if is_torch_available():...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2ForConditionalGeneration`

Occurrences: 4

Context: ...ing, detection, and segmentation.     """ ) class Florence2ForConditionalGeneration(Florence2PreTrainedModel, GenerationMixin):     _...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2Model`

Occurrences: 3

Context: ...ing, detection, and segmentation.     """ ) class Florence2Model(Florence2PreTrainedModel):     _checkpoint_conver...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2MultiModalProjector`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Florence2MultiModalProjector(nn.Module):     def __init__(self, config: Floren...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2PreTrainedModel`

Occurrences: 4

Context: ...FloatTensor, ...]] = None   @auto_docstring class Florence2PreTrainedModel(PreTrainedModel):     config: Florence2Config    ...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2Seq2SeqLMOutput`

Occurrences: 3

Context: ...speed up sequential     decoding.     """ ) class Florence2Seq2SeqLMOutput(Seq2SeqLMOutput):     r"""     loss (`torch.Float...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2Seq2SeqModelOutput`

Occurrences: 3

Context: ...speed up sequential     decoding.     """ ) class Florence2Seq2SeqModelOutput(Seq2SeqModelOutput):     r"""     image_hidden_st...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionBackbone`

Occurrences: 3

Context: ..._compile_fullgraph = True   @auto_docstring class Florence2VisionBackbone(Florence2VisionPreTrainedModel):     def __init__...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionBlock`

Occurrences: 2

Context: ...ght, width)          return hidden_states   class Florence2VisionBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionChannelAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class Florence2VisionChannelAttention(nn.Module):     def __init__(self, config: Floren...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionChannelBlock`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Florence2VisionChannelBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionConvEmbed`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Florence2VisionConvEmbed(nn.Module):     """Image to Patch Embedding"""   ...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionDropPath`

Occurrences: 5

Context: ...p_prob) * random_tensor     return output   class Florence2VisionDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionLearnedAbsolutePositionEmbedding2D`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class Florence2VisionLearnedAbsolutePositionEmbedding2D(nn.Module):     """     This module learns positi...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionMLP`

Occurrences: 3

Context: ...d[0:len_seq, :]         return pos_embeds   class Florence2VisionMLP(nn.Module):     def __init__(self, config: Floren...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionPositionalEmbeddingCosine1D`

Occurrences: 2

Context: ...ues.shape[0], 1, 1, 1)         return pos   class Florence2VisionPositionalEmbeddingCosine1D(nn.Module):     """     This module generates 1D ...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionPreTrainedModel`

Occurrences: 3

Context: ...     return hidden_states   @auto_docstring class Florence2VisionPreTrainedModel(PreTrainedModel):     config_class = Florence2Vis...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionSpatialBlock`

Occurrences: 2

Context: ... embed_dim)          return hidden_states   class Florence2VisionSpatialBlock(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_florence2.py_docs.md)

### `Florence2VisionWindowAttention`

Occurrences: 2

Context: ...ght, width)          return hidden_states   class Florence2VisionWindowAttention(nn.Module):     def __init__(self, config: Floren...

[View in documentation](modeling_florence2.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import Seq2SeqLMOutput, ...

[View in documentation](modeling_florence2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Microsoft and the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_florence2.py_docs.md)

### `Image`

Occurrences: 5

Context: ...class Florence2VisionConvEmbed(nn.Module):     """Image to Patch Embedding"""      def __init__(self, con...

[View in documentation](modeling_florence2.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...e_norm else self.embed_dim         self.norm = nn.LayerNorm(dim_norm)      def forward(self, hidden_states: t...

[View in documentation](modeling_florence2.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_florence2.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ... convs.append(conv_embed)              block = nn.ModuleList(                 Florence2VisionBlock(           ...

[View in documentation](modeling_florence2.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_florence2.py_docs.md)

### `Seq2SeqLMOutput`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import Seq2SeqLMOutput, Seq2SeqModelOutput from ...modeling_utils import...

[View in documentation](modeling_florence2.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     image_hidden_states (`torch.FloatTensor`, *...

[View in documentation](modeling_florence2.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_avail...

[View in documentation](modeling_florence2.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_florence2.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ... if len_seq > self.max_seq_len:             raise ValueError(f"Maximum sequence length {self.max_seq_len}, got...

[View in documentation](modeling_florence2.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_florence2.py_docs.md)

### `_prepare_encoder_decoder_kwargs_for_generation`

Occurrences: 2

Context: ... image_features=image_features         )      def _prepare_encoder_decoder_kwargs_for_generation(         self,         inputs_tensor: torch.Tenso...

[View in documentation](modeling_florence2.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_florence2.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...config         self.activation_fn = ACT2FN[config.activation_function]         self.fc1 = nn.Linear(config.embed_dim[st...

[View in documentation](modeling_florence2.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...annel-to-channel attention within groups:         attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_florence2.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_florence2.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_florence2.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_florence2.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_available, logging fr...

[View in documentation](modeling_florence2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...nd = False     config_class = Florence2Config     base_model_prefix = "model"   @auto_docstring(     custom_intro="""...

[View in documentation](modeling_florence2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...e(**inputs, max_length=100)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_florence2.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...rward(self, hidden_states: torch.Tensor):         batch_size, num_tokens, hidden_size = hidden_states.shape   ...

[View in documentation](modeling_florence2.py_docs.md)

### `block_idx`

Occurrences: 3

Context: ...        spatial_drop_path_rate=dpr[depth_offset + block_idx * 2],                     channel_drop_path_rate=...

[View in documentation](modeling_florence2.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,     ) -> Unio...

[View in documentation](modeling_florence2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...l as F  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_florence2.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_available, logging from ..auto import A...

[View in documentation](modeling_florence2.py_docs.md)

### `channel_attn`

Occurrences: 2

Context: ...yerNorm(config.embed_dim[stage_idx])         self.channel_attn = Florence2VisionChannelAttention(config=config, ...

[View in documentation](modeling_florence2.py_docs.md)

### `channel_block`

Occurrences: 2

Context: ...te=spatial_drop_path_rate,         )         self.channel_block = Florence2VisionChannelBlock(             config...

[View in documentation](modeling_florence2.py_docs.md)

### `channel_drop_path_rate`

Occurrences: 3

Context: ...t,         spatial_drop_path_rate: float,         channel_drop_path_rate: float,     ):         super().__init__()        ...

[View in documentation](modeling_florence2.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "A green car parked in front of...

[View in documentation](modeling_florence2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...# limitations under the License. import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_florence2.py_docs.md)

### `column_embeddings`

Occurrences: 2

Context: ...bedding(num_pos, embedding_dim // 2)         self.column_embeddings = nn.Embedding(num_pos, embedding_dim - (embeddin...

[View in documentation](modeling_florence2.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...rence2VisionPreTrainedModel(PreTrainedModel):     config_class = Florence2VisionConfig     main_input_name = "pi...

[View in documentation](modeling_florence2.py_docs.md)

### `conv_embed`

Occurrences: 2

Context: ... stage_idx in range(self.num_stages):             conv_embed = Florence2VisionConvEmbed(                 confi...

[View in documentation](modeling_florence2.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...ttentions=decoder_outputs.attentions,             cross_attentions=decoder_outputs.cross_attentions,             enc...

[View in documentation](modeling_florence2.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ... image_features   @dataclass @auto_docstring(     custom_intro="""     Base class for Florence-2 base model's ou...

[View in documentation](modeling_florence2.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_florence2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_florence2.py_docs.md)

### `decoder_attention_mask`

Occurrences: 5

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modeling_florence2.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_florence2.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_florence2.py_docs.md)

### `decoder_input_ids`

Occurrences: 10

Context: ...tion_mask: Optional[torch.Tensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modeling_florence2.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 6

Context: ..._mask: Optional[torch.LongTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_florence2.py_docs.md)

### `decoder_outputs`

Occurrences: 6

Context: ...oder_input_ids *= decoder_start_token_id          decoder_outputs = self.language_model.decoder(             input_...

[View in documentation](modeling_florence2.py_docs.md)

### `decoder_start_token_id`

Occurrences: 6

Context: ...        if decoder_input_ids is None:             decoder_start_token_id = self.config.text_config.decoder_start_token_id ...

[View in documentation](modeling_florence2.py_docs.md)

### `depth_offset`

Occurrences: 4

Context: ...e, sum(config.depths) * 2, device="cpu")]         depth_offset = 0          convs = []         blocks = []      ...

[View in documentation](modeling_florence2.py_docs.md)

### `dim_in`

Occurrences: 7

Context: ....__init__()          self.config = config         dim_in = config.embed_dim[stage_idx]          self.conv1...

[View in documentation](modeling_florence2.py_docs.md)

### `dim_norm`

Occurrences: 2

Context: ...         padding=self.padding,         )          dim_norm = self.in_channels if self.pre_norm else self.emb...

[View in documentation](modeling_florence2.py_docs.md)

### `drop_path`

Occurrences: 2

Context: ...rch   logger = logging.get_logger(__name__)   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, trai...

[View in documentation](modeling_florence2.py_docs.md)

### `drop_path_rate`

Occurrences: 13

Context: ...nce2VisionConfig,         stage_idx: int,         drop_path_rate: float,     ):         super().__init__()        ...

[View in documentation](modeling_florence2.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...er(__name__)   def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_florence2.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...te(0, 3, 1, 2)         return hidden_states   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_florence2.py_docs.md)

### `embed_dim`

Occurrences: 52

Context: ...ings         embedding_dim = config.vision_config.embed_dim[-1]         self.row_embeddings = nn.Embedding(nu...

[View in documentation](modeling_florence2.py_docs.md)

### `embedding_dim`

Occurrences: 4

Context: ...fig.vision_config.max_position_embeddings         embedding_dim = config.vision_config.embed_dim[-1]         self...

[View in documentation](modeling_florence2.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...der_hidden_states=encoder_outputs[0],             encoder_attention_mask=attention_mask,             past_key_values=past_...

[View in documentation](modeling_florence2.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,             image_hid...

[View in documentation](modeling_florence2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 4

Context: ...ttention_mask=decoder_attention_mask,             encoder_hidden_states=encoder_outputs[0],             encoder_attention...

[View in documentation](modeling_florence2.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_florence2.py_docs.md)

### `encoder_outputs`

Occurrences: 10

Context: ...beds: Optional[torch.FloatTensor] = None,         encoder_outputs: Optional[list[torch.FloatTensor]] = None,       ...

[View in documentation](modeling_florence2.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_florence2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_florence2.py_docs.md)

### `forward`

Occurrences: 15

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_florence2.py_docs.md)

### `from`

Occurrences: 18

Context: ...#           This file was automatically generated from src/transformers/models/florence2/modular_florenc...

[View in documentation](modeling_florence2.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...r(config)         self.language_model = AutoModel.from_config(config.text_config)         self.post_init()     ...

[View in documentation](modeling_florence2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...    >>> model = Florence2ForConditionalGeneration.from_pretrained("florence-community/Florence-2-large")         >>...

[View in documentation](modeling_florence2.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs, max_length=100)       ...

[View in documentation](modeling_florence2.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...         model_input_name: Optional[str],         generation_config,     ) -> dict[str, Any]:         # override to h...

[View in documentation](modeling_florence2.py_docs.md)

### `get_decoder`

Occurrences: 4

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model.get_dec...

[View in documentation](modeling_florence2.py_docs.md)

### `get_encoder`

Occurrences: 4

Context: ..._values is not None else None,         )      def get_encoder(self):         return self.language_model.get_enc...

[View in documentation](modeling_florence2.py_docs.md)

### `get_image_features`

Occurrences: 5

Context: ...return self.language_model.get_decoder()      def get_image_features(self, pixel_values: torch.Tensor, **kwargs):     ...

[View in documentation](modeling_florence2.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...ig.text_config)         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_florence2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   def drop_path(input: torch.Tensor, dr...

[View in documentation](modeling_florence2.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_florence2.py_docs.md)

### `get_placeholder_mask`

Occurrences: 5

Context: ...ge_features)         return image_embeds      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_florence2.py_docs.md)

### `get_sinusoid_embeddings`

Occurrences: 2

Context: ...len, self.embed_dim))         sine, cosine = self.get_sinusoid_embeddings(             max_positions=self.max_seq_len,     ...

[View in documentation](modeling_florence2.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ...ings(max_positions: int, embed_dim: int):         half_dim = embed_dim // 2         emb = math.log(10000) / ...

[View in documentation](modeling_florence2.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...f.num_heads = config.num_heads[stage_idx]         head_dim = self.dim // self.num_heads         self.scale =...

[View in documentation](modeling_florence2.py_docs.md)

### `height_values`

Occurrences: 2

Context: ...arange(width, device=pixel_values.device)         height_values = torch.arange(height, device=pixel_values.device...

[View in documentation](modeling_florence2.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...s: torch.Tensor):         batch_size, num_tokens, hidden_size = hidden_states.shape          # Reshape for grou...

[View in documentation](modeling_florence2.py_docs.md)

### `hidden_states`

Occurrences: 135

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_florence2.py_docs.md)

### `image_embeds`

Occurrences: 2

Context: ...self.vision_tower(pixel_values, **kwargs)         image_embeds = self.multi_modal_projector(image_features)     ...

[View in documentation](modeling_florence2.py_docs.md)

### `image_features`

Occurrences: 32

Context: ...ingCosine1D(config=config)      def forward(self, image_features):         position_features = image_features + se...

[View in documentation](modeling_florence2.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...2SeqModelOutput(Seq2SeqModelOutput):     r"""     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_florence2.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_features...

[View in documentation](modeling_florence2.py_docs.md)

### `image_position_embed`

Occurrences: 2

Context: ...ayerNorm(self.vision_projection_dim)         self.image_position_embed = Florence2VisionLearnedAbsolutePositionEmbedding...

[View in documentation](modeling_florence2.py_docs.md)

### `image_proj_norm`

Occurrences: 2

Context: ...f.vision_projection_dim, bias=False)         self.image_proj_norm = nn.LayerNorm(self.vision_projection_dim)       ...

[View in documentation](modeling_florence2.py_docs.md)

### `image_projection`

Occurrences: 2

Context: ... config.vision_config.projection_dim         self.image_projection = nn.Linear(self.vision_embedding_dim, self.visio...

[View in documentation](modeling_florence2.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_florence2.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ..._size = config.patch_size[stage_idx]         self.in_channels = config.in_channels if stage_idx == 0 else confi...

[View in documentation](modeling_florence2.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...beds      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_florence2.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...onConfig     main_input_name = "pixel_values"     input_modalities = "image"     _supports_sdpa = True     _supports...

[View in documentation](modeling_florence2.py_docs.md)

### `inputs_embeds`

Occurrences: 45

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_florence2.py_docs.md)

### `inputs_tensor`

Occurrences: 3

Context: ...oder_kwargs_for_generation(         self,         inputs_tensor: torch.Tensor,         model_kwargs,         mode...

[View in documentation](modeling_florence2.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...proj = nn.Linear(self.dim, self.dim)         self.is_causal = False      def forward(self, hidden_states: tor...

[View in documentation](modeling_florence2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...sformersKwargs, auto_docstring, can_return_tuple, is_torch_available, logging from ..auto import AutoModel from .confi...

[View in documentation](modeling_florence2.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_florence2.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...channels,             self.embed_dim,             kernel_size=self.patch_size,             stride=self.stride, ...

[View in documentation](modeling_florence2.py_docs.md)

### `language_model`

Occurrences: 11

Context: ...Florence2MultiModalProjector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_florence2.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...  return Florence2Seq2SeqModelOutput(             last_hidden_state=decoder_outputs.last_hidden_state,             pa...

[View in documentation](modeling_florence2.py_docs.md)

### `len_seq`

Occurrences: 4

Context: ...eq_embeds: torch.Tensor) -> torch.Tensor:         len_seq = seq_embeds.size(1)         if len_seq > self.ma...

[View in documentation](modeling_florence2.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ..._mapping = {}     _tied_weights_keys = {         "lm_head.weight": "model.language_model.shared.weight",   ...

[View in documentation](modeling_florence2.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_florence2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_florence2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...el):     config_class = Florence2VisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_florence2.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_florence2.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...  )                 inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)              ...

[View in documentation](modeling_florence2.py_docs.md)

### `math`

Occurrences: 2

Context: ...sions and # limitations under the License. import math from collections.abc import Callable from datacla...

[View in documentation](modeling_florence2.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_length=100)         >>> processor.batch_decode(generate_...

[View in documentation](modeling_florence2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...__init__()         num_pos = config.vision_config.max_position_embeddings         embedding_dim = config.vision_config.embe...

[View in documentation](modeling_florence2.py_docs.md)

### `max_positions`

Occurrences: 3

Context: ...osine = self.get_sinusoid_embeddings(             max_positions=self.max_seq_len,             embed_dim=self.embe...

[View in documentation](modeling_florence2.py_docs.md)

### `max_seq_len`

Occurrences: 5

Context: ...= config.vision_config.embed_dim[-1]         self.max_seq_len = config.vision_config.max_temporal_embeddings   ...

[View in documentation](modeling_florence2.py_docs.md)

### `max_temporal_embeddings`

Occurrences: 1

Context: ...]         self.max_seq_len = config.vision_config.max_temporal_embeddings         pos_idx_to_embed = torch.empty((self.max_...

[View in documentation](modeling_florence2.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...ge_idx], int(config.embed_dim[stage_idx] * config.mlp_ratio))         self.fc2 = nn.Linear(int(config.embed_d...

[View in documentation](modeling_florence2.py_docs.md)

### `model_input_name`

Occurrences: 2

Context: ...nsor: torch.Tensor,         model_kwargs,         model_input_name: Optional[str],         generation_config,     ) ...

[View in documentation](modeling_florence2.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_florence2.py_docs.md)

### `model_kwargs`

Occurrences: 8

Context: ...elf,         inputs_tensor: torch.Tensor,         model_kwargs,         model_input_name: Optional[str],        ...

[View in documentation](modeling_florence2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import Seq2SeqLMOutput, Seq2SeqModelOutput from ....

[View in documentation](modeling_florence2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...mport Seq2SeqLMOutput, Seq2SeqModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_florence2.py_docs.md)

### `multi_modal_projector`

Occurrences: 4

Context: ...ckbone(config=config.vision_config)          self.multi_modal_projector = Florence2MultiModalProjector(config)         se...

[View in documentation](modeling_florence2.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_florence2.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_florence2.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_florence2.py_docs.md)

### `num_groups`

Occurrences: 6

Context: ...embed_dim[stage_idx]         self.groups = config.num_groups[stage_idx]         self.qkv = nn.Linear(self.dim,...

[View in documentation](modeling_florence2.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...elf.window_size = config.window_size         self.num_heads = config.num_heads[stage_idx]         head_dim = ...

[View in documentation](modeling_florence2.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_image_tokens, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_florence2.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...(`torch.Tensor`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         ...

[View in documentation](modeling_florence2.py_docs.md)

### `num_pos`

Occurrences: 3

Context: ...rence2Config):         super().__init__()         num_pos = config.vision_config.max_position_embeddings   ...

[View in documentation](modeling_florence2.py_docs.md)

### `num_stages`

Occurrences: 5

Context: ... self.num_groups = config.num_groups         self.num_stages = len(self.embed_dim)          if not (self.num_s...

[View in documentation](modeling_florence2.py_docs.md)

### `num_tokens`

Occurrences: 4

Context: ...hidden_states: torch.Tensor):         batch_size, num_tokens, hidden_size = hidden_states.shape          # Res...

[View in documentation](modeling_florence2.py_docs.md)

### `num_tokens_per_window`

Occurrences: 3

Context: ... V for each window         num_windows_per_batch, num_tokens_per_window, embed_dim = windowed_hidden_states.shape        ...

[View in documentation](modeling_florence2.py_docs.md)

### `num_windows_per_batch`

Occurrences: 3

Context: ...       # Generate Q, K, V for each window         num_windows_per_batch, num_tokens_per_window, embed_dim = windowed_hidd...

[View in documentation](modeling_florence2.py_docs.md)

### `output_attentions`

Occurrences: 16

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_florence2.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_florence2.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...th % self.window_size) % self.window_size         pad_bottom = (self.window_size - height % self.window_size) ...

[View in documentation](modeling_florence2.py_docs.md)

### `pad_left`

Occurrences: 2

Context: ...ape          # Pad the input if necessary         pad_left = pad_top = 0         pad_right = (self.window_si...

[View in documentation](modeling_florence2.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ... necessary         pad_left = pad_top = 0         pad_right = (self.window_size - width % self.window_size) %...

[View in documentation](modeling_florence2.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...  def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_florence2.py_docs.md)

### `pad_top`

Occurrences: 2

Context: ...  # Pad the input if necessary         pad_left = pad_top = 0         pad_right = (self.window_size - width...

[View in documentation](modeling_florence2.py_docs.md)

### `padded_height`

Occurrences: 4

Context: ...left, pad_right, pad_top, pad_bottom))         _, padded_height, padded_width, _ = hidden_states.shape          #...

[View in documentation](modeling_florence2.py_docs.md)

### `padded_width`

Occurrences: 4

Context: ..., pad_top, pad_bottom))         _, padded_height, padded_width, _ = hidden_states.shape          # Partition inp...

[View in documentation](modeling_florence2.py_docs.md)

### `past_key_values`

Occurrences: 14

Context: ...ointing = True     _skip_keys_device_placement = "past_key_values"      _supports_flash_attn = True     _supports_s...

[View in documentation](modeling_florence2.py_docs.md)

### `patch_padding`

Occurrences: 1

Context: ...h_stride[stage_idx]         self.padding = config.patch_padding[stage_idx]         self.pre_norm = config.patch_p...

[View in documentation](modeling_florence2.py_docs.md)

### `patch_prenorm`

Occurrences: 1

Context: ...padding[stage_idx]         self.pre_norm = config.patch_prenorm[stage_idx]          self.conv = nn.Conv2d(       ...

[View in documentation](modeling_florence2.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...g         self.stage_idx = stage_idx         self.patch_size = config.patch_size[stage_idx]         self.in_ch...

[View in documentation](modeling_florence2.py_docs.md)

### `patch_stride`

Occurrences: 1

Context: ...embed_dim[stage_idx]         self.stride = config.patch_stride[stage_idx]         self.padding = config.patch_pa...

[View in documentation](modeling_florence2.py_docs.md)

### `pixel_mask`

Occurrences: 1

Context: ...g_dim // 2))      def forward(self, pixel_values, pixel_mask=None):         height, width = pixel_values.shape...

[View in documentation](modeling_florence2.py_docs.md)

### `pixel_values`

Occurrences: 26

Context: ...im - (embedding_dim // 2))      def forward(self, pixel_values, pixel_mask=None):         height, width = pixel_...

[View in documentation](modeling_florence2.py_docs.md)

### `pos_embeds`

Occurrences: 2

Context: ...ength {self.max_seq_len}, got {len_seq}")         pos_embeds = self.pos_idx_to_embed[0:len_seq, :]         ret...

[View in documentation](modeling_florence2.py_docs.md)

### `pos_idx_to_embed`

Occurrences: 6

Context: ...fig.vision_config.max_temporal_embeddings         pos_idx_to_embed = torch.empty((self.max_seq_len, self.embed_dim))...

[View in documentation](modeling_florence2.py_docs.md)

### `position_features`

Occurrences: 5

Context: ...)      def forward(self, image_features):         position_features = image_features + self.image_position_embed(imag...

[View in documentation](modeling_florence2.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def forward(self, hidden_states: torch.Ten...

[View in documentation](modeling_florence2.py_docs.md)

### `pre_norm`

Occurrences: 4

Context: ...ng = config.patch_padding[stage_idx]         self.pre_norm = config.patch_prenorm[stage_idx]          self.c...

[View in documentation](modeling_florence2.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_florence2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_florence2.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...self.vision_projection_dim = config.vision_config.projection_dim         self.image_projection = nn.Linear(self.vi...

[View in documentation](modeling_florence2.py_docs.md)

### `qkv_bias`

Occurrences: 2

Context: ...v = nn.Linear(self.dim, self.dim * 3, bias=config.qkv_bias)         self.proj = nn.Linear(self.dim, self.dim...

[View in documentation](modeling_florence2.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_florence2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...nal embeddings in a constant buffer.         self.register_buffer("pos_idx_to_embed", pos_idx_to_embed)      @stati...

[View in documentation](modeling_florence2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_florence2.py_docs.md)

### `return_dict`

Occurrences: 11

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_florence2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...>>> inputs = processor(text=prompt, images=image, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_florence2.py_docs.md)

### `row_embeddings`

Occurrences: 2

Context: ...= config.vision_config.embed_dim[-1]         self.row_embeddings = nn.Embedding(num_pos, embedding_dim // 2)      ...

[View in documentation](modeling_florence2.py_docs.md)

### `seq_embeds`

Occurrences: 2

Context: ...h.sin(emb), torch.cos(emb)      def forward(self, seq_embeds: torch.Tensor) -> torch.Tensor:         len_seq =...

[View in documentation](modeling_florence2.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_florence2.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_florence2.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_florence2.py_docs.md)

### `shift_tokens_right`

Occurrences: 2

Context: ...   return self.language_model.get_encoder()   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decod...

[View in documentation](modeling_florence2.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_florence2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_florence2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_florence2.py_docs.md)

### `spatial_block`

Occurrences: 2

Context: ...t,     ):         super().__init__()         self.spatial_block = Florence2VisionSpatialBlock(             config...

[View in documentation](modeling_florence2.py_docs.md)

### `spatial_drop_path_rate`

Occurrences: 3

Context: ...nce2VisionConfig,         stage_idx: int,         spatial_drop_path_rate: float,         channel_drop_path_rate: float,   ...

[View in documentation](modeling_florence2.py_docs.md)

### `spatial_image_features`

Occurrences: 2

Context: ...ures = visual_token_features.unsqueeze(1)         spatial_image_features = visual_token_features.mean(dim=2)         tempo...

[View in documentation](modeling_florence2.py_docs.md)

### `special_image_mask`

Occurrences: 13

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_florence2.py_docs.md)

### `stage_idx`

Occurrences: 54

Context: ...def __init__(self, config: Florence2VisionConfig, stage_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_florence2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _skip_keys_device_placement = "past_ke...

[View in documentation](modeling_florence2.py_docs.md)

### `temporal_features`

Occurrences: 4

Context: ...ition_features.flatten(2).transpose(1, 2)         temporal_features = self.visual_temporal_embed(position_features[:,...

[View in documentation](modeling_florence2.py_docs.md)

### `temporal_image_features`

Occurrences: 2

Context: ...tures = visual_token_features.mean(dim=2)         temporal_image_features = visual_token_features.mean(dim=1)         image...

[View in documentation](modeling_florence2.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...elf.language_model = AutoModel.from_config(config.text_config)         self.post_init()      def get_input_embe...

[View in documentation](modeling_florence2.py_docs.md)

### `torch`

Occurrences: 83

Context: ...s from typing import Any, Optional, Union  import torch.nn as nn import torch.nn.functional as F  from .....

[View in documentation](modeling_florence2.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...s from typing import Any, Optional, Union  import torch.nn as nn import torch.nn.functional as F  from ...ac...

[View in documentation](modeling_florence2.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...ny, Optional, Union  import torch.nn as nn import torch.nn.functional as F  from ...activations import ACT2FN from ...c...

[View in documentation](modeling_florence2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/florence2/modular_florence2.py. #         ...

[View in documentation](modeling_florence2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch.nn as n...

[View in documentation](modeling_florence2.py_docs.md)

### `use_cache`

Occurrences: 9

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_florence2.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if encoder_outputs is None:             ...

[View in documentation](modeling_florence2.py_docs.md)

### `vision_config`

Occurrences: 7

Context: ...      super().__init__()         num_pos = config.vision_config.max_position_embeddings         embedding_dim = c...

[View in documentation](modeling_florence2.py_docs.md)

### `vision_embedding_dim`

Occurrences: 2

Context: ...2Config):         super().__init__()         self.vision_embedding_dim = config.vision_config.embed_dim[-1]         self...

[View in documentation](modeling_florence2.py_docs.md)

### `vision_projection_dim`

Occurrences: 3

Context: ...= config.vision_config.embed_dim[-1]         self.vision_projection_dim = config.vision_config.projection_dim         sel...

[View in documentation](modeling_florence2.py_docs.md)

### `vision_tower`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.vision_tower = Florence2VisionBackbone(config=config.vision_co...

[View in documentation](modeling_florence2.py_docs.md)

### `visual_temporal_embed`

Occurrences: 2

Context: ...tePositionEmbedding2D(config=config)         self.visual_temporal_embed = Florence2VisionPositionalEmbeddingCosine1D(conf...

[View in documentation](modeling_florence2.py_docs.md)

### `visual_token_features`

Occurrences: 5

Context: ...features = temporal_features.unsqueeze(1)         visual_token_features = position_features + temporal_features         v...

[View in documentation](modeling_florence2.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_florence2.py_docs.md)

### `width_values`

Occurrences: 2

Context: ...  height, width = pixel_values.shape[-2:]         width_values = torch.arange(width, device=pixel_values.device)...

[View in documentation](modeling_florence2.py_docs.md)

### `window_attn`

Occurrences: 2

Context: ...yerNorm(config.embed_dim[stage_idx])         self.window_attn = Florence2VisionWindowAttention(config=config, s...

[View in documentation](modeling_florence2.py_docs.md)

### `window_size`

Occurrences: 20

Context: ...lf.dim = config.embed_dim[stage_idx]         self.window_size = config.window_size         self.num_heads = con...

[View in documentation](modeling_florence2.py_docs.md)

### `windowed_hidden_states`

Occurrences: 13

Context: ...ow_size,             embed_dim,         )         windowed_hidden_states = hidden_states.permute(0, 1, 3, 2, 4, 5).contigu...

[View in documentation](modeling_florence2.py_docs.md)

### `x_emb`

Occurrences: 2

Context: ...range(height, device=pixel_values.device)         x_emb = self.column_embeddings(width_values)         y_...

[View in documentation](modeling_florence2.py_docs.md)

### `y_emb`

Occurrences: 2

Context: ...mb = self.column_embeddings(width_values)         y_emb = self.row_embeddings(height_values)         pos ...

[View in documentation](modeling_florence2.py_docs.md)

