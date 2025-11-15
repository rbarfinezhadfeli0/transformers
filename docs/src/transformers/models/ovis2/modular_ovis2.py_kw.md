# Keywords: modular_ovis2.py

**File**: `src/transformers/models/ovis2/modular_ovis2.py`
**Keywords extracted**: 159

---

## Keyword Index

### `Aimv2Attention`

Occurrences: 2

Context: ...n_return_tuple from ..aimv2.modeling_aimv2 import Aimv2Attention, Aimv2EncoderLayer from ..auto import AutoModel f...

[View in documentation](modular_ovis2.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...   def multi_modal_projector(self):         raise AttributeError("Not needed for Ovis2")      def get_image_featur...

[View in documentation](modular_ovis2.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...v2Attention, Aimv2EncoderLayer from ..auto import AutoModel from ..llama.modeling_llama import LlamaMLP, Llam...

[View in documentation](modular_ovis2.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, Ovis2ForConditionalGeneration          >>> model...

[View in documentation](modular_ovis2.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_ovis2.py_docs.md)

### `Cache`

Occurrences: 3

Context: ... from torch import nn  from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modular_ovis2.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...vis2")      def forward(self, pixel_values: torch.FloatTensor) -> torch.Tensor:         target_dtype = self.pat...

[View in documentation](modular_ovis2.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modular_ovis2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_ovis2.py_docs.md)

### `Image`

Occurrences: 2

Context: ...e:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modular_ovis2.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...bias=False,         )         self.head_norm = nn.LayerNorm(self.vocab_size - self.num_visual_indicator_token...

[View in documentation](modular_ovis2.py_docs.md)

### `LlamaMLP`

Occurrences: 2

Context: ...port AutoModel from ..llama.modeling_llama import LlamaMLP, LlamaRMSNorm from ..llava.modeling_llava import ...

[View in documentation](modular_ovis2.py_docs.md)

### `LlavaForConditionalGeneration`

Occurrences: 2

Context: ..., LlamaRMSNorm from ..llava.modeling_llava import LlavaForConditionalGeneration, LlavaModel from ..llava_next.modeling_llava_next...

[View in documentation](modular_ovis2.py_docs.md)

### `LlavaModel`

Occurrences: 2

Context: ...eling_llava import LlavaForConditionalGeneration, LlavaModel from ..llava_next.modeling_llava_next import Llav...

[View in documentation](modular_ovis2.py_docs.md)

### `LlavaNextCausalLMOutputWithPast`

Occurrences: 2

Context: ...odel from ..llava_next.modeling_llava_next import LlavaNextCausalLMOutputWithPast, LlavaNextModelOutputWithPast from ..siglip.model...

[View in documentation](modular_ovis2.py_docs.md)

### `LlavaNextModelOutputWithPast`

Occurrences: 2

Context: ...lava_next import LlavaNextCausalLMOutputWithPast, LlavaNextModelOutputWithPast from ..siglip.modeling_siglip import SiglipEncode...

[View in documentation](modular_ovis2.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_ovis2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList([Ovis2VisionEncoderLayer(config) for _ in range(c...

[View in documentation](modular_ovis2.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...def interpolate_pos_encoding(self):         raise NotImplementedError("Not needed for Ovis2")      def forward(self, pi...

[View in documentation](modular_ovis2.py_docs.md)

### `Optional`

Occurrences: 27

Context: ...nder the License.  import math from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2CausalLMOutputWithPast`

Occurrences: 3

Context: ...t(LlavaNextModelOutputWithPast):     pass   class Ovis2CausalLMOutputWithPast(LlavaNextCausalLMOutputWithPast):     pass   clas...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2Config`

Occurrences: 4

Context: ...VisionEmbeddings from .configuration_ovis2 import Ovis2Config, Ovis2VisionConfig   def hard_softmax(logits: tor...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2ForConditionalGeneration`

Occurrences: 4

Context: ...None else None,         )   @auto_docstring class Ovis2ForConditionalGeneration(LlavaForConditionalGeneration, GenerationMixin): ...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2Model`

Occurrences: 2

Context: ...ogits, dim=-1)          return prob_token   class Ovis2Model(LlavaModel):     _checkpoint_conversion_mapping =...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2ModelOutputWithPast`

Occurrences: 3

Context: ... y_soft.detach() + y_soft      return ret   class Ovis2ModelOutputWithPast(LlavaNextModelOutputWithPast):     pass   class O...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2PreTrainedModel`

Occurrences: 3

Context: ... torch.matmul(visual_tokens, self.weight)   class Ovis2PreTrainedModel(PreTrainedModel):     config: Ovis2Config     bas...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2RMSNorm`

Occurrences: 3

Context: ...lavaNextCausalLMOutputWithPast):     pass   class Ovis2RMSNorm(LlamaRMSNorm):     pass   class Ovis2VisionMLP(Ll...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2VisionAttention`

Occurrences: 2

Context: ....position_ids)          return embeddings   class Ovis2VisionAttention(Aimv2Attention):     pass   class Ovis2VisionEnco...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2VisionEmbeddings`

Occurrences: 2

Context: ... class Ovis2VisionMLP(LlamaMLP):     pass   class Ovis2VisionEmbeddings(SiglipVisionEmbeddings):     def __init__(self, c...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2VisionEncoder`

Occurrences: 2

Context: ...EncoderLayer(Aimv2EncoderLayer):     pass   class Ovis2VisionEncoder(SiglipEncoder):     def __init__(self, config: Ov...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2VisionEncoderLayer`

Occurrences: 2

Context: ...VisionAttention(Aimv2Attention):     pass   class Ovis2VisionEncoderLayer(Aimv2EncoderLayer):     pass   class Ovis2VisionE...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2VisionMLP`

Occurrences: 1

Context: ...lass Ovis2RMSNorm(LlamaRMSNorm):     pass   class Ovis2VisionMLP(LlamaMLP):     pass   class Ovis2VisionEmbeddings...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2VisionModel`

Occurrences: 2

Context: ...ue     _supports_attention_backend = True   class Ovis2VisionModel(Ovis2PreTrainedModel):     config: Ovis2VisionCon...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2VisionTransformer`

Occurrences: 2

Context: ...elOutput(last_hidden_state=hidden_states)   class Ovis2VisionTransformer(nn.Module):     def __init__(self, config: Ovis2V...

[View in documentation](modular_ovis2.py_docs.md)

### `Ovis2VisualEmbeddingTable`

Occurrences: 2

Context: ...tput(last_hidden_state=last_hidden_state)   class Ovis2VisualEmbeddingTable(nn.Embedding):     def forward(self, visual_token...

[View in documentation](modular_ovis2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_ovis2.py_docs.md)

### `SiglipEncoder`

Occurrences: 2

Context: ...tputWithPast from ..siglip.modeling_siglip import SiglipEncoder, SiglipVisionEmbeddings from .configuration_ovis2...

[View in documentation](modular_ovis2.py_docs.md)

### `SiglipVisionEmbeddings`

Occurrences: 2

Context: ...om ..siglip.modeling_siglip import SiglipEncoder, SiglipVisionEmbeddings from .configuration_ovis2 import Ovis2Config, Ovi...

[View in documentation](modular_ovis2.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ..aimv2.mo...

[View in documentation](modular_ovis2.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_ovis2.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...sqrt_l * sqrt_l != seq_len:                 raise ValueError("Token sequence length must be a perfect square")...

[View in documentation](modular_ovis2.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...VisionEmbeddings(SiglipVisionEmbeddings):     def __init__(self, config: Ovis2VisionConfig):         super()...

[View in documentation](modular_ovis2.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...ard(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_ovis2.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ..aimv2.modeling_aimv2 imp...

[View in documentation](modular_ovis2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: Ovis2Config     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modular_ovis2.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...*inputs, max_new_tokens=15)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True)[0]       ...

[View in documentation](modular_ovis2.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...eatures = self.vision_tower(pixel_values)         batch_size, img_seq_len, _ = image_features.shape         pa...

[View in documentation](modular_ovis2.py_docs.md)

### `cache_position`

Occurrences: 6

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         logit...

[View in documentation](modular_ovis2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...Union  import torch from torch import nn  from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modular_ovis2.py_docs.md)

### `can_return_tuple`

Occurrences: 5

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ..aimv2.modeling_aimv2 import Aimv2Attention...

[View in documentation](modular_ovis2.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modular_ovis2.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...n_states = self.embeddings(pixel_values)          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modular_ovis2.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...al_indicator_features[i]                         .expand_as(inputs_embeds[mask])                         .to(...

[View in documentation](modular_ovis2.py_docs.md)

### `forward`

Occurrences: 8

Context: ...ImplementedError("Not needed for Ovis2")      def forward(self, pixel_values: torch.FloatTensor) -> torch.T...

[View in documentation](modular_ovis2.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...token_ids         self.language_model = AutoModel.from_config(config.text_config)         del self.multi_modal_...

[View in documentation](modular_ovis2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...        >>> model = Ovis2ForConditionalGeneration.from_pretrained("thisisiron/Ovis2-2B-hf")         >>> processor =...

[View in documentation](modular_ovis2.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(**inputs, max_new_tokens=15)    ...

[View in documentation](modular_ovis2.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...)         del self.multi_modal_projector      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_ovis2.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          if pixel_values is not None...

[View in documentation](modular_ovis2.py_docs.md)

### `get_placeholder_mask`

Occurrences: 1

Context: ...el_values)              special_image_mask = self.get_placeholder_mask(                 input_ids,                 input...

[View in documentation](modular_ovis2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...ig.hidden_size, config.rms_norm_eps)         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modular_ovis2.py_docs.md)

### `gumbel_argmax`

Occurrences: 1

Context: ...ts)          if self.config.tokenize_function == "gumbel_argmax":             prob_token = nn.functional.gumbel_s...

[View in documentation](modular_ovis2.py_docs.md)

### `gumbel_softmax`

Occurrences: 1

Context: ...l_argmax":             prob_token = nn.functional.gumbel_softmax(logits, dim=-1, hard=True)         elif self.conf...

[View in documentation](modular_ovis2.py_docs.md)

### `hard_softmax`

Occurrences: 2

Context: ...ovis2 import Ovis2Config, Ovis2VisionConfig   def hard_softmax(logits: torch.Tensor, dim: int):     y_soft = log...

[View in documentation](modular_ovis2.py_docs.md)

### `head_linear`

Occurrences: 2

Context: ... self.vocab_size = config.vocab_size         self.head_linear = nn.Linear(             config.hidden_size * con...

[View in documentation](modular_ovis2.py_docs.md)

### `head_norm`

Occurrences: 2

Context: ...s,             bias=False,         )         self.head_norm = nn.LayerNorm(self.vocab_size - self.num_visual_...

[View in documentation](modular_ovis2.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...dden_stride > 1:             num_images, seq_len, hidden_dim = last_hidden_state.shape             hidden_stri...

[View in documentation](modular_ovis2.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...nfig)         self.rms_norm = Ovis2RMSNorm(config.hidden_size, config.rms_norm_eps)      def interpolate_pos_en...

[View in documentation](modular_ovis2.py_docs.md)

### `hidden_states`

Occurrences: 12

Context: ...formersKwargs],     ) -> BaseModelOutput:         hidden_states = inputs_embeds         for encoder_layer in self...

[View in documentation](modular_ovis2.py_docs.md)

### `hidden_stride`

Occurrences: 14

Context: ...n.Linear(             config.hidden_size * config.hidden_stride * config.hidden_stride,             self.vocab_si...

[View in documentation](modular_ovis2.py_docs.md)

### `im_end`

Occurrences: 1

Context: ... "<|im_start|>user\n<image>\nDescribe the image.<|im_end|>\n<|im_start|>assistant\n"         >>> url = "ht...

[View in documentation](modular_ovis2.py_docs.md)

### `im_start`

Occurrences: 2

Context: ...thisisiron/Ovis2-2B-hf")          >>> prompt = "<|im_start|>user\n<image>\nDescribe the image.<|im_end|>\n<|...

[View in documentation](modular_ovis2.py_docs.md)

### `image_features`

Occurrences: 16

Context: ....FloatTensor,     ) -> torch.FloatTensor:         image_features = self.vision_tower(pixel_values)         batch_s...

[View in documentation](modular_ovis2.py_docs.md)

### `image_hidden_states`

Occurrences: 3

Context: ...       attentions=outputs.attentions,             image_hidden_states=image_features if pixel_values is not None else N...

[View in documentation](modular_ovis2.py_docs.md)

### `img_seq_len`

Occurrences: 2

Context: ...lf.vision_tower(pixel_values)         batch_size, img_seq_len, _ = image_features.shape         padding_tensor ...

[View in documentation](modular_ovis2.py_docs.md)

### `input_ids`

Occurrences: 11

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modular_ovis2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...: Ovis2Config     base_model_prefix = "model"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modular_ovis2.py_docs.md)

### `inputs_embeds`

Occurrences: 24

Context: ..._docstring     def forward(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](modular_ovis2.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 1

Context: ...config.hidden_size, config.rms_norm_eps)      def interpolate_pos_encoding(self):         raise NotImplementedError("Not nee...

[View in documentation](modular_ovis2.py_docs.md)

### `language_model`

Occurrences: 2

Context: ... = config.visual_indicator_token_ids         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modular_ovis2.py_docs.md)

### `last_hidden_state`

Occurrences: 20

Context: ...n_mask, **kwargs)          return BaseModelOutput(last_hidden_state=hidden_states)   class Ovis2VisionTransformer(nn....

[View in documentation](modular_ovis2.py_docs.md)

### `legacy_contiguous_format`

Occurrences: 1

Context: ...rd = torch.zeros_like(logits, memory_format=torch.legacy_contiguous_format).scatter_(dim, index, 1.0)     ret = y_hard - y_s...

[View in documentation](modular_ovis2.py_docs.md)

### `llava_next`

Occurrences: 1

Context: ... LlavaForConditionalGeneration, LlavaModel from ..llava_next.modeling_llava_next import LlavaNextCausalLMOutpu...

[View in documentation](modular_ovis2.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.lm_head = nn.Linear(config.hidden_size, config.vocab_size...

[View in documentation](modular_ovis2.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modular_ovis2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_ovis2.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)              ...

[View in documentation](modular_ovis2.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from typing import Optional, Union  import torch ...

[View in documentation](modular_ovis2.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...      >>> generate_ids = model.generate(**inputs, max_new_tokens=15)         >>> processor.batch_decode(generate_i...

[View in documentation](modular_ovis2.py_docs.md)

### `memory_format`

Occurrences: 1

Context: ...im=True)[1]     y_hard = torch.zeros_like(logits, memory_format=torch.legacy_contiguous_format).scatter_(dim, ind...

[View in documentation](modular_ovis2.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...erLayer from ..auto import AutoModel from ..llama.modeling_llama import LlamaMLP, LlamaRMSNorm from ..llava.modeli...

[View in documentation](modular_ovis2.py_docs.md)

### `modeling_llava`

Occurrences: 1

Context: ..._llama import LlamaMLP, LlamaRMSNorm from ..llava.modeling_llava import LlavaForConditionalGeneration, LlavaModel ...

[View in documentation](modular_ovis2.py_docs.md)

### `modeling_llava_next`

Occurrences: 1

Context: ...nditionalGeneration, LlavaModel from ..llava_next.modeling_llava_next import LlavaNextCausalLMOutputWithPast, LlavaNext...

[View in documentation](modular_ovis2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modular_ovis2.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...hPast, LlavaNextModelOutputWithPast from ..siglip.modeling_siglip import SiglipEncoder, SiglipVisionEmbeddings from...

[View in documentation](modular_ovis2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_ovis2.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ....from_config(config.text_config)         del self.multi_modal_projector      def get_image_features(         self,       ...

[View in documentation](modular_ovis2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...2VisionEncoderLayer(config) for _ in range(config.num_hidden_layers)])      @can_return_tuple     @auto_docstring    ...

[View in documentation](modular_ovis2.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...    if self.config.hidden_stride > 1:             num_images, seq_len, hidden_dim = last_hidden_state.shape   ...

[View in documentation](modular_ovis2.py_docs.md)

### `num_visual_indicator_tokens`

Occurrences: 6

Context: ...mer = Ovis2VisionTransformer(config)         self.num_visual_indicator_tokens = config.num_visual_indicator_tokens         self...

[View in documentation](modular_ovis2.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_ovis2.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_ovis2.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...ce length must be a perfect square")              pad_size = (hidden_stride - (sqrt_l % hidden_stride)) % hi...

[View in documentation](modular_ovis2.py_docs.md)

### `padding_tensor`

Occurrences: 2

Context: ...ze, img_seq_len, _ = image_features.shape         padding_tensor = torch.zeros(             (batch_size, img_seq_l...

[View in documentation](modular_ovis2.py_docs.md)

### `past_key_values`

Occurrences: 11

Context: ...ionAttention"]     _skip_keys_device_placement = "past_key_values"     _supports_cache_class = True     _supports_f...

[View in documentation](modular_ovis2.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...sor) -> torch.Tensor:         target_dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_em...

[View in documentation](modular_ovis2.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modular_ovis2.py_docs.md)

### `pixel_values`

Occurrences: 19

Context: ...or("Not needed for Ovis2")      def forward(self, pixel_values: torch.FloatTensor) -> torch.Tensor:         targ...

[View in documentation](modular_ovis2.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...beddings)          embeddings = embeddings + self.position_embedding(self.position_ids)          return embeddings   c...

[View in documentation](modular_ovis2.py_docs.md)

### `position_ids`

Occurrences: 7

Context: ...dings = embeddings + self.position_embedding(self.position_ids)          return embeddings   class Ovis2VisionAt...

[View in documentation](modular_ovis2.py_docs.md)

### `prob_token`

Occurrences: 4

Context: ...tokenize_function == "gumbel_argmax":             prob_token = nn.functional.gumbel_softmax(logits, dim=-1, ha...

[View in documentation](modular_ovis2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_ovis2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_ovis2.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...        device=image_features.device,             requires_grad=False,             layout=image_features.layout, ...

[View in documentation](modular_ovis2.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_ovis2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...>>> inputs = processor(images=image, text=prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_ovis2.py_docs.md)

### `rms_norm`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.rms_norm = Ovis2RMSNorm(config.hidden_size, config.rms_nor...

[View in documentation](modular_ovis2.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...ms_norm = Ovis2RMSNorm(config.hidden_size, config.rms_norm_eps)      def interpolate_pos_encoding(self):        ...

[View in documentation](modular_ovis2.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...config.hidden_stride > 1:             num_images, seq_len, hidden_dim = last_hidden_state.shape            ...

[View in documentation](modular_ovis2.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_ovis2.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True)[0]         "user\n\nDescribe the image.\nas...

[View in documentation](modular_ovis2.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_ovis2.py_docs.md)

### `special_image_mask`

Occurrences: 2

Context: ..._features(pixel_values=pixel_values)              special_image_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_ovis2.py_docs.md)

### `sqrt_l`

Occurrences: 8

Context: ...n_stride = self.config.hidden_stride              sqrt_l = int(math.sqrt(seq_len))             if sqrt_l *...

[View in documentation](modular_ovis2.py_docs.md)

### `st_argmax`

Occurrences: 1

Context: ...e)         elif self.config.tokenize_function == "st_argmax":             prob_token = hard_softmax(logits, d...

[View in documentation](modular_ovis2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["Ovis2VisionAtten...

[View in documentation](modular_ovis2.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...lues: torch.FloatTensor) -> torch.Tensor:         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modular_ovis2.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...elf.language_model = AutoModel.from_config(config.text_config)         del self.multi_modal_projector      def ...

[View in documentation](modular_ovis2.py_docs.md)

### `tokenize_function`

Occurrences: 3

Context: ... = self.head_norm(logits)          if self.config.tokenize_function == "gumbel_argmax":             prob_token = nn.f...

[View in documentation](modular_ovis2.py_docs.md)

### `torch`

Occurrences: 46

Context: ...t math from typing import Optional, Union  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modular_ovis2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mage         >>> import requests         >>> from transformers import AutoProcessor, Ovis2ForConditionalGenerati...

[View in documentation](modular_ovis2.py_docs.md)

### `typing`

Occurrences: 1

Context: ... limitations under the License.  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_ovis2.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...abels: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modular_ovis2.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...      self.vision_tower = Ovis2VisionModel(config.vision_config)         self.visual_embeddings_table = Ovis2Visu...

[View in documentation](modular_ovis2.py_docs.md)

### `vision_tower`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.vision_tower = Ovis2VisionModel(config.vision_config)         ...

[View in documentation](modular_ovis2.py_docs.md)

### `visual_embeddings_table`

Occurrences: 3

Context: ...is2VisionModel(config.vision_config)         self.visual_embeddings_table = Ovis2VisualEmbeddingTable(config.vision_config....

[View in documentation](modular_ovis2.py_docs.md)

### `visual_indicator`

Occurrences: 2

Context: ....visual_embeddings_table(image_features)          visual_indicator = torch.arange(             self.visual_vocab_siz...

[View in documentation](modular_ovis2.py_docs.md)

### `visual_indicator_features`

Occurrences: 4

Context: ...long,         ).to(image_features.device)         visual_indicator_features = self.visual_embeddings_table(visual_indicator) ...

[View in documentation](modular_ovis2.py_docs.md)

### `visual_indicator_id`

Occurrences: 3

Context: ...l_image_mask, image_features)              for i, visual_indicator_id in enumerate(self.visual_indicator_token_ids):   ...

[View in documentation](modular_ovis2.py_docs.md)

### `visual_indicator_token_ids`

Occurrences: 3

Context: ... self.vocab_size = config.vocab_size         self.visual_indicator_token_ids = config.visual_indicator_token_ids         self....

[View in documentation](modular_ovis2.py_docs.md)

### `visual_tokens`

Occurrences: 4

Context: ...beddingTable(nn.Embedding):     def forward(self, visual_tokens: torch.Tensor) -> torch.Tensor:         if visual...

[View in documentation](modular_ovis2.py_docs.md)

### `visual_vocab_size`

Occurrences: 3

Context: ...fig.vocab_size, config.hidden_size)          self.visual_vocab_size = config.vision_config.vocab_size         self.vo...

[View in documentation](modular_ovis2.py_docs.md)

### `vocab_size`

Occurrences: 13

Context: ...= config.num_visual_indicator_tokens         self.vocab_size = config.vocab_size         self.head_linear = nn...

[View in documentation](modular_ovis2.py_docs.md)

### `y_hard`

Occurrences: 2

Context: ...     index = y_soft.max(dim, keepdim=True)[1]     y_hard = torch.zeros_like(logits, memory_format=torch.le...

[View in documentation](modular_ovis2.py_docs.md)

### `y_soft`

Occurrences: 4

Context: ...hard_softmax(logits: torch.Tensor, dim: int):     y_soft = logits.softmax(dim)     # Straight through.    ...

[View in documentation](modular_ovis2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...soft.max(dim, keepdim=True)[1]     y_hard = torch.zeros_like(logits, memory_format=torch.legacy_contiguous_for...

[View in documentation](modular_ovis2.py_docs.md)

