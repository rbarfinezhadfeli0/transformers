# Keywords: modeling_idefics2.py

**File**: `src/transformers/models/idefics2/modeling_idefics2.py`
**Keywords extracted**: 291

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_idefics2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...Output, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_idefics2.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...eric import check_model_inputs from ..auto import AutoModel from .configuration_idefics2 import Idefics2Confi...

[View in documentation](modeling_idefics2.py_docs.md)

### `AutoModelForImageTextToText`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForImageTextToText         >>> from transformers.image_utils import ...

[View in documentation](modeling_idefics2.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort BytesIO          >>> from transformers import AutoProcessor, AutoModelForImageTextToText         >>> from tra...

[View in documentation](modeling_idefics2.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_AT...

[View in documentation](modeling_idefics2.py_docs.md)

### `BoolTensor`

Occurrences: 5

Context: ...s: torch.FloatTensor, patch_attention_mask: torch.BoolTensor) -> torch.Tensor:         batch_size, _, max_im_h...

[View in documentation](modeling_idefics2.py_docs.md)

### `BytesIO`

Occurrences: 1

Context: ... from PIL import Image         >>> from io import BytesIO          >>> from transformers import AutoProcess...

[View in documentation](modeling_idefics2.py_docs.md)

### `Cache`

Occurrences: 13

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_idefics2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...h Idefics2 model."""  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_idefics2.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_idefics2.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_idefics2.py_docs.md)

### `FloatTensor`

Occurrences: 34

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_idefics2.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_idefics2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_idefics2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2BaseModelOutputWithPast`

Occurrences: 3

Context: ...to speed up sequential decoding).     """ ) class Idefics2BaseModelOutputWithPast(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2CausalLMOutputWithPast`

Occurrences: 3

Context: ...usalLMOutputWithPast with Idefics->Idefics2 class Idefics2CausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2Config`

Occurrences: 5

Context: ...ort AutoModel from .configuration_idefics2 import Idefics2Config, Idefics2PerceiverConfig, Idefics2VisionConfig   ...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2Connector`

Occurrences: 2

Context: ...ntext)          return compressed_context   class Idefics2Connector(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2Encoder`

Occurrences: 2

Context: ..._siglip.SiglipEncoder with Siglip->Idefics2 class Idefics2Encoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2EncoderLayer`

Occurrences: 4

Context: ...state)          return hidden_state[:, 0]   class Idefics2EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2ForConditionalGeneration`

Occurrences: 3

Context: ... a language modeling head on top.     """ ) class Idefics2ForConditionalGeneration(Idefics2PreTrainedModel, GenerationMixin):     _t...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2MLP`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class Idefics2MLP(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2Model`

Occurrences: 3

Context: ...oder and Mistral language decoder     """ ) class Idefics2Model(Idefics2PreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2MultiheadAttentionPoolingHead`

Occurrences: 2

Context: ...dAttentionPoolingHead with Siglip->Idefics2 class Idefics2MultiheadAttentionPoolingHead(nn.Module):     """Multihead Attention Pooling.""...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2PerceiverAttention`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Idefics2PerceiverAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2PerceiverLayer`

Occurrences: 3

Context: ...les = ["Idefics2VisionAttention", "Idefics2MLP", "Idefics2PerceiverLayer", "Idefics2DecoderLayer"]     _skip_keys_device_p...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2PerceiverResampler`

Occurrences: 3

Context: ...al_(module.probe)         elif isinstance(module, Idefics2PerceiverResampler):             init.ones_(module.latents)   @auto_...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2PreTrainedModel`

Occurrences: 6

Context: ...dden_state=hidden_states)   @auto_docstring class Idefics2PreTrainedModel(PreTrainedModel):     config: Idefics2Config     ...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2RMSNorm`

Occurrences: 6

Context: ...ing_llama.LlamaRMSNorm with Llama->Idefics2 class Idefics2RMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2VisionAttention`

Occurrences: 4

Context: ...SiglipAttention with Siglip->Idefics2Vision class Idefics2VisionAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2VisionEmbeddings`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class Idefics2VisionEmbeddings(nn.Module):     """     This is a modified versio...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2VisionMLP`

Occurrences: 2

Context: ...iglip.SiglipMLP with Siglip->Idefics2Vision class Idefics2VisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `Idefics2VisionTransformer`

Occurrences: 2

Context: ...at returnss raw image embeddings.     """ ) class Idefics2VisionTransformer(Idefics2PreTrainedModel):     config: Idefics2Vis...

[View in documentation](modeling_idefics2.py_docs.md)

### `Image`

Occurrences: 1

Context: ...     >>> import torch         >>> from PIL import Image         >>> from io import BytesIO          >>> f...

[View in documentation](modeling_idefics2.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...ds, batch_first=True)         self.layernorm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_idefics2.py_docs.md)

