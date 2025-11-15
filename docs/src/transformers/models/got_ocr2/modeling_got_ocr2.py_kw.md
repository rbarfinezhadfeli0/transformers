# Keywords: modeling_got_ocr2.py

**File**: `src/transformers/models/got_ocr2/modeling_got_ocr2.py`
**Keywords extracted**: 214

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...to_docstring, can_return_tuple from ..auto import AutoModel from .configuration_got_ocr2 import GotOcr2Config...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, GotOcr2ForConditionalGeneration, TextStreamer   ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_got_ocr2.py_docs.md)

### `FloatTensor`

Occurrences: 28

Context: ...self, hidden_states: torch.Tensor) -> tuple[torch.FloatTensor]:         residual = hidden_states         hidden...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2CausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class GotOcr2CausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2Config`

Occurrences: 5

Context: ...ort AutoModel from .configuration_got_ocr2 import GotOcr2Config, GotOcr2VisionConfig   class GotOcr2MLPBlock(nn.M...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2ForConditionalGeneration`

Occurrences: 4

Context: ...on backbone and a language model.     """ ) class GotOcr2ForConditionalGeneration(GotOcr2PreTrainedModel, GenerationMixin):     _ch...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2LayerNorm`

Occurrences: 3

Context: ...ute(0, 2, 3, 1)         return embeddings   class GotOcr2LayerNorm(nn.LayerNorm):     r"""LayerNorm that supports tw...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2MLPBlock`

Occurrences: 2

Context: ...import GotOcr2Config, GotOcr2VisionConfig   class GotOcr2MLPBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2Model`

Occurrences: 3

Context: ...without a language modeling head.     """ ) class GotOcr2Model(GotOcr2PreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2ModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class GotOcr2ModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2MultiModalProjector`

Occurrences: 2

Context: ...ast_hidden_state=hidden_states,         )   class GotOcr2MultiModalProjector(nn.Module):     def __init__(self, config: GotOcr...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2PatchEmbeddings`

Occurrences: 2

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class GotOcr2PatchEmbeddings(nn.Module):     """     This class turns `pixel_v...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2PreTrainedModel`

Occurrences: 5

Context: ...     return hidden_states   @auto_docstring class GotOcr2PreTrainedModel(PreTrainedModel):     config: GotOcr2Config     i...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2VisionAttention`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class GotOcr2VisionAttention(nn.Module):     """Multi-head Attention block wit...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2VisionEncoder`

Occurrences: 3

