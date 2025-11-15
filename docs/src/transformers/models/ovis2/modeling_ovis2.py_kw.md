# Keywords: modeling_ovis2.py

**File**: `src/transformers/models/ovis2/modeling_ovis2.py`
**Keywords extracted**: 210

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_ovis2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...ModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_ovis2.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...   def multi_modal_projector(self):         raise AttributeError("Not needed for Ovis2")      @can_return_tuple   ...

[View in documentation](modeling_ovis2.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...to_docstring, can_return_tuple from ..auto import AutoModel from .configuration_ovis2 import Ovis2Config, Ovi...

[View in documentation](modeling_ovis2.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, Ovis2ForConditionalGeneration          >>> model...

[View in documentation](modeling_ovis2.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast from ...modeling_utils i...

[View in documentation](modeling_ovis2.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_ovis2.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_ovis2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...License.  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_ovis2.py_docs.md)

### `FloatTensor`

Occurrences: 24

Context: ...uential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_ovis2.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_ovis2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...l_forward_from_hub from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_ovis2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_ovis2.py_docs.md)

### `Image`

Occurrences: 4

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modeling_ovis2.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...bias=False,         )         self.head_norm = nn.LayerNorm(self.vocab_size - self.num_visual_indicator_token...

[View in documentation](modeling_ovis2.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_ovis2.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_t...

[View in documentation](modeling_ovis2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([Ovis2VisionEncoderLayer(config) for _ in range(c...

[View in documentation](modeling_ovis2.py_docs.md)

### `Optional`

Occurrences: 40

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2Attention`

Occurrences: 2

Context: ...self.up_proj(x))         return down_proj   class Ovis2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2CausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class Ovis2CausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2Config`

Occurrences: 4

Context: ...import AutoModel from .configuration_ovis2 import Ovis2Config, Ovis2VisionConfig   @dataclass @auto_docstring( ...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2ForConditionalGeneration`

Occurrences: 4

Context: ...None else None,         )   @auto_docstring class Ovis2ForConditionalGeneration(Ovis2PreTrainedModel, GenerationMixin):     _chec...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2MLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Ovis2MLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2Model`

Occurrences: 3

Context: ...without a language modeling head.     """ ) class Ovis2Model(Ovis2PreTrainedModel):     _checkpoint_conversion...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2ModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class Ovis2ModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2PreTrainedModel`

Occurrences: 5

Context: ... torch.matmul(visual_tokens, self.weight)   class Ovis2PreTrainedModel(PreTrainedModel):     config: Ovis2Config     bas...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2RMSNorm`

Occurrences: 6

Context: ...e   @use_kernel_forward_from_hub("RMSNorm") class Ovis2RMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2VisionAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class Ovis2VisionAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2VisionEmbeddings`

Occurrences: 2

Context: ...self.up_proj(x))         return down_proj   class Ovis2VisionEmbeddings(nn.Module):     def __init__(self, config: Ovis2V...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2VisionEncoder`

Occurrences: 2

Context: ...+ mlp_output         return hidden_states   class Ovis2VisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2VisionEncoderLayer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class Ovis2VisionEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2VisionMLP`

Occurrences: 1

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Ovis2VisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2VisionModel`

Occurrences: 2

Context: ... y_soft.detach() + y_soft      return ret   class Ovis2VisionModel(Ovis2PreTrainedModel):     config: Ovis2VisionCon...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2VisionTransformer`

Occurrences: 2

Context: ...elOutput(last_hidden_state=hidden_states)   class Ovis2VisionTransformer(nn.Module):     def __init__(self, config: Ovis2V...

[View in documentation](modeling_ovis2.py_docs.md)

### `Ovis2VisualEmbeddingTable`

Occurrences: 2

Context: ...tput(last_hidden_state=last_hidden_state)   class Ovis2VisualEmbeddingTable(nn.Embedding):     def forward(self, visual_token...

[View in documentation](modeling_ovis2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_ovis2.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_ovis2.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple from ..auto imp...

[View in documentation](modeling_ovis2.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_ovis2.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_ovis2.py_docs.md)

### `__init__`

Occurrences: 24

Context: ..."RMSNorm") class Ovis2RMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_ovis2.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ...f.hidden_size, bias=config.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_ovis2.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False         self.k_pro...

[View in documentation](modeling_ovis2.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_ovis2.py_docs.md)

### `attention_mask`

Occurrences: 24

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_ovis2.py_docs.md)

### `attn_output`

Occurrences: 18

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_ovis2.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_ovis2.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple from ..auto import AutoModel fr...

[View in documentation](modeling_ovis2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: Ovis2Config     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modeling_ovis2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...*inputs, max_new_tokens=15)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True)[0]       ...

[View in documentation](modeling_ovis2.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...tional*):         A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_ovis2.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         logit...

[View in documentation](modeling_ovis2.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_ovis2.py_docs.md)

### `can_return_tuple`

Occurrences: 5

Context: ... ModelOutput, TransformersKwargs, auto_docstring, can_return_tuple from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_ovis2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_ovis2.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...is2VisionConfig   @dataclass @auto_docstring(     custom_intro="""     Base class for Llava outputs, with hidden...

[View in documentation](modeling_ovis2.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_ovis2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_ovis2.py_docs.md)

### `down_proj`

Occurrences: 8

Context: ...rmediate_size, bias=config.mlp_bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_ovis2.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...lf.position_ids)          return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_ovis2.py_docs.md)

### `embed_dim`

Occurrences: 36

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_ovis2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: Ovis2Con...

[View in documentation](modeling_ovis2.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_ovis2.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...n_states = self.embeddings(pixel_values)          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_ovis2.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_ovis2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_ovis2.py_docs.md)

### `forward`

Occurrences: 15

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_ovis2.py_docs.md)

### `from`

Occurrences: 24

Context: ...#           This file was automatically generated from src/transformers/models/ovis2/modular_ovis2.py. #...

[View in documentation](modeling_ovis2.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...n_config)         self.language_model = AutoModel.from_config(config.text_config)         self.visual_embedding...

[View in documentation](modeling_ovis2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...        >>> model = Ovis2ForConditionalGeneration.from_pretrained("thisisiron/Ovis2-2B-hf")         >>> processor =...

[View in documentation](modeling_ovis2.py_docs.md)

### `gate_proj`

Occurrences: 4

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_ovis2.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs, max_new_tokens=15)    ...

[View in documentation](modeling_ovis2.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_ovis2.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_ovis2.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...cator_token_ids         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_ovis2.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_ovis2.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...mage_features, visual_indicator_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_ovis2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      # Ignore copy     @can_return_tuple ...

[View in documentation](modeling_ovis2.py_docs.md)

### `gumbel_argmax`

Occurrences: 1

Context: ...ts)          if self.config.tokenize_function == "gumbel_argmax":             prob_token = nn.functional.gumbel_s...

[View in documentation](modeling_ovis2.py_docs.md)

### `gumbel_softmax`

Occurrences: 1

Context: ...l_argmax":             prob_token = nn.functional.gumbel_softmax(logits, dim=-1, hard=True)         elif self.conf...

[View in documentation](modeling_ovis2.py_docs.md)

### `hard_softmax`

Occurrences: 2

Context: ...True     _supports_attention_backend = True   def hard_softmax(logits: torch.Tensor, dim: int):     y_soft = log...

[View in documentation](modeling_ovis2.py_docs.md)

### `head_dim`

Occurrences: 12

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_ovis2.py_docs.md)

### `head_linear`

Occurrences: 2

Context: ... self.vocab_size = config.vocab_size         self.head_linear = nn.Linear(             config.hidden_size * con...

[View in documentation](modeling_ovis2.py_docs.md)

### `head_norm`

Occurrences: 2

Context: ...s,             bias=False,         )         self.head_norm = nn.LayerNorm(self.vocab_size - self.num_visual_...

[View in documentation](modeling_ovis2.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...fig.mlp_bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_ovis2.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...dden_stride > 1:             num_images, seq_len, hidden_dim = last_hidden_state.shape             hidden_stri...

[View in documentation](modeling_ovis2.py_docs.md)

### `hidden_size`

Occurrences: 24

Context: ...f size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of the model produ...

[View in documentation](modeling_ovis2.py_docs.md)

### `hidden_states`

Occurrences: 40

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_ovis2.py_docs.md)

### `hidden_stride`

Occurrences: 14

Context: ...n.Linear(             config.hidden_size * config.hidden_stride * config.hidden_stride,             self.vocab_si...

[View in documentation](modeling_ovis2.py_docs.md)

### `im_end`

Occurrences: 1

Context: ... "<|im_start|>user\n<image>\nDescribe the image.<|im_end|>\n<|im_start|>assistant\n"         >>> url = "ht...

[View in documentation](modeling_ovis2.py_docs.md)

### `im_start`

Occurrences: 2

Context: ...thisisiron/Ovis2-2B-hf")          >>> prompt = "<|im_start|>user\n<image>\nDescribe the image.<|im_end|>\n<|...

[View in documentation](modeling_ovis2.py_docs.md)

### `image_features`

Occurrences: 21

Context: ...efault"` or `"full"`         Returns:             image_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modeling_ovis2.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_ovis2.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         image_features...

[View in documentation](modeling_ovis2.py_docs.md)

### `image_size`

Occurrences: 3

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_ovis2.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_ovis2.py_docs.md)

### `img_seq_len`

Occurrences: 2

Context: ...lf.vision_tower(pixel_values)         batch_size, img_seq_len, _ = image_features.shape         padding_tensor ...

[View in documentation](modeling_ovis2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_ovis2.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_ovis2.py_docs.md)

### `input_ids`

Occurrences: 17

Context: ...ures      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_ovis2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...: Ovis2Config     base_model_prefix = "model"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_ovis2.py_docs.md)

### `inputs_embeds`

Occurrences: 34

Context: ..._docstring     def forward(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](modeling_ovis2.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_ovis2.py_docs.md)

### `is_causal`

Occurrences: 6

Context: ...f.dropout = config.attention_dropout         self.is_causal = False         self.k_proj = nn.Linear(self.embe...

[View in documentation](modeling_ovis2.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...opout         self.is_causal = False         self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_ovis2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_ovis2.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_ovis2.py_docs.md)

### `language_model`

Occurrences: 9

Context: ...is2VisionModel(config.vision_config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_ovis2.py_docs.md)

### `last_hidden_state`

Occurrences: 20

Context: ...n_mask, **kwargs)          return BaseModelOutput(last_hidden_state=hidden_states)   class Ovis2VisionTransformer(nn....

[View in documentation](modeling_ovis2.py_docs.md)

### `legacy_contiguous_format`

Occurrences: 1

Context: ...rd = torch.zeros_like(logits, memory_format=torch.legacy_contiguous_format).scatter_(dim, index, 1.0)     ret = y_hard - y_s...

[View in documentation](modeling_ovis2.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...onversion_mapping = {}     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modeling_ovis2.py_docs.md)

### `logits_to_keep`

Occurrences: 10

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_ovis2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_ovis2.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)              ...

[View in documentation](modeling_ovis2.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_ovis2.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_new_tokens=15)         >>> processor.batch_decode(generate_i...

[View in documentation](modeling_ovis2.py_docs.md)

### `memory_format`

Occurrences: 1

Context: ...im=True)[1]     y_hard = torch.zeros_like(logits, memory_format=torch.legacy_contiguous_format).scatter_(dim, ind...

[View in documentation](modeling_ovis2.py_docs.md)

### `mlp_bias`

Occurrences: 6

Context: ....hidden_size, self.intermediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_siz...

[View in documentation](modeling_ovis2.py_docs.md)

### `mlp_output`

Occurrences: 2

Context: ...en_states = self.rms_norm2(hidden_states)         mlp_output = self.ffn(norm_hidden_states)          hidden_st...

[View in documentation](modeling_ovis2.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_ovis2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_ovis2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPast f...

[View in documentation](modeling_ovis2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... BaseModelOutput, BaseModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_ovis2.py_docs.md)

### `multi_modal_projector`

Occurrences: 1

Context: ...rn self.model.vision_tower      @property     def multi_modal_projector(self):         raise AttributeError("Not needed f...

[View in documentation](modeling_ovis2.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_ovis2.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_ovis2.py_docs.md)

### `norm_hidden_states`

Occurrences: 4

Context: ...ansformersKwargs],     ) -> torch.Tensor:         norm_hidden_states = self.rms_norm1(hidden_states)         attn_outp...

[View in documentation](modeling_ovis2.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_ovis2.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_ovis2.py_docs.md)

### `num_heads`

Occurrences: 18

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_ovis2.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Ovi...

[View in documentation](modeling_ovis2.py_docs.md)

### `num_images`

Occurrences: 6

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_ovis2.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size (batch_size * num_patches, num_images, sequence_length, hidden_size)`.     ...

[View in documentation](modeling_ovis2.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches         self.position_embeddin...

[View in documentation](modeling_ovis2.py_docs.md)

### `num_visual_indicator_tokens`

Occurrences: 6

Context: ...mer = Ovis2VisionTransformer(config)         self.num_visual_indicator_tokens = config.num_visual_indicator_tokens         self...

[View in documentation](modeling_ovis2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_ovis2.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...elf.embed_dim, bias=config.qkv_bias)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_ovis2.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_ovis2.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_ovis2.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...ce length must be a perfect square")              pad_size = (hidden_stride - (sqrt_l % hidden_stride)) % hi...

[View in documentation](modeling_ovis2.py_docs.md)

### `padding_tensor`

Occurrences: 2

Context: ...ze, img_seq_len, _ = image_features.shape         padding_tensor = torch.zeros(             (batch_size, img_seq_l...

[View in documentation](modeling_ovis2.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...utWithPast(BaseModelOutputWithPast):     r"""     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_ovis2.py_docs.md)

### `patch_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_ovis2.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_ovis2.py_docs.md)

### `patch_size`

Occurrences: 5

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.patch_embedding...

[View in documentation](modeling_ovis2.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...size, config.rms_norm_eps)      def forward(self, pixel_values: torch.FloatTensor) -> torch.Tensor:         targ...

[View in documentation](modeling_ovis2.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...elf.num_positions = self.num_patches         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_ovis2.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_ovis2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ... = config.visual_indicator_token_ids         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_ovis2.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_ovis2.py_docs.md)

### `prob_token`

Occurrences: 4

Context: ...tokenize_function == "gumbel_argmax":             prob_token = nn.functional.gumbel_softmax(logits, dim=-1, ha...

[View in documentation](modeling_ovis2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_ovis2.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...elf.embed_dim, bias=config.qkv_bias)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_ovis2.py_docs.md)

### `qkv_bias`

Occurrences: 8

Context: ...inear(self.embed_dim, self.embed_dim, bias=config.qkv_bias)         self.v_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_ovis2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...(self.num_positions, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions)....

[View in documentation](modeling_ovis2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_ovis2.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...        device=image_features.device,             requires_grad=False,             layout=image_features.layout, ...

[View in documentation](modeling_ovis2.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_ovis2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...>>> inputs = processor(images=image, text=prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_ovis2.py_docs.md)

### `rms_norm`

Occurrences: 4

Context: ...).expand((1, -1)), persistent=False)         self.rms_norm = Ovis2RMSNorm(config.hidden_size, config.rms_nor...

[View in documentation](modeling_ovis2.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...ms_norm = Ovis2RMSNorm(config.hidden_size, config.rms_norm_eps)      def forward(self, pixel_values: torch.Float...

[View in documentation](modeling_ovis2.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...config.hidden_stride > 1:             num_images, seq_len, hidden_dim = last_hidden_state.shape            ...

[View in documentation](modeling_ovis2.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ...e: Batch x Time x Channel"""          batch_size, seq_length, embed_dim = hidden_states.shape          queries...

[View in documentation](modeling_ovis2.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_ovis2.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_ovis2.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_ovis2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True)[0]         "user\n\nDescribe the image.\nas...

[View in documentation](modeling_ovis2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_ovis2.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_ovis2.py_docs.md)

### `sqrt_l`

Occurrences: 8

Context: ...n_stride = self.config.hidden_stride              sqrt_l = int(math.sqrt(seq_len))             if sqrt_l *...

[View in documentation](modeling_ovis2.py_docs.md)

### `st_argmax`

Occurrences: 1

Context: ...e)         elif self.config.tokenize_function == "st_argmax":             prob_token = hard_softmax(logits, d...

[View in documentation](modeling_ovis2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["Ovis2VisionAtten...

[View in documentation](modeling_ovis2.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...lues: torch.FloatTensor) -> torch.Tensor:         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_ovis2.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...elf.language_model = AutoModel.from_config(config.text_config)         self.visual_embeddings_table = Ovis2Visu...

[View in documentation](modeling_ovis2.py_docs.md)

### `tokenize_function`

Occurrences: 3

Context: ... = self.head_norm(logits)          if self.config.tokenize_function == "gumbel_argmax":             prob_token = nn.f...

[View in documentation](modeling_ovis2.py_docs.md)

### `torch`

Occurrences: 87

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_ovis2.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/ovis2/modular_ovis2.py. #               Do...

[View in documentation](modeling_ovis2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_ovis2.py_docs.md)

### `up_proj`

Occurrences: 4

Context: ...rmediate_size, bias=config.mlp_bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_ovis2.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_ovis2.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_ovis2.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...elf.embed_dim, bias=config.qkv_bias)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_ovis2.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_ovis2.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...      self.vision_tower = Ovis2VisionModel(config.vision_config)         self.language_model = AutoModel.from_con...

[View in documentation](modeling_ovis2.py_docs.md)

### `vision_feature_layer`

Occurrences: 1

Context: ...rs corresponding to the input images.             vision_feature_layer (`Union[int, list[int]]`, *optional*):           ...

[View in documentation](modeling_ovis2.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 1

Context: ... the                 vision features.             vision_feature_select_strategy (`str`, *optional*):                 The feature ...

[View in documentation](modeling_ovis2.py_docs.md)

### `vision_tower`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.vision_tower = Ovis2VisionModel(config.vision_config)         ...

[View in documentation](modeling_ovis2.py_docs.md)

### `visual_embeddings_table`

Occurrences: 3

Context: ...odel.from_config(config.text_config)         self.visual_embeddings_table = Ovis2VisualEmbeddingTable(config.vision_config....

[View in documentation](modeling_ovis2.py_docs.md)

### `visual_indicator`

Occurrences: 2

Context: ....visual_embeddings_table(image_features)          visual_indicator = torch.arange(             self.visual_vocab_siz...

[View in documentation](modeling_ovis2.py_docs.md)

### `visual_indicator_features`

Occurrences: 4

Context: ...long,         ).to(image_features.device)         visual_indicator_features = self.visual_embeddings_table(visual_indicator) ...

[View in documentation](modeling_ovis2.py_docs.md)

### `visual_indicator_id`

Occurrences: 3

Context: ...l_image_mask, image_features)              for i, visual_indicator_id in enumerate(self.visual_indicator_token_ids):   ...

[View in documentation](modeling_ovis2.py_docs.md)

### `visual_indicator_token_ids`

Occurrences: 3

Context: ... self.vocab_size = config.vocab_size         self.visual_indicator_token_ids = config.visual_indicator_token_ids         self....

[View in documentation](modeling_ovis2.py_docs.md)

### `visual_tokens`

Occurrences: 4

Context: ...beddingTable(nn.Embedding):     def forward(self, visual_tokens: torch.Tensor) -> torch.Tensor:         if visual...

[View in documentation](modeling_ovis2.py_docs.md)

### `visual_vocab_size`

Occurrences: 3

Context: ...fig.vocab_size, config.hidden_size)          self.visual_vocab_size = config.vision_config.vocab_size         self.vo...

[View in documentation](modeling_ovis2.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_ovis2.py_docs.md)

### `y_hard`

Occurrences: 2

Context: ...     index = y_soft.max(dim, keepdim=True)[1]     y_hard = torch.zeros_like(logits, memory_format=torch.le...

[View in documentation](modeling_ovis2.py_docs.md)

### `y_soft`

Occurrences: 4

Context: ...hard_softmax(logits: torch.Tensor, dim: int):     y_soft = logits.softmax(dim)     # Straight through.    ...

[View in documentation](modeling_ovis2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...soft.max(dim, keepdim=True)[1]     y_hard = torch.zeros_like(logits, memory_format=torch.legacy_contiguous_for...

[View in documentation](modeling_ovis2.py_docs.md)