### `LongTensor`

Occurrences: 15

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_idefics2.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_idefics2.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...    self.config = config         self.layers = nn.ModuleList([Idefics2EncoderLayer(config) for _ in range(conf...

[View in documentation](modeling_idefics2.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...g.hidden_size))         self.attention = torch.nn.MultiheadAttention(config.hidden_size, config.num_attention_heads, b...

[View in documentation](modeling_idefics2.py_docs.md)

### `Optional`

Occurrences: 53

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_idefics2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_idefics2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Idefics2 model."""  from collections.abc import C...

[View in documentation](modeling_idefics2.py_docs.md)

### `SiglipAttention`

Occurrences: 1

Context: ...d from transformers.models.siglip.modeling_siglip.SiglipAttention with Siglip->Idefics2Vision class Idefics2VisionA...

[View in documentation](modeling_idefics2.py_docs.md)

### `SiglipEncoder`

Occurrences: 1

Context: ...d from transformers.models.siglip.modeling_siglip.SiglipEncoder with Siglip->Idefics2 class Idefics2Encoder(nn.Mo...

[View in documentation](modeling_idefics2.py_docs.md)

### `SiglipEncoderLayer`

Occurrences: 1

Context: ...d from transformers.models.siglip.modeling_siglip.SiglipEncoderLayer.forward     def forward(         self,         hi...

[View in documentation](modeling_idefics2.py_docs.md)

### `SiglipMultiheadAttentionPoolingHead`

Occurrences: 1

Context: ...d from transformers.models.siglip.modeling_siglip.SiglipMultiheadAttentionPoolingHead with Siglip->Idefics2 class Idefics2MultiheadAtte...

[View in documentation](modeling_idefics2.py_docs.md)

### `SiglipVisionEmbeddings`

Occurrences: 1

Context: ... is a modified version of `siglip.modelign_siglip.SiglipVisionEmbeddings` to enable images of variable     resolution.    ...

[View in documentation](modeling_idefics2.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_idefics2.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_idefics2.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_idefics2.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_idefics2.py_docs.md)

### `__init__`

Occurrences: 31

Context: ... images of variable resolutions.     """      def __init__(self, config: Idefics2VisionConfig):         supe...

[View in documentation](modeling_idefics2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_idefics2.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_idefics2.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...diate_size, output_size, bias=False)         self.act_fn = ACT2FN[hidden_act]      def forward(self, x):  ...

[View in documentation](modeling_idefics2.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_idefics2.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...kenizer(["<image>", "<fake_token_around_image>"], add_special_tokens=False).input_ids         >>> EOS_WORDS_IDS = [pro...

[View in documentation](modeling_idefics2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout          self.k_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_idefics2.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...um_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_idefics2.py_docs.md)

### `attention_mask`

Occurrences: 44

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_idefics2.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_idefics2.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_idefics2.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_idefics2.py_docs.md)

### `bad_words_ids`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, bad_words_ids=BAD_WORDS_IDS, max_new_tokens=20)         >>> gen...

[View in documentation](modeling_idefics2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: Idefics2Config     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modeling_idefics2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...okens=20)         >>> generated_texts = processor.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](modeling_idefics2.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...n(config.hidden_size, config.num_attention_heads, batch_first=True)         self.layernorm = nn.LayerNorm(confi...

[View in documentation](modeling_idefics2.py_docs.md)

### `batch_idx`

Occurrences: 2

Context: ...device=pixel_values.device         )          for batch_idx, p_attn_mask in enumerate(patch_attention_mask): ...

[View in documentation](modeling_idefics2.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_idefics2.py_docs.md)

### `bucket_coords_h`

Occurrences: 2

Context: ...onal_coords_w.to(pixel_values.dtype)              bucket_coords_h = torch.bucketize(fractional_coords_h, boundaries...

[View in documentation](modeling_idefics2.py_docs.md)

### `bucket_coords_w`

Occurrences: 2

Context: ...nal_coords_h, boundaries, right=True)             bucket_coords_w = torch.bucketize(fractional_coords_w, boundaries...

[View in documentation](modeling_idefics2.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_idefics2.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_idefics2.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import check_model...

[View in documentation](modeling_idefics2.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_idefics2.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import check_model_inputs from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_idefics2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... the License. """PyTorch Idefics2 model."""  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_idefics2.py_docs.md)

### `compressed_context`

Occurrences: 6

Context: ...           else attention_mask         )          compressed_context = latents         for perceiver_layer in self.lay...

[View in documentation](modeling_idefics2.py_docs.md)

### `custom_intro`

Occurrences: 7

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for Idefics2 model's outputs t...

[View in documentation](modeling_idefics2.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_idefics2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_idefics2.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_idefics2.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...turn_dict          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_idefics2.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_idefics2.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...from_pretrained("HuggingFaceM4/idefics2-8b-base", device_map="auto")          >>> BAD_WORDS_IDS = processor.to...

[View in documentation](modeling_idefics2.py_docs.md)

### `disable_input_require_grads`

Occurrences: 2

Context: ...     make_inputs_require_grads         )      def disable_input_require_grads(self):         self._text_require_grads_hook.remo...

[View in documentation](modeling_idefics2.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...size, intermediate_size, bias=False)         self.down_proj = nn.Linear(intermediate_size, output_size, bias=...

[View in documentation](modeling_idefics2.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...ing(position_ids)         return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_idefics2.py_docs.md)

### `embed_dim`

Occurrences: 29

Context: ...nConfig):         super().__init__()         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_idefics2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ights_keys = {"lm_head.weight": "model.text_model.embed_tokens.weight"}      def __init__(self, config):        ...

[View in documentation](modeling_idefics2.py_docs.md)

### `enable_input_require_grads`

Occurrences: 2

Context: ...image_token_id          self.post_init()      def enable_input_require_grads(self):         """         Enables the gradients ...

[View in documentation](modeling_idefics2.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_idefics2.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...tch_attention_mask, hidden_states.dtype)          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_idefics2.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...         >>> EOS_WORDS_IDS = [processor.tokenizer.eos_token_id]          >>> # Create inputs         >>> prompts...

[View in documentation](modeling_idefics2.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_idefics2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_idefics2.py_docs.md)

### `fake_token_around_image`

Occurrences: 3

Context: ...- The text token sequence is: `tok_1 tok_2 tok_3 <fake_token_around_image> <image> <image> ... <image> <fake_token_around_i...

[View in documentation](modeling_idefics2.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...batch_size, max_nb_patches_h * max_nb_patches_w), fill_value=0, device=pixel_values.device         )          ...

[View in documentation](modeling_idefics2.py_docs.md)

### `forward`

Occurrences: 17

Context: ...ding(self.num_positions, self.embed_dim)      def forward(self, pixel_values: torch.FloatTensor, patch_atte...

[View in documentation](modeling_idefics2.py_docs.md)

### `fractional_coords_h`

Occurrences: 6

Context: ...tion_ids.device, dtype=torch.float32)             fractional_coords_h = h_indices * step_h             fractional_coord...

[View in documentation](modeling_idefics2.py_docs.md)

### `fractional_coords_w`

Occurrences: 6

Context: ...ctional_coords_h = h_indices * step_h             fractional_coords_w = w_indices * step_w              fractional_coor...

[View in documentation](modeling_idefics2.py_docs.md)

### `from`

Occurrences: 37

Context: ...under the License. """PyTorch Idefics2 model."""  from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_idefics2.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...ector(config)         self.text_model = AutoModel.from_config(config.text_config)          self.image_seq_len =...

[View in documentation](modeling_idefics2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...isco.jpg")          >>> processor = AutoProcessor.from_pretrained("HuggingFaceM4/idefics2-8b-base")         >>> mod...

[View in documentation](modeling_idefics2.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...r,     ):         super().__init__()         self.gate_proj = nn.Linear(hidden_size, intermediate_size, bias=...

[View in documentation](modeling_idefics2.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...").to("cuda")          >>> # Generate         >>> generated_ids = model.generate(**inputs, bad_words_ids=BAD_WORD...

[View in documentation](modeling_idefics2.py_docs.md)

### `generated_texts`

Occurrences: 2

Context: ...ids=BAD_WORDS_IDS, max_new_tokens=20)         >>> generated_texts = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_idefics2.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...den_states)         return inputs_embeds      def get_image_features(         self, pixel_values: torch.FloatTensor, p...

[View in documentation](modeling_idefics2.py_docs.md)

### `get_input_embeddings`

Occurrences: 10

Context: ...rm(embed_dim, eps=config.layer_norm_eps)      def get_input_embeddings(self):         return self.embeddings      def se...

[View in documentation](modeling_idefics2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...erConfig, Idefics2VisionConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_idefics2.py_docs.md)

### `get_lowest_module`

Occurrences: 3

Context: ...sion model's embeddings.         """          def get_lowest_module(module):             if len(list(module.children(...

[View in documentation](modeling_idefics2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      # Ignore copy     @auto_docstring   ...

[View in documentation](modeling_idefics2.py_docs.md)

### `h_indices`

Occurrences: 2

Context: ...         step_w = 1.0 / nb_patches_w              h_indices = torch.arange(nb_patches_h, device=position_ids....

[View in documentation](modeling_idefics2.py_docs.md)

### `head_dim`

Occurrences: 21

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_idefics2.py_docs.md)

### `hidden_act`

Occurrences: 11

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_idefics2.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...of image hidden states of size (1, image_seq_len, hidden_dim), where 1 is for batch_size of 1 image and hidden...

[View in documentation](modeling_idefics2.py_docs.md)

### `hidden_size`

Occurrences: 44

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_idefics2.py_docs.md)

### `hidden_state`

Occurrences: 11

Context: ...fig.hidden_size,         )      def forward(self, hidden_state):         batch_size = hidden_state.shape[0]     ...

[View in documentation](modeling_idefics2.py_docs.md)

### `hidden_states`

Occurrences: 63

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_idefics2.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ...ing the padding images i.e. pixel_values of size (image_batch_size, 3, height, width) where         image_batch_size...

[View in documentation](modeling_idefics2.py_docs.md)

### `image_hidden_states`

Occurrences: 49

Context: ...      input) to speed up sequential decoding.     image_hidden_states (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_idefics2.py_docs.md)

### `image_seq_len`

Occurrences: 3

Context: ...del.from_config(config.text_config)          self.image_seq_len = config.perceiver_config.resampler_n_latents    ...

[View in documentation](modeling_idefics2.py_docs.md)

### `image_size`

Occurrences: 13

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_idefics2.py_docs.md)

### `image_token_id`

Occurrences: 9

Context: ...perceiver_config.resampler_n_latents         self.image_token_id = self.config.image_token_id          self.post_i...

[View in documentation](modeling_idefics2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...lForImageTextToText         >>> from transformers.image_utils import load_image          >>> # Note that passin...

[View in documentation](modeling_idefics2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_idefics2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_idefics2.py_docs.md)

### `input_context_norm`

Occurrences: 2

Context: ....hidden_size, eps=self.rms_norm_eps)         self.input_context_norm = Idefics2RMSNorm(self.hidden_size, eps=self.rms_...

[View in documentation](modeling_idefics2.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_idefics2.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...To fit the format of that sequence, `input_ids`, `input_embeds`, `attention_mask` are all 3 adapted to insert th...

[View in documentation](modeling_idefics2.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ...ue)      def inputs_merger(         self,         input_ids: torch.LongTensor,         inputs_embeds: Optiona...

[View in documentation](modeling_idefics2.py_docs.md)

### `input_latents_norm`

Occurrences: 2

Context: ....rms_norm_eps = config.rms_norm_eps          self.input_latents_norm = Idefics2RMSNorm(self.hidden_size, eps=self.rms_...

[View in documentation](modeling_idefics2.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...defics2Config     base_model_prefix = "model"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_idefics2.py_docs.md)

### `inputs_embeds`

Occurrences: 31

Context: ..._docstring     def forward(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](modeling_idefics2.py_docs.md)

### `inputs_merger`

Occurrences: 2

Context: ...f.text_model.set_input_embeddings(value)      def inputs_merger(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_idefics2.py_docs.md)

### `intermediate_size`

Occurrences: 11

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_idefics2.py_docs.md)

### `is_causal`

Occurrences: 6

Context: ...lf.embed_dim)          # Ignore copy         self.is_causal = False      def forward(         self,         h...

[View in documentation](modeling_idefics2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...ttention blocks and optionally if         `config.is_encoder_decoder=True` in the cross-attention blocks) that can be ...

[View in documentation](modeling_idefics2.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ....dropout = config.attention_dropout          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_idefics2.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_idefics2.py_docs.md)

### `kv_seq_len`

Occurrences: 3

Context: ...""         bsz, q_len, _ = latents.size()         kv_seq_len = q_len + context.size()[1]          hidden_state...

[View in documentation](modeling_idefics2.py_docs.md)

### `last_hidden_state`

Occurrences: 12

Context: ...aseModelOutputWithPast(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_idefics2.py_docs.md)

### `latent_attention_mask`

Occurrences: 2

Context: ...context.shape[0], *self.latents.size()))          latent_attention_mask = torch.ones(             (attention_mask.size(0)...

[View in documentation](modeling_idefics2.py_docs.md)

### `layer_idx`

Occurrences: 6

Context: ...ention(nn.Module):     def __init__(self, config, layer_idx: Optional[int] = None) -> None:         """Percei...

[View in documentation](modeling_idefics2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         # Ignore copy         self.mlp = Idefics...

[View in documentation](modeling_idefics2.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_idefics2.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.text_model.embed_tokens.weight"} ...

[View in documentation](modeling_idefics2.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...         >>> from transformers.image_utils import load_image          >>> # Note that passing the image urls (...

[View in documentation](modeling_idefics2.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_idefics2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_idefics2.py_docs.md)

### `make_inputs_require_grads`

Occurrences: 6

Context: ...t_module(list(module.children())[0])          def make_inputs_require_grads(module, input, output):             output.requir...

[View in documentation](modeling_idefics2.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...beds.dtype)         inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_hidden_states)         ...

[View in documentation](modeling_idefics2.py_docs.md)

### `max_heights`

Occurrences: 1

Context: ... image padding -> (batch_size, max_num_images, 3, max_heights, max_widths) where         max_num_images is the ...

[View in documentation](modeling_idefics2.py_docs.md)

### `max_im_h`

Occurrences: 2

Context: ...olTensor) -> torch.Tensor:         batch_size, _, max_im_h, max_im_w = pixel_values.shape          patch_emb...

[View in documentation](modeling_idefics2.py_docs.md)

### `max_im_w`

Occurrences: 2

Context: ...-> torch.Tensor:         batch_size, _, max_im_h, max_im_w = pixel_values.shape          patch_embeds = self...

[View in documentation](modeling_idefics2.py_docs.md)

### `max_nb_patches_h`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          max_nb_patches_h, max_nb_patches_w = max_im_h // self.patch_size, ...

[View in documentation](modeling_idefics2.py_docs.md)

### `max_nb_patches_w`

Occurrences: 2

Context: ...ten(2).transpose(1, 2)          max_nb_patches_h, max_nb_patches_w = max_im_h // self.patch_size, max_im_w // self.p...

[View in documentation](modeling_idefics2.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...l.generate(**inputs, bad_words_ids=BAD_WORDS_IDS, max_new_tokens=20)         >>> generated_texts = processor.batch...

[View in documentation](modeling_idefics2.py_docs.md)

### `max_num_images`

Occurrences: 3

Context: ...     the model have image padding -> (batch_size, max_num_images, 3, max_heights, max_widths) where         max_nu...

[View in documentation](modeling_idefics2.py_docs.md)

### `max_widths`

Occurrences: 1

Context: ...g -> (batch_size, max_num_images, 3, max_heights, max_widths) where         max_num_images is the maximum numb...

[View in documentation](modeling_idefics2.py_docs.md)

### `modality_projection`

Occurrences: 2

Context: ... config):         super().__init__()         self.modality_projection = Idefics2MLP(             hidden_size=config.vis...

[View in documentation](modeling_idefics2.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ved to the model, we can remove this fn)          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_idefics2.py_docs.md)

### `modelign_siglip`

Occurrences: 1

Context: ...    """     This is a modified version of `siglip.modelign_siglip.SiglipVisionEmbeddings` to enable images of varia...

[View in documentation](modeling_idefics2.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_idefics2.py_docs.md)

### `modeling_clip`

Occurrences: 1

Context: ...er"""      # Copied from transformers.models.clip.modeling_clip.CLIPAttention.__init__     def __init__(self, con...

[View in documentation](modeling_idefics2.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_idefics2.py_docs.md)

### `modeling_idefics`

Occurrences: 1

Context: ...  """ ) # Copied from transformers.models.idefics.modeling_idefics.IdeficsCausalLMOutputWithPast with Idefics->Idefi...

[View in documentation](modeling_idefics2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_idefics2.py_docs.md)

### `modeling_llama`

Occurrences: 2

Context: ..._state)   # Copied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tens...

[View in documentation](modeling_idefics2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput from ...model...

[View in documentation](modeling_idefics2.py_docs.md)

### `modeling_siglip`

Occurrences: 5

Context: ...eights   # Copied from transformers.models.siglip.modeling_siglip.SiglipAttention with Siglip->Idefics2Vision class...

[View in documentation](modeling_idefics2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_idefics2.py_docs.md)

### `n_latents`

Occurrences: 6

Context: ...  latents (`torch.Tensor`): Tensor of shape [bsz, n_latents, embed_dim] representing fixed length latents to ...

[View in documentation](modeling_idefics2.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...eat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_idefics2.py_docs.md)

### `nb_patches_h`

Occurrences: 3

Context: ...k in enumerate(patch_attention_mask):             nb_patches_h = p_attn_mask[:, 0].sum()             nb_patches_...

[View in documentation](modeling_idefics2.py_docs.md)

### `nb_patches_w`

Occurrences: 3

Context: ...b_patches_h = p_attn_mask[:, 0].sum()             nb_patches_w = p_attn_mask[0].sum()              step_h = 1.0 ...

[View in documentation](modeling_idefics2.py_docs.md)

### `nb_values_per_image`

Occurrences: 2

Context: ...dding images - padding images are full 0.         nb_values_per_image = pixel_values.shape[1:].numel()         real_ima...

[View in documentation](modeling_idefics2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...   _supports_attention_backend = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_heads`

Occurrences: 15

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Ide...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_images`

Occurrences: 5

Context: ...the output of the image embeddings, `(batch_size, num_images,         sequence_length, hidden_size)`.         ...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_images_per_sample`

Occurrences: 1

Context: ...h) where         image_batch_size would be 7 when num_images_per_sample=[1, 3, 1, 2] and max_num_images would be 3.      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_key_value_groups`

Occurrences: 4

Context: ...t = 0.0,     **kwargs, ):     if hasattr(module, "num_key_value_groups"):         key = repeat_kv(key, module.num_key_va...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_key_value_heads`

Occurrences: 11

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...= self.image_size // self.patch_size         self.num_patches = self.num_patches_per_side**2         self.num_p...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_patches_height`

Occurrences: 1

Context: ...n_mask (`torch.BoolTensor` of shape `(batch_size, num_patches_height, num_patches_width)`, *optional*):             Th...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_patches_per_side`

Occurrences: 5

Context: ...         padding="valid",         )          self.num_patches_per_side = self.image_size // self.patch_size         self...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_patches_width`

Occurrences: 1

Context: ...ensor` of shape `(batch_size, num_patches_height, num_patches_width)`, *optional*):             The attention mask fo...

[View in documentation](modeling_idefics2.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...tches = self.num_patches_per_side**2         self.num_positions = self.num_patches         self.position_embeddin...

[View in documentation](modeling_idefics2.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modeling_idefics2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_idefics2.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `output_attentions`

Occurrences: 9

Context: ...ntaining cached key and value states.             output_attentions (`bool`, *optional*, defaults to `False`): Whethe...

[View in documentation](modeling_idefics2.py_docs.md)

### `output_hidden_states`

Occurrences: 7

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_idefics2.py_docs.md)

### `output_size`

Occurrences: 5

Context: ...ize: int,         intermediate_size: int,         output_size: int,         hidden_act: str,     ):         sup...

[View in documentation](modeling_idefics2.py_docs.md)

### `p_attn_mask`

Occurrences: 4

Context: ...l_values.device         )          for batch_idx, p_attn_mask in enumerate(patch_attention_mask):             n...

[View in documentation](modeling_idefics2.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...       self.padding_idx = self.config.text_config.pad_token_id         self.vocab_size = self.config.text_config...

[View in documentation](modeling_idefics2.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.padding_idx = self.config.text_config.pad_token_id         se...

[View in documentation](modeling_idefics2.py_docs.md)

### `past_key_values`

Occurrences: 35

Context: ...utput of the last layer of the model.         If `past_key_values` is used only the last hidden-state of the sequen...

[View in documentation](modeling_idefics2.py_docs.md)

### `patch_attention_mask`

Occurrences: 22

Context: ...ef forward(self, pixel_values: torch.FloatTensor, patch_attention_mask: torch.BoolTensor) -> torch.Tensor:         batch...

[View in documentation](modeling_idefics2.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...self.patch_size = config.patch_size          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_idefics2.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ... max_im_h, max_im_w = pixel_values.shape          patch_embeds = self.patch_embedding(pixel_values)         embe...

[View in documentation](modeling_idefics2.py_docs.md)

### `patch_size`

Occurrences: 19

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.patch_embedding...

[View in documentation](modeling_idefics2.py_docs.md)

### `patches_subgrid`

Occurrences: 4

Context: ...ze = self.config.vision_config.patch_size         patches_subgrid = pixel_attention_mask.unfold(dimension=1, size=p...

[View in documentation](modeling_idefics2.py_docs.md)

### `perceiver_config`

Occurrences: 2

Context: ... = Idefics2PerceiverResampler._from_config(config.perceiver_config)      def forward(self, image_hidden_states, atte...

[View in documentation](modeling_idefics2.py_docs.md)

### `perceiver_layer`

Occurrences: 2

Context: ...         compressed_context = latents         for perceiver_layer in self.layers:             compressed_context = ...

[View in documentation](modeling_idefics2.py_docs.md)

### `perceiver_resampler`

Occurrences: 2

Context: ...ig.text_config.hidden_act,         )         self.perceiver_resampler = Idefics2PerceiverResampler._from_config(config....

[View in documentation](modeling_idefics2.py_docs.md)

### `pixel_attention_mask`

Occurrences: 24

Context: ...s(         self, pixel_values: torch.FloatTensor, pixel_attention_mask: Optional[torch.LongTensor] = None     ):        ...

[View in documentation](modeling_idefics2.py_docs.md)

### `pixel_values`

Occurrences: 51

Context: ...positions, self.embed_dim)      def forward(self, pixel_values: torch.FloatTensor, patch_attention_mask: torch.B...

[View in documentation](modeling_idefics2.py_docs.md)

### `pos_ids`

Occurrences: 2

Context: ...al_coords_w, boundaries, right=True)              pos_ids = (bucket_coords_h[:, None] * self.num_patches_pe...

[View in documentation](modeling_idefics2.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...elf.num_positions = self.num_patches         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_idefics2.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...ide, device=pixel_values.device         )         position_ids = torch.full(             size=(batch_size, max_n...

[View in documentation](modeling_idefics2.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...tention(config, layer_idx=layer_idx)         self.post_attention_layernorm = Idefics2RMSNorm(self.hidden_size, eps=self.rms_...

[View in documentation](modeling_idefics2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...ken_id = self.config.image_token_id          self.post_init()      def enable_input_require_grads(self):     ...

[View in documentation](modeling_idefics2.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...lf.encoder = Idefics2Encoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_idefics2.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_idefics2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_idefics2.py_docs.md)

### `q_len`

Occurrences: 4

Context: ..._key_values for caching.         """         bsz, q_len, _ = latents.size()         kv_seq_len = q_len + ...

[View in documentation](modeling_idefics2.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `real_images_inds`

Occurrences: 3

Context: ...er_image = pixel_values.shape[1:].numel()         real_images_inds = (pixel_values == 0.0).sum(dim=(-1, -2, -3)) != ...

[View in documentation](modeling_idefics2.py_docs.md)

### `register_forward_hook`

Occurrences: 4

Context: ..._require_grads_hook = self.get_input_embeddings().register_forward_hook(make_inputs_require_grads)         self._vision_r...

[View in documentation](modeling_idefics2.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_idefics2.py_docs.md)

### `repeat_kv`

Occurrences: 4

Context: ...tr(module, "num_key_value_groups"):         key = repeat_kv(key, module.num_key_value_groups)         value =...

[View in documentation](modeling_idefics2.py_docs.md)

### `requests`

Occurrences: 1

Context: ...   Example:          ```python         >>> import requests         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_idefics2.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...omment-1913675032          Override to set output.requires_grad = True for both the decoder's and vision model's ...

[View in documentation](modeling_idefics2.py_docs.md)

### `requires_grad_`

Occurrences: 2

Context: ..._grads(module, input, output):             output.requires_grad_(True)          self._text_require_grads_hook = se...

[View in documentation](modeling_idefics2.py_docs.md)

### `resampler_depth`

Occurrences: 2

Context: ...g.resampler_n_latents         self.depth = config.resampler_depth         self.rms_norm_eps = config.rms_norm_eps  ...

[View in documentation](modeling_idefics2.py_docs.md)

### `resampler_head_dim`

Occurrences: 1

Context: ....resampler_n_heads         self.head_dim = config.resampler_head_dim         self.num_key_value_heads = config.num_key...

[View in documentation](modeling_idefics2.py_docs.md)

### `resampler_n_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.resampler_n_heads         self.head_dim = config.resampler_head_dim...

[View in documentation](modeling_idefics2.py_docs.md)

### `resampler_n_latents`

Occurrences: 3

Context: ...onfig.hidden_size         self.n_latents = config.resampler_n_latents         self.depth = config.resampler_depth      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...age_hidden_states,             )          kwargs["return_dict"] = True         outputs = self.text_model(      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...cessor(images=images, text=prompts, padding=True, return_tensors="pt").to("cuda")          >>> # Generate         ...

[View in documentation](modeling_idefics2.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ... self.depth = config.resampler_depth         self.rms_norm_eps = config.rms_norm_eps          self.input_latents...

[View in documentation](modeling_idefics2.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ... self.embed_dim = config.hidden_size         self.self_attn = Idefics2VisionAttention(config)         self.la...

[View in documentation](modeling_idefics2.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             context (`torch.FloatTen...

[View in documentation](modeling_idefics2.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ...e: Batch x Time x Channel"""          batch_size, seq_length, embed_dim = hidden_states.shape          queries...

[View in documentation](modeling_idefics2.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_idefics2.py_docs.md)

### `set_input_embeddings`

Occurrences: 5

Context: ...gs(self):         return self.embeddings      def set_input_embeddings(self, value):         self.embeddings = value    ...

[View in documentation](modeling_idefics2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ted_texts = processor.batch_decode(generated_ids, skip_special_tokens=True)          >>> print(generated_texts)        ...

[View in documentation](modeling_idefics2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_idefics2.py_docs.md)

### `special_image_mask`

Occurrences: 7

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_idefics2.py_docs.md)

### `step_h`

Occurrences: 2

Context: ... nb_patches_w = p_attn_mask[0].sum()              step_h = 1.0 / nb_patches_h             step_w = 1.0 / n...

[View in documentation](modeling_idefics2.py_docs.md)

### `step_w`

Occurrences: 2

Context: ...          step_h = 1.0 / nb_patches_h             step_w = 1.0 / nb_patches_w              h_indices = tor...

[View in documentation](modeling_idefics2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["Idefics2VisionAt...

[View in documentation](modeling_idefics2.py_docs.md)

### `text_config`

Occurrences: 10

Context: ...hidden_size,             intermediate_size=config.text_config.intermediate_size,             output_size=config...

[View in documentation](modeling_idefics2.py_docs.md)

### `text_model`

Occurrences: 9

Context: ...onnector = Idefics2Connector(config)         self.text_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ..._4d_attention_mask(attention_mask, latents.dtype, tgt_len=self.n_latents)             if self.config._attn_...

[View in documentation](modeling_idefics2.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ... self.embeddings = value      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `torch`

Occurrences: 125

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_idefics2.py_docs.md)

### `transformers`

Occurrences: 13

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidd...

[View in documentation](modeling_idefics2.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...sor, AutoModelForImageTextToText         >>> from transformers.image_utils import load_image          >>> # Note that passin...

[View in documentation](modeling_idefics2.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPAttention.__init__`

Occurrences: 1

Context: ...tion Is All You Need' paper"""      # Copied from transformers.models.clip.modeling_clip.CLIPAttention.__init__     def __init__(self, config):         super()._...

[View in documentation](modeling_idefics2.py_docs.md)

### `transformers.models.idefics.modeling_idefics.IdeficsCausalLMOutputWithPast`

Occurrences: 1

Context: ... autoregressive) outputs.     """ ) # Copied from transformers.models.idefics.modeling_idefics.IdeficsCausalLMOutputWithPast with Idefics->Idefics2 class Idefics2CausalLMOutp...

[View in documentation](modeling_idefics2.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRMSNorm`

Occurrences: 1

Context: ...ue_heads * n_rep, slen, head_dim)   # Copied from transformers.models.llama.modeling_llama.LlamaRMSNorm with Llama->Idefics2 class Idefics2RMSNorm(nn.Mod...

[View in documentation](modeling_idefics2.py_docs.md)

### `transformers.models.llama.modeling_llama.repeat_kv`

Occurrences: 1

Context: ...t_hidden_state=last_hidden_state)   # Copied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_idefics2.py_docs.md)

### `transformers.models.siglip.modeling_siglip.SiglipAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.siglip.modeling_siglip.SiglipAttention with Siglip->Idefics2Vision class Idefics2VisionA...

[View in documentation](modeling_idefics2.py_docs.md)

### `transformers.models.siglip.modeling_siglip.SiglipEncoder`

Occurrences: 1

Context: ...tes          return hidden_states   # Copied from transformers.models.siglip.modeling_siglip.SiglipEncoder with Siglip->Idefics2 class Idefics2Encoder(nn.Mo...

[View in documentation](modeling_idefics2.py_docs.md)

### `transformers.models.siglip.modeling_siglip.SiglipEncoderLayer.forward`

Occurrences: 1

Context: ..._norm_eps)      @auto_docstring     # Copied from transformers.models.siglip.modeling_siglip.SiglipEncoderLayer.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_idefics2.py_docs.md)

### `transformers.models.siglip.modeling_siglip.SiglipMLP`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.siglip.modeling_siglip.SiglipMLP with Siglip->Idefics2Vision class Idefics2VisionM...

[View in documentation](modeling_idefics2.py_docs.md)

### `transformers.models.siglip.modeling_siglip.SiglipMultiheadAttentionPoolingHead`

Occurrences: 1

Context: ....gate_proj(x)) * self.up_proj(x))   # Copied from transformers.models.siglip.modeling_siglip.SiglipMultiheadAttentionPoolingHead with Siglip->Idefics2 class Idefics2MultiheadAtte...

[View in documentation](modeling_idefics2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_idefics2.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...size, intermediate_size, bias=False)         self.up_proj = nn.Linear(hidden_size, intermediate_size, bias=...

[View in documentation](modeling_idefics2.py_docs.md)

### `use_cache`

Occurrences: 17

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_idefics2.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # decoder outputs consists of (dec_featu...

[View in documentation](modeling_idefics2.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_idefics2.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_idefics2.py_docs.md)

### `vector_fake_tok_around_image`

Occurrences: 1

Context: ...sequence: `vector_tok_1 vector_tok_2 vector_tok_3 vector_fake_tok_around_image {sequence of image_seq_len image hidden states} v...

[View in documentation](modeling_idefics2.py_docs.md)

### `vector_fake_toke_around_image`

Occurrences: 1

Context: ...e {sequence of image_seq_len image hidden states} vector_fake_toke_around_image vector_tok_4`. That sequence is fed to the LM.   ...

[View in documentation](modeling_idefics2.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...ion = Idefics2MLP(             hidden_size=config.vision_config.hidden_size,             intermediate_size=config...

[View in documentation](modeling_idefics2.py_docs.md)

### `vision_model`

Occurrences: 5

Context: ... self.config.text_config.vocab_size          self.vision_model = Idefics2VisionTransformer._from_config(config.v...

[View in documentation](modeling_idefics2.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_idefics2.py_docs.md)

### `w_indices`

Occurrences: 2

Context: ...tion_ids.device, dtype=torch.float32)             w_indices = torch.arange(nb_patches_w, device=position_ids....

[View in documentation](modeling_idefics2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...t_checkpointing and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modeling_idefics2.py_docs.md)