Context: ...module.rel_pos_w)         elif isinstance(module, GotOcr2VisionEncoder):             if module.pos_embed is not None:   ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2VisionEncoderOutput`

Occurrences: 3

Context: ...n     layer to the pooler_output.     """ ) class GotOcr2VisionEncoderOutput(ModelOutput):     r"""     image_embeds (`torch.F...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2VisionLayer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class GotOcr2VisionLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GotOcr2VisionNeck`

Occurrences: 2

Context: ...forward(features)         return features   class GotOcr2VisionNeck(nn.Module):     def __init__(self, config: GotOcr...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `Image`

Occurrences: 4

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ... super().__init__()         self.layer_norm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...        )             )          self.layers = nn.ModuleList()         for i in range(config.num_hidden_layers...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...nnels_last", "channels_first"]:             raise NotImplementedError(f"Unsupported data format: {data_format}")       ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `Optional`

Occurrences: 38

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn import...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...thPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `TextStreamer`

Occurrences: 2

Context: ...t AutoProcessor, GotOcr2ForConditionalGeneration, TextStreamer          >>> model = GotOcr2ForConditionalGenerat...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto imp...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...     if input_size is None:                 raise ValueError("Input size must be provided if using relative po...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...onfig   class GotOcr2MLPBlock(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...le = head_dim**-0.5         self.dropout = config.attention_dropout          self.qkv = nn.Linear(config.hidden_size,...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ... p=self.dropout, training=self.training)          attn_output = (attn_probs @ value).reshape(batch_size, self.n...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...e=torch.float32, dim=-1).to(query.dtype)          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...ion_heads, height * width, -1).unbind(0)          attn_weights = (query * self.scale) @ key.transpose(-2, -1)   ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto import AutoModel fr...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...       query q in the attention layer with shape (batch_size, query_height * query_width, channel).           ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `channels_first`

Occurrences: 6

Context: ...orts two data formats: channels_last (default) or channels_first.     The ordering of the dimensions in the inputs...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...    r"""LayerNorm that supports two data formats: channels_last (default) or channels_first.     The ordering of ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...onal as F  from transformers.utils.generic import check_model_inputs  from ... import initialization as init from ...a...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `collections`

Occurrences: 3

Context: ...ons and # limitations under the License.   import collections from dataclasses import dataclass from typing imp...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...dule.pos_embed)   @dataclass @auto_docstring(     custom_intro="""     Base class for got_ocr2 vision model's ou...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `data_format`

Occurrences: 8

Context: ...def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwargs):         super().__ini...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...nse.   import collections from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ions under the License.   import collections from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `decomposed_rel_pos`

Occurrences: 7

Context: ...height, key_width).          Returns:             decomposed_rel_pos (`torch.Tensor`):                 decomposed rela...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...nerate(         ...     **inputs,         ...     do_sample=False,         ...     tokenizer = processor.toke...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs = self.visi...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: GotOcr2C...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `fixtures_got_ocr`

Occurrences: 1

Context: ...tps://huggingface.co/datasets/hf-internal-testing/fixtures_got_ocr/resolve/main/multi_box.png"         >>> image = I...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `forward`

Occurrences: 13

Context: ...    self.act = ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `from`

Occurrences: 22

Context: ...#           This file was automatically generated from src/transformers/models/got_ocr2/modular_got_ocr2...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...r(config)         self.language_model = AutoModel.from_config(config.text_config)         self.post_init()     ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...      >>> model = GotOcr2ForConditionalGeneration.from_pretrained("stepfun-ai/GOT-OCR-2.0-hf").to("cuda")         >...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `generate_ids`

Occurrences: 1

Context: ...rompt=True, skip_special_tokens=True)         >>> generate_ids = model.generate(         ...     **inputs,      ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `get_decomposed_rel_pos`

Occurrences: 2

Context: ... rel_pos_resized[relative_coords.long()]      def get_decomposed_rel_pos(         self,         query: torch.Tensor,      ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...     self.gradient_checkpointing = False      def get_input_embeddings(self):         return self.patch_embed      @chec...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...elf.multi_modal_projector(image_outputs)      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `get_rel_pos`

Occurrences: 3

Context: ....zeros(2 * input_size[1] - 1, head_dim))      def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Te...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `global_attn_indexes`

Occurrences: 1

Context: ...window_size=config.window_size if i not in config.global_attn_indexes else 0,             )             self.layers.app...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...lf.neck = GotOcr2VisionNeck(config)          self.gradient_checkpointing = False      def get_input_embeddings(self):     ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ention_heads = config.num_attention_heads         head_dim = config.hidden_size // config.num_attention_head...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.hidden_size)         self.act = ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ...).__init__()         self.lin1 = nn.Linear(config.hidden_size, config.mlp_dim)         self.lin2 = nn.Linear(co...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `hidden_state`

Occurrences: 8

Context: ...mbeddings: torch.Tensor) -> torch.Tensor:         hidden_state = self.conv_upsampler1(vision_embeddings)        ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `hidden_states`

Occurrences: 76

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `im_end`

Occurrences: 1

Context: ...cessor.tokenizer,         ...     stop_strings='<|im_end|>',         ...     streamer=streamer,         .....

[View in documentation](modeling_got_ocr2.py_docs.md)

### `image_embeds`

Occurrences: 2

Context: ...cr2VisionEncoderOutput(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `image_features`

Occurrences: 12

Context: ...ls, height, width)`)         Returns:             image_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_outputs ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `image_outputs`

Occurrences: 2

Context: ..., image_length, embed_dim)`).         """         image_outputs = self.vision_tower(pixel_values).last_hidden_sta...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `image_size`

Occurrences: 21

Context: ...it__()         input_size = (             (config.image_size // config.patch_size, config.image_size // config...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...eneric import check_model_inputs  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_got_ocr2.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...uts)      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...l(PreTrainedModel):     config: GotOcr2Config     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `input_size`

Occurrences: 4

Context: ... window_size):         super().__init__()         input_size = (             (config.image_size // config.patc...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `inputs_embeds`

Occurrences: 27

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `k_coords`

Occurrences: 2

Context: ...ize)[:, None] * max(k_size / q_size, 1.0)         k_coords = torch.arange(k_size)[None, :] * max(q_size / k_...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `k_size`

Occurrences: 11

Context: ...ead_dim))      def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Tensor) -> torch.Tensor:    ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=patch_size)      def forward(s...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `key_height`

Occurrences: 3

Context: ...             spatial sequence size of key k with (key_height, key_width).          Returns:             decomp...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `key_width`

Occurrences: 3

Context: ... spatial sequence size of key k with (key_height, key_width).          Returns:             decomposed_rel_po...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `language_hidden_size`

Occurrences: 4

Context: ...ls = config.vision_config.output_channels         language_hidden_size = config.text_config.hidden_size         self.con...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `language_model`

Occurrences: 12

Context: ...= GotOcr2MultiModalProjector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...ge_embeds: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...ates = hidden_states + self.pos_embed         for layer_module in self.layers:             hidden_states = layer...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...rm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.attn = GotOcr2VisionAttention(confi...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `layernorm_output`

Occurrences: 2

Context: ... hidden_states = residual + hidden_states         layernorm_output = self.layer_norm2(hidden_states)         hidden_...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...multi_modal_projector",         r"^language_model.lm_head": "lm_head",     }     _tied_weights_keys = {"lm_...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `logits_to_keep`

Occurrences: 9

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...       ...     streamer=streamer,         ...     max_new_tokens=4096,         ... )         "You should keep in m...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `max_rel_dist`

Occurrences: 3

Context: ...ording to relative positions.         """         max_rel_dist = int(2 * max(q_size, k_size) - 1)         # Inte...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `mlp_dim`

Occurrences: 2

Context: ... self.lin1 = nn.Linear(config.hidden_size, config.mlp_dim)         self.lin2 = nn.Linear(config.mlp_dim, co...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `multi_box`

Occurrences: 1

Context: ...hf-internal-testing/fixtures_got_ocr/resolve/main/multi_box.png"         >>> image = Image.open(requests.get(...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `multi_modal_projector`

Occurrences: 6

Context: ...VisionEncoder(config.vision_config)          self.multi_modal_projector = GotOcr2MultiModalProjector(config)         self...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `multimodal_projector`

Occurrences: 2

Context: ...e=2, padding=1, bias=False         )         self.multimodal_projector = nn.Linear(language_hidden_size, language_hidden...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...   _supports_attention_backend = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `normalized_shape`

Occurrences: 2

Context: ..., height, width).     """      def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwar...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...window_size, window_size)         )          self.num_attention_heads = config.num_attention_heads         head_dim = c...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial     `hidden_sta...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...s = nn.ModuleList()         for i in range(config.num_hidden_layers):             layer = GotOcr2VisionLayer(        ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...c.Iterable) else (patch_size, patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `num_windows`

Occurrences: 2

Context: ...ndows: windows after partition with [batch_size * num_windows, window_size, window_size, channel].             ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `original_shape`

Occurrences: 3

Context: ...window_size: int, padding_shape: tuple[int, int], original_shape: tuple[int, int]     ) -> torch.Tensor:         "...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `output_attentions`

Occurrences: 15

Context: ...   def forward(self, hidden_states: torch.Tensor, output_attentions=None) -> tuple[torch.Tensor, torch.Tensor]:      ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `output_channels`

Occurrences: 6

Context: ...self.conv1 = nn.Conv2d(config.hidden_size, config.output_channels, kernel_size=1, bias=False)         self.layer_no...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `output_dim`

Occurrences: 1

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized w...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `pad_h`

Occurrences: 3

Context: ...ht, width, channel = hidden_states.shape          pad_h = (window_size - height % window_size) % window_s...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `pad_height`

Occurrences: 9

Context: ... window_size, window_size, channel].             (pad_height, pad_width): padded height and width before parti...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `pad_w`

Occurrences: 3

Context: ...ize - height % window_size) % window_size         pad_w = (window_size - width % window_size) % window_si...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `pad_width`

Occurrences: 9

Context: ..., window_size, channel].             (pad_height, pad_width): padded height and width before partition       ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `padding_shape`

Occurrences: 5

Context: ...   self, windows: torch.Tensor, window_size: int, padding_shape: tuple[int, int], original_shape: tuple[int, int]...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...ointing = True     _skip_keys_device_placement = "past_key_values"     _supports_flash_attn = False     _supports_s...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `patch_embed`

Occurrences: 3

Context: ... self.image_size = config.image_size         self.patch_embed = GotOcr2PatchEmbeddings(config)          self.po...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `patch_size`

Occurrences: 17

Context: ...size = (             (config.image_size // config.patch_size, config.image_size // config.patch_size)         ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...eddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...ained by applying the projection     layer to the pooler_output.     """ ) class GotOcr2VisionEncoderOutput(Model...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `pos_embed`

Occurrences: 6

Context: ...ule, GotOcr2VisionEncoder):             if module.pos_embed is not None:                 init.zeros_(module.p...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...odel.from_config(config.text_config)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `q_coords`

Occurrences: 2

Context: ...ngth if shapes for q and k are different.         q_coords = torch.arange(q_size)[:, None] * max(k_size / q_...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `q_size`

Occurrences: 10

Context: ...ize[1] - 1, head_dim))      def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Tensor) -> torc...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `qkv_bias`

Occurrences: 1

Context: ....hidden_size, config.hidden_size * 3, bias=config.qkv_bias)         self.proj = nn.Linear(config.hidden_size...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `query_height`

Occurrences: 5

Context: ... q in the attention layer with shape (batch_size, query_height * query_width, channel).             rel_pos_h (`...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `query_width`

Occurrences: 5

Context: ...tion layer with shape (batch_size, query_height * query_width, channel).             rel_pos_h (`torch.Tensor`)...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `rel_h`

Occurrences: 2

Context: ...tch_size, query_height, query_width, dim)         rel_h = torch.einsum("bhwc,hkc->bhwk", reshaped_query, ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `rel_pos`

Occurrences: 4

Context: ...  def get_rel_pos(self, q_size: int, k_size: int, rel_pos: torch.Tensor) -> torch.Tensor:         """      ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `rel_pos_h`

Occurrences: 6

Context: ...e relative positional embeddings             self.rel_pos_h = nn.Parameter(torch.zeros(2 * input_size[0] - 1,...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `rel_pos_resized`

Occurrences: 4

Context: ...size) - 1)         # Interpolate rel pos.         rel_pos_resized = F.interpolate(             rel_pos.reshape(1, r...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `rel_pos_w`

Occurrences: 6

Context: ... * input_size[0] - 1, head_dim))             self.rel_pos_w = nn.Parameter(torch.zeros(2 * input_size[1] - 1,...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `rel_w`

Occurrences: 2

Context: ...reshaped_query, relative_position_height)         rel_w = torch.einsum("bhwc,wkc->bhwk", reshaped_query, ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `relative_coords`

Occurrences: 2

Context: ...ize)[None, :] * max(q_size / k_size, 1.0)         relative_coords = (q_coords - k_coords) + (k_size - 1) * max(q_si...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `relative_position_height`

Occurrences: 2

Context: ...ze         key_height, key_width = k_size         relative_position_height = self.get_rel_pos(query_height, key_height, rel_...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `relative_position_width`

Occurrences: 2

Context: ..._pos(query_height, key_height, rel_pos_h)         relative_position_width = self.get_rel_pos(query_width, key_width, rel_po...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `reshape_as`

Occurrences: 1

Context: ...          decomposed_rel_pos = decomposed_rel_pos.reshape_as(attn_weights)             attn_weights = attn_wei...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `reshaped_query`

Occurrences: 3

Context: ...         batch_size, _, dim = query.shape         reshaped_query = query.reshape(batch_size, query_height, query_w...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...True).raw)          >>> inputs = processor(image, return_tensors="pt", color="green").to("cuda")          >>> # Ge...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `skip_prompt`

Occurrences: 1

Context: ... >>> streamer = TextStreamer(processor.tokenizer, skip_prompt=True, skip_special_tokens=True)         >>> gener...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...xtStreamer(processor.tokenizer, skip_prompt=True, skip_special_tokens=True)         >>> generate_ids = model.generate( ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `stop_strings`

Occurrences: 1

Context: ... tokenizer = processor.tokenizer,         ...     stop_strings='<|im_end|>',         ...     streamer=streamer, ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _skip_keys_device_placement = "past_ke...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...ut_channels         language_hidden_size = config.text_config.hidden_size         self.conv_upsampler1 = nn.Con...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ... return self.patch_embed      @check_model_inputs(tie_last_hidden_states=False)     def forward(         self, pixel_value...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `torch`

Occurrences: 81

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...yping import Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F  from trans...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F  from transformers.utils.generic import chec...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/got_ocr2/modular_got_ocr2.py. #           ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...ch.nn as nn import torch.nn.functional as F  from transformers.utils.generic import check_model_inputs  from ... import initia...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ollections from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `use_abs_pos`

Occurrences: 1

Context: ...          self.pos_embed = None         if config.use_abs_pos:             # Initialize absolute positional emb...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `use_rel_pos`

Occurrences: 5

Context: ...ig.hidden_size, config.hidden_size)          self.use_rel_pos = config.use_rel_pos         if self.use_rel_pos:...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ..._init__()         vision_output_channels = config.vision_config.output_channels         language_hidden_size = co...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `vision_embeddings`

Occurrences: 2

Context: ...ize, language_hidden_size)      def forward(self, vision_embeddings: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `vision_feature_layer`

Occurrences: 3

Context: ...         pixel_values: torch.FloatTensor,         vision_feature_layer: Optional[Union[int, list[int]]] = None,         ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 3

Context: ...: Optional[Union[int, list[int]]] = None,         vision_feature_select_strategy: Optional[str] = None,         **kwargs,     ):  ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `vision_output_channels`

Occurrences: 4

Context: ...otOcr2Config):         super().__init__()         vision_output_channels = config.vision_config.output_channels         la...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `vision_tower`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.vision_tower = GotOcr2VisionEncoder(config.vision_config)     ...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `window_partition`

Occurrences: 2

Context: ...)         self.window_size = window_size      def window_partition(self, hidden_states: torch.Tensor, window_size: i...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `window_size`

Occurrences: 40

Context: ...on embeddings."""      def __init__(self, config, window_size):         super().__init__()         input_size =...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `window_unpartition`

Occurrences: 2

Context: ... return windows, (pad_height, pad_width)      def window_unpartition(         self, windows: torch.Tensor, window_size...

[View in documentation](modeling_got_ocr2.py_docs.md)

### `with_projection`

Occurrences: 1

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The image embeddings obtained by ...

[View in documentation](modeling_got_ocr2.py_docs.md)

