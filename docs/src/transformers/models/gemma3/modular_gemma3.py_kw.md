# Keywords: modular_gemma3.py

**File**: `src/transformers/models/gemma3/modular_gemma3.py`
**Keywords extracted**: 304

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dize_rope_params, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_gemma3.py_docs.md)

### `AutoConfig`

Occurrences: 1

Context: ... the text backbone.         vision_config (`Union[AutoConfig, dict]`,  *optional*):             Custom vision ...

[View in documentation](modular_gemma3.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, Gemma3ForConditionalGeneration          >>> mode...

[View in documentation](modular_gemma3.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, SequenceClassifierOutputWithPast from ...modelin...

[View in documentation](modular_gemma3.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...initialization as init from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_gemma3.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...ns under the License. from collections.abc import Callable from typing import Any, Optional, Union  import t...

[View in documentation](modular_gemma3.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...   # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()              flat_logits = shift_logits.view(-1...

[View in documentation](modular_gemma3.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...ization as init from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_gemma3.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GenericForSequence...

[View in documentation](modular_gemma3.py_docs.md)

### `FloatTensor`

Occurrences: 12

Context: ...r] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma2Config`

Occurrences: 2

Context: ...logging from ..gemma2.configuration_gemma2 import Gemma2Config from ..gemma2.modeling_gemma2 import (     Gemma2...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3Attention`

Occurrences: 2

Context: ...defined first and can't access `is_sliding` class Gemma3Attention(Gemma2Attention):     def __init__(self, config: ...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3CausalLMOutputWithPast`

Occurrences: 3

Context: ...t(PaligemmaModelOutputWithPast):     pass   class Gemma3CausalLMOutputWithPast(PaliGemmaCausalLMOutputWithPast):     pass   clas...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3Config`

Occurrences: 6

Context: ...   )         rope_config_validation(self)   class Gemma3Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3DecoderLayer`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Gemma3DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3ForCausalLM`

Occurrences: 2

Context: ...     attentions=all_self_attns,         )   class Gemma3ForCausalLM(Gemma2ForCausalLM):     config: Gemma3TextConfig ...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3ForConditionalGeneration`

Occurrences: 7

Context: ...iguration class to store the configuration of a [`Gemma3ForConditionalGeneration`]. It is used to instantiate an     Gemma3ForCond...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3ForSequenceClassification`

Occurrences: 2

Context: ...pixel_values          return model_inputs   class Gemma3ForSequenceClassification(Gemma3PreTrainedModel):     _checkpoint_conversio...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3MLP`

Occurrences: 2

Context: ... * self.embed_scale.to(self.weight.dtype)   class Gemma3MLP(Gemma2MLP):     def __init__(self, config: Gemma3...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3Model`

Occurrences: 3

Context: ... create_masks_for_generate(**mask_kwargs)   class Gemma3Model(PaliGemmaModel):     # we are filtering the logit...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3ModelOutputWithPast`

Occurrences: 3

Context: ...range          super().__init__(**kwargs)   class Gemma3ModelOutputWithPast(PaligemmaModelOutputWithPast):     pass   class G...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3MultiModalProjector`

Occurrences: 2

Context: ...ights(self, module)         if isinstance(module, Gemma3MultiModalProjector):             init.zeros_(module.mm_input_project...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3PreTrainedModel`

Occurrences: 4

Context: ...n outputs   GEMMA3_START_DOCSTRING = None   class Gemma3PreTrainedModel(Gemma2PreTrainedModel):     base_model_prefix = "...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3RMSNorm`

Occurrences: 8

Context: ...Config):         super().__init__(config)   class Gemma3RMSNorm(Gemma2RMSNorm):     def __init__(self, dim: int, ...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3RotaryEmbedding`

Occurrences: 1

Context: ...       super().__init__(dim=dim, eps=eps)   class Gemma3RotaryEmbedding(Gemma2RotaryEmbedding):     def __init__(self, co...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3TextConfig`

Occurrences: 24

Context: ...g   logger = logging.get_logger(__name__)   class Gemma3TextConfig(Gemma2Config, PreTrainedConfig):     r"""     Thi...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3TextForSequenceClassification`

Occurrences: 3

Context: ...transformer_outputs.attentions,         )   class Gemma3TextForSequenceClassification(GenericForSequenceClassification, Gemma3PreTraine...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3TextModel`

Occurrences: 7

Context: ...iguration class to store the configuration of a [`Gemma3TextModel`]. It is used to instantiate an Gemma3Text     mo...

[View in documentation](modular_gemma3.py_docs.md)

### `Gemma3TextScaledWordEmbedding`

Occurrences: 2

Context: ...aliGemmaCausalLMOutputWithPast):     pass   class Gemma3TextScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modular_gemma3.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outp...

[View in documentation](modular_gemma3.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...g_layers import GenericForSequenceClassification, GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_gemma3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_gemma3.py_docs.md)

### `Image`

Occurrences: 2

Context: ...rns:             image_features (`torch.Tensor`): Image feature tensor of shape `(num_images, image_lengt...

[View in documentation](modular_gemma3.py_docs.md)

### `LongTensor`

Occurrences: 22

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_gemma3.py_docs.md)

### `PaliGemma`

Occurrences: 1

Context: ...will yield a similar configuration to that of the PaliGemma-2B.      e.g. [google/gemma-3-4b](https://hugging...

[View in documentation](modular_gemma3.py_docs.md)

### `PaliGemmaForConditionalGeneration`

Occurrences: 2

Context: ...import (     PaliGemmaCausalLMOutputWithPast,     PaliGemmaForConditionalGeneration,     PaliGemmaModel,     PaligemmaModelOutputWith...

[View in documentation](modular_gemma3.py_docs.md)

### `PaliGemmaModel`

Occurrences: 2

Context: ...hPast,     PaliGemmaForConditionalGeneration,     PaliGemmaModel,     PaligemmaModelOutputWithPast,     token_type...

[View in documentation](modular_gemma3.py_docs.md)

### `PaligemmaModelOutputWithPast`

Occurrences: 2

Context: ...ForConditionalGeneration,     PaliGemmaModel,     PaligemmaModelOutputWithPast,     token_type_ids_mask_function, ) from ..sigli...

[View in documentation](modular_gemma3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils impo...

[View in documentation](modular_gemma3.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_gemma3.py_docs.md)

### `PrefixTuning`

Occurrences: 1

Context: ... attn mask in case it is longer, which happens in PrefixTuning with peft                 shift_attention_mask = ...

[View in documentation](modular_gemma3.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ..._rope_utils import (     ROPE_INIT_FUNCTIONS,     RopeParameters,     dynamic_rope_update,     rope_config_validat...

[View in documentation](modular_gemma3.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ....modeling_outputs import BaseModelOutputWithPast, SequenceClassifierOutputWithPast from ...modeling_rope_utils import (     ROPE_INI...

[View in documentation](modular_gemma3.py_docs.md)

### `SiglipEncoderLayer`

Occurrences: 1

Context: ...ayer",         "SiglipVisionEmbeddings",         "SiglipEncoderLayer",         "SiglipMultiheadAttentionPoolingHead", ...

[View in documentation](modular_gemma3.py_docs.md)

### `SiglipMultiheadAttentionPoolingHead`

Occurrences: 1

Context: ...beddings",         "SiglipEncoderLayer",         "SiglipMultiheadAttentionPoolingHead",     ]      @torch.no_grad()     def _init_weigh...

[View in documentation](modular_gemma3.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 8

Context: ...en_type_ids_mask_function, ) from ..siglip import SiglipVisionConfig   logger = logging.get_logger(__name__)   class G...

[View in documentation](modular_gemma3.py_docs.md)

### `SiglipVisionEmbeddings`

Occurrences: 1

Context: ...odules = [         "Gemma3DecoderLayer",         "SiglipVisionEmbeddings",         "SiglipEncoderLayer",         "SiglipMu...

[View in documentation](modular_gemma3.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_gemma3.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_gemma3.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_gemma3.py_docs.md)

### `__init__`

Occurrences: 26

Context: ...     """      model_type = "gemma3_text"      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_gemma3.py_docs.md)

### `_bidirectional_window_overlay`

Occurrences: 2

Context: ...e__:             init.zeros_(module.weight)   def _bidirectional_window_overlay(sliding_window: int) -> Callable[[int, int, int, ...

[View in documentation](modular_gemma3.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...PoolingHead",     ]      @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_gemma3.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 2

Context: ...t divide the loss based on num_items_in_batch     accepts_loss_kwargs = False      def __init__(self, config: Gemma3Con...

[View in documentation](modular_gemma3.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...     ...     return_tensors="pt",         ...     add_generation_prompt=True         ... )         >>> # Generate        ...

[View in documentation](modular_gemma3.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...ds, layer_type)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_gemma3.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modular_gemma3.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... },         ... ]          >>> inputs = processor.apply_chat_template(         ...     messages,         ...     tokeni...

[View in documentation](modular_gemma3.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...    Gemma2RMSNorm,     Gemma2RotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..paligemma....

[View in documentation](modular_gemma3.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...         Whether to tie weight embeddings         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_gemma3.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_gemma3.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modular_gemma3.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_gemma3.py_docs.md)

### `attention_mask`

Occurrences: 28

Context: ...position_embeddings: torch.Tensor = None,         attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_gemma3.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ...= getattr(self, f"{layer_type}_inv_freq")         attention_scaling = getattr(self, f"{layer_type}_attention_scaling"...

[View in documentation](modular_gemma3.py_docs.md)

### `attention_type`

Occurrences: 3

Context: ...e         self.layer_idx = layer_idx         self.attention_type = config.layer_types[layer_idx]         self.self...

[View in documentation](modular_gemma3.py_docs.md)

### `attn_logit_softcapping`

Occurrences: 4

Context: ... applying tanh softcapping on the logits.         attn_logit_softcapping (`float`, *optional*):             Scaling factor...

[View in documentation](modular_gemma3.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_gemma3.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_gemma3.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ....config     ```"""      model_type = "gemma3"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](modular_gemma3.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..gemma2.configur...

[View in documentation](modular_gemma3.py_docs.md)

### `avg_pool`

Occurrences: 2

Context: ...es_per_image // self.tokens_per_side         self.avg_pool = nn.AvgPool2d(kernel_size=self.kernel_size, stri...

[View in documentation](modular_gemma3.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...Gemma3PreTrainedModel(Gemma2PreTrainedModel):     base_model_prefix = ""     input_modalities = ["image", "text"]    ...

[View in documentation](modular_gemma3.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ... = model.generate(**inputs)         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_gemma3.py_docs.md)

### `batch_idx`

Occurrences: 1

Context: ...n the sliding window.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> ...

[View in documentation](modular_gemma3.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...ward(self, vision_outputs: torch.Tensor):         batch_size, _, seq_length = vision_outputs.shape          re...

[View in documentation](modular_gemma3.py_docs.md)

### `boi_token_id`

Occurrences: 1

Context: ...  "image_token_id": "image_token_index",         "boi_token_id": "boi_token_index",         "eoi_token_id": "eoi...

[View in documentation](modular_gemma3.py_docs.md)

### `boi_token_index`

Occurrences: 5

Context: ...The number of tokens per image embedding.         boi_token_index (`int`, *optional*, defaults to 255999):         ...

[View in documentation](modular_gemma3.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...o 1):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](modular_gemma3.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_gemma3.py_docs.md)

### `cache_position`

Occurrences: 33

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_gemma3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_gemma3.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..gemma2.configuration_gemma2 impor...

[View in documentation](modular_gemma3.py_docs.md)

### `causal_mask_mapping`

Occurrences: 6

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modular_gemma3.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "user\nYou are a helpful assist...

[View in documentation](modular_gemma3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](modular_gemma3.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ..._type"]             rope_init_fn: Callable = self.compute_default_rope_parameters             if self.rope_type[layer_type] != "def...

[View in documentation](modular_gemma3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](modular_gemma3.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ayer_type_validation from ...masking_utils import create_causal_mask, create_masks_for_generate, create_sliding_window...

[View in documentation](modular_gemma3.py_docs.md)

### `create_causal_mask_mapping`

Occurrences: 2

Context: ...cted_vision_outputs.type_as(vision_outputs)   def create_causal_mask_mapping(     config: PreTrainedConfig,     input_embeds: ...

[View in documentation](modular_gemma3.py_docs.md)

### `create_masks_for_generate`

Occurrences: 3

Context: ... from ...masking_utils import create_causal_mask, create_masks_for_generate, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_gemma3.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ...rt create_causal_mask, create_masks_for_generate, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_gemma3.py_docs.md)

### `curr_attention_scaling`

Occurrences: 2

Context: ...rope_type[layer_type]]             curr_inv_freq, curr_attention_scaling = rope_init_fn(self.config, device, layer_type=la...

[View in documentation](modular_gemma3.py_docs.md)

### `curr_inv_freq`

Occurrences: 3

Context: ...FUNCTIONS[self.rope_type[layer_type]]             curr_inv_freq, curr_attention_scaling = rope_init_fn(self.confi...

[View in documentation](modular_gemma3.py_docs.md)

### `decoder_layer`

Occurrences: 4

Context: ... = () if output_attentions else None          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_gemma3.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_gemma3.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...     ROPE_INIT_FUNCTIONS,     RopeParameters,     dynamic_rope_update,     rope_config_validation,     standardize_rope...

[View in documentation](modular_gemma3.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...ma2RotaryEmbedding,     apply_rotary_pos_emb,     eager_attention_forward, ) from ..paligemma.modeling_paligemma import (  ...

[View in documentation](modular_gemma3.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_outputs = self.vis...

[View in documentation](modular_gemma3.py_docs.md)

### `embed_scale`

Occurrences: 5

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: float = 1.0):         super().__init__(num_embed...

[View in documentation](modular_gemma3.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: .../huggingface/transformers/pull/29402         self.embed_tokens = Gemma3TextScaledWordEmbedding(             conf...

[View in documentation](modular_gemma3.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: float = 1.0)...

[View in documentation](modular_gemma3.py_docs.md)

### `eoi_token_id`

Occurrences: 1

Context: ...      "boi_token_id": "boi_token_index",         "eoi_token_id": "eoi_token_index",     }     sub_configs = {   ...

[View in documentation](modular_gemma3.py_docs.md)

### `eoi_token_index`

Occurrences: 5

Context: ...age token index to wrap the image prompt.         eoi_token_index (`int`, *optional*, defaults to 256000):         ...

[View in documentation](modular_gemma3.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](modular_gemma3.py_docs.md)

### `final_logit_softcapping`

Occurrences: 4

Context: ...        Attention pattern for each layer.         final_logit_softcapping (`float`, *optional*):             Scaling factor...

[View in documentation](modular_gemma3.py_docs.md)

### `flat_labels`

Occurrences: 2

Context: ..., self.config.text_config.vocab_size)             flat_labels = shift_labels.view(-1).to(shift_logits.device)  ...

[View in documentation](modular_gemma3.py_docs.md)

### `flat_logits`

Occurrences: 2

Context: ...    loss_fct = nn.CrossEntropyLoss()              flat_logits = shift_logits.view(-1, self.config.text_config.v...

[View in documentation](modular_gemma3.py_docs.md)

### `forward`

Occurrences: 12

Context: ...     """     This module overrides nn.Embeddings' forward by multiplying with embeddings scale.     """    ...

[View in documentation](modular_gemma3.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...       >>> model = Gemma3ForConditionalGeneration.from_pretrained("google/gemma-3-4b-it")         >>> processor = A...

[View in documentation](modular_gemma3.py_docs.md)

### `full_attention`

Occurrences: 6

Context: ... {"sliding_attention": {"rope_type": "default"}, "full_attention": rope_scaling}             elif "full_attention"...

[View in documentation](modular_gemma3.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 4

Context: ...n (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](modular_gemma3.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...         ... )         >>> # Generate         >>> generate_ids = model.generate(**inputs)         >>> processor....

[View in documentation](modular_gemma3.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...nfig)         del self.text_config_dtype      def get_image_features(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modular_gemma3.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(llm_input_ids)          if cache_position is No...

[View in documentation](modular_gemma3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...glip import SiglipVisionConfig   logger = logging.get_logger(__name__)   class Gemma3TextConfig(Gemma2Config, ...

[View in documentation](modular_gemma3.py_docs.md)

### `get_placeholder_mask`

Occurrences: 1

Context: ...beds.dtype)             special_image_mask = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_gemma3.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_gemma3.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...g")      mask_kwargs = {         "config": config.get_text_config(),         "input_embeds": input_embeds,         ...

[View in documentation](modular_gemma3.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ... of input_ids or inputs_embeds")          if self.gradient_checkpointing and self.training and use_cache:             logg...

[View in documentation](modular_gemma3.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...ult to             `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_gemma3.py_docs.md)

### `head_idx`

Occurrences: 1

Context: ...ndow.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         "...

[View in documentation](modular_gemma3.py_docs.md)

### `hidden_activation`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_activation (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_gemma3.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_gemma3.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...` passed when calling [`Gemma3TextModel`]         hidden_size (`int`, *optional*, defaults to 2304):           ...

[View in documentation](modular_gemma3.py_docs.md)

### `hidden_states`

Occurrences: 46

Context: ...norm_eps)      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: torch...

[View in documentation](modular_gemma3.py_docs.md)

### `image_features`

Occurrences: 10

Context: ...to the input images.         Returns:             image_features (`torch.Tensor`): Image feature tensor of shape `...

[View in documentation](modular_gemma3.py_docs.md)

### `image_group_ids`

Occurrences: 4

Context: ...age_start = is_image & ~is_previous_image         image_group_ids = torch.cumsum(new_image_start.int(), dim=1) - 1 ...

[View in documentation](modular_gemma3.py_docs.md)

### `image_hidden_states`

Occurrences: 3

Context: ...       attentions=outputs.attentions,             image_hidden_states=image_features if pixel_values is not None else N...

[View in documentation](modular_gemma3.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_outputs...

[View in documentation](modular_gemma3.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...self.patches_per_image = int(config.vision_config.image_size // config.vision_config.patch_size)         self....

[View in documentation](modular_gemma3.py_docs.md)

### `image_token_id`

Occurrences: 3

Context: ...el_type = "gemma3"     attribute_map = {         "image_token_id": "image_token_index",         "boi_token_id": "b...

[View in documentation](modular_gemma3.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...age token index to wrap the image prompt.         image_token_index (`int`, *optional*, defaults to 262144):         ...

[View in documentation](modular_gemma3.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...cache_utils import Cache, Dynamic...

[View in documentation](modular_gemma3.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_gemma3.py_docs.md)

### `inner_mask`

Occurrences: 2

Context: ... mask within the sliding window.     """      def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx...

[View in documentation](modular_gemma3.py_docs.md)

### `input_embeds`

Occurrences: 4

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modular_gemma3.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ..._scale), persistent=False)      def forward(self, input_ids: torch.Tensor):         return super().forward(in...

[View in documentation](modular_gemma3.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...        self.mlp = Gemma3MLP(config)         self.input_layernorm = Gemma3RMSNorm(self.hidden_size, eps=config.rms_...

[View in documentation](modular_gemma3.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...2PreTrainedModel):     base_model_prefix = ""     input_modalities = ["image", "text"]     _no_split_modules = [    ...

[View in documentation](modular_gemma3.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_gemma3.py_docs.md)

### `inputs_embeds`

Occurrences: 37

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_gemma3.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Gemma3TextModel`]         ...

[View in documentation](modular_gemma3.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 9216):           ...

[View in documentation](modular_gemma3.py_docs.md)

### `inv_freq`

Occurrences: 4

Context: ...        # Compute the inverse frequencies         inv_freq = 1.0 / (             base ** (torch.arange(0, di...

[View in documentation](modular_gemma3.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...self, f"{layer_type}_attention_scaling")          inv_freq_expanded = inv_freq[None, :, None].float().expand(position...

[View in documentation](modular_gemma3.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...lf.layer_type == "sliding_attention"         self.is_causal = not self.config.use_bidirectional_attention    ...

[View in documentation](modular_gemma3.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](modular_gemma3.py_docs.md)

### `is_image`

Occurrences: 4

Context: ...prev images and to itself bidirectionally         is_image = (token_type_ids == 1).to(cache_position.device)...

[View in documentation](modular_gemma3.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ... = past_key_values is None or not past_key_values.is_initialized or pixel_values is not None     if token_type_ids...

[View in documentation](modular_gemma3.py_docs.md)

### `is_previous_image`

Occurrences: 2

Context: ..._type_ids == 1).to(cache_position.device)         is_previous_image = nn.functional.pad(is_image, (1, 0), value=0)[:,...

[View in documentation](modular_gemma3.py_docs.md)

### `is_sliding`

Occurrences: 2

Context: ...iding window gets defined first and can't access `is_sliding` class Gemma3Attention(Gemma2Attention):     def ...

[View in documentation](modular_gemma3.py_docs.md)

### `is_training`

Occurrences: 3

Context: ...l_values: Optional[torch.FloatTensor] = None,     is_training: bool = False,     **kwargs, ) -> dict:     """  ...

[View in documentation](modular_gemma3.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...g.head_dim, eps=config.rms_norm_eps)         self.k_norm = Gemma3RMSNorm(dim=config.head_dim, eps=config.r...

[View in documentation](modular_gemma3.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ..._shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_gemma3.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...int(config.mm_tokens_per_image**0.5)         self.kernel_size = self.patches_per_image // self.tokens_per_side ...

[View in documentation](modular_gemma3.py_docs.md)

### `key_states`

Occurrences: 8

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_gemma3.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_gemma3.py_docs.md)

### `kv_idx`

Occurrences: 2

Context: ...r_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         """A token can attend to a...

[View in documentation](modular_gemma3.py_docs.md)

### `language_model`

Occurrences: 3

Context: ...f.training,             )          outputs = self.language_model(             attention_mask=causal_mask_mapping, ...

[View in documentation](modular_gemma3.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_gemma3.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ...fig.text_config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modular_gemma3.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...     def __init__(self, config: Gemma3TextConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_gemma3.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...sion_config.hidden_size, eps=config.vision_config.layer_norm_eps         )          self.patches_per_image = int(c...

[View in documentation](modular_gemma3.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modular_gemma3.py_docs.md)

### `layer_type`

Occurrences: 22

Context: ...it__(self, config: Gemma3TextConfig, device=None, layer_type=None):         nn.Module.__init__()         self....

[View in documentation](modular_gemma3.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_gemma3.py_docs.md)

### `layer_types`

Occurrences: 13

Context: .... This is the size of the sliding window.         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](modular_gemma3.py_docs.md)

### `llm_input_ids`

Occurrences: 4

Context: ...put_ids == self.config.image_token_id             llm_input_ids = input_ids.clone()             llm_input_ids[spe...

[View in documentation](modular_gemma3.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_gemma3.py_docs.md)

### `lm_kwargs`

Occurrences: 4

Context: ...    return_dict: Optional[bool] = None,         **lm_kwargs,     ) -> Union[tuple, Gemma3ModelOutputWithPast]...

[View in documentation](modular_gemma3.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...      return_dict: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **lm_kwarg...

[View in documentation](modular_gemma3.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...us()             # Flatten the tokens             loss_fct = nn.CrossEntropyLoss()              flat_logits ...

[View in documentation](modular_gemma3.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, pooled_logits=poole...

[View in documentation](modular_gemma3.py_docs.md)

### `mask_kwargs`

Occurrences: 7

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_gemma3.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          # It...

[View in documentation](modular_gemma3.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...masking_utils import create_causal_mask, create_masks_for_gener...

[View in documentation](modular_gemma3.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...tion of the `"gelu"` activation function.         max_position_embeddings (`int`, *optional*, defaults to 131072):         ...

[View in documentation](modular_gemma3.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...=None):         nn.Module.__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modular_gemma3.py_docs.md)

### `may_have_image_input`

Occurrences: 3

Context: ...ition_ids": position_ids,     }     # NOTE: this `may_have_image_input` logic is not flawless, it fails when we're using...

[View in documentation](modular_gemma3.py_docs.md)

### `mm_input_projection_weight`

Occurrences: 3

Context: ...tiModalProjector):             init.zeros_(module.mm_input_projection_weight)         # We initialize with 0s to be 1 centered...

[View in documentation](modular_gemma3.py_docs.md)

### `mm_soft_emb_norm`

Occurrences: 2

Context: ....text_config.hidden_size)         )          self.mm_soft_emb_norm = Gemma3RMSNorm(             config.vision_config...

[View in documentation](modular_gemma3.py_docs.md)

### `mm_tokens_per_image`

Occurrences: 5

Context: ...            Custom vision config or dict.         mm_tokens_per_image (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_gemma3.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...position_ids` and `pixel_values` handling         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_gemma3.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...configuration = model.config     ```     """      model_type = "gemma3_text"      def __init__(         self, ...

[View in documentation](modular_gemma3.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...nerate, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_gemma3.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GenericForSequenceClassification, Gradient...

[View in documentation](modular_gemma3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...lassification, GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, SequenceClassifie...

[View in documentation](modular_gemma3.py_docs.md)

### `modeling_paligemma`

Occurrences: 1

Context: ...,     eager_attention_forward, ) from ..paligemma.modeling_paligemma import (     PaliGemmaCausalLMOutputWithPast,    ...

[View in documentation](modular_gemma3.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ithPast, SequenceClassifierOutputWithPast from ...modeling_rope_utils import (     ROPE_INIT_FUNCTIONS,     RopeParamet...

[View in documentation](modular_gemma3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...alidation,     standardize_rope_params, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_gemma3.py_docs.md)

### `multi_modal_projector`

Occurrences: 3

Context: ...).last_hidden_state         image_features = self.multi_modal_projector(vision_outputs)         return image_features    ...

[View in documentation](modular_gemma3.py_docs.md)

### `new_image_start`

Occurrences: 2

Context: ...al.pad(is_image, (1, 0), value=0)[:, :-1]         new_image_start = is_image & ~is_previous_image         image_gro...

[View in documentation](modular_gemma3.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modular_gemma3.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.text_config.pad_token...

[View in documentation](modular_gemma3.py_docs.md)

### `normed_vision_outputs`

Occurrences: 2

Context: ... = pooled_vision_outputs.transpose(1, 2)          normed_vision_outputs = self.mm_soft_emb_norm(pooled_vision_outputs)   ...

[View in documentation](modular_gemma3.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](modular_gemma3.py_docs.md)

### `num_embeddings`

Occurrences: 2

Context: ...embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed...

[View in documentation](modular_gemma3.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 26):             ...

[View in documentation](modular_gemma3.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...(`torch.Tensor`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         ...

[View in documentation](modular_gemma3.py_docs.md)

### `num_items_in_batch`

Occurrences: 2

Context: ...s/labels so we shouldn't divide the loss based on num_items_in_batch     accepts_loss_kwargs = False      def __init__...

[View in documentation](modular_gemma3.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_gemma3.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.model = Gemma3Mo...

[View in documentation](modular_gemma3.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_gemma3.py_docs.md)

### `or_mask_function`

Occurrences: 3

Context: ...rectional_attention:                 mask_kwargs["or_mask_function"] = lambda *args: torch.tensor(True, dtype=torch....

[View in documentation](modular_gemma3.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modular_gemma3.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modular_gemma3.py_docs.md)

### `output_hidden_states`

Occurrences: 22

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_gemma3.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](modular_gemma3.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ...__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: float = 1.0):         super()....

[View in documentation](modular_gemma3.py_docs.md)

### `past_key_values`

Occurrences: 43

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_gemma3.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_gemma3.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ....vision_config.image_size // config.vision_config.patch_size)         self.tokens_per_side = int(config.mm_tok...

[View in documentation](modular_gemma3.py_docs.md)

### `patches_per_image`

Occurrences: 4

Context: ...ion_config.layer_norm_eps         )          self.patches_per_image = int(config.vision_config.image_size // config.v...

[View in documentation](modular_gemma3.py_docs.md)

### `pixel_values`

Occurrences: 24

Context: ...oken_type_ids: Optional[torch.Tensor] = None,     pixel_values: Optional[torch.FloatTensor] = None,     is_train...

[View in documentation](modular_gemma3.py_docs.md)

### `pooled_logits`

Occurrences: 4

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modular_gemma3.py_docs.md)

### `pooled_vision_outputs`

Occurrences: 6

Context: ...s = reshaped_vision_outputs.contiguous()          pooled_vision_outputs = self.avg_pool(reshaped_vision_outputs)         ...

[View in documentation](modular_gemma3.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: torch.Tensor = None,         attention_mask: Opt...

[View in documentation](modular_gemma3.py_docs.md)

### `position_ids`

Occurrences: 31

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids, layer_type=None):         inv_freq = getattr(sel...

[View in documentation](modular_gemma3.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modular_gemma3.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Gemma3RMSNorm(self.hidden_size, eps=config.rms_...

[View in documentation](modular_gemma3.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_feedforward_layernorm = Gemma3RMSNorm(self.hidden_size, eps=config.rms_...

[View in documentation](modular_gemma3.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modular_gemma3.py_docs.md)

### `pre_feedforward_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.pre_feedforward_layernorm = Gemma3RMSNorm(self.hidden_size, eps=config.rms_...

[View in documentation](modular_gemma3.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_gemma3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_gemma3.py_docs.md)

### `projected_vision_outputs`

Occurrences: 2

Context: ....mm_soft_emb_norm(pooled_vision_outputs)          projected_vision_outputs = torch.matmul(normed_vision_outputs, self.mm_inp...

[View in documentation](modular_gemma3.py_docs.md)

### `q_idx`

Occurrences: 2

Context: ...    def inner_mask(batch_idx: int, head_idx: int, q_idx: int, kv_idx: int) -> bool:         """A token ca...

[View in documentation](modular_gemma3.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ....config.use_bidirectional_attention          self.q_norm = Gemma3RMSNorm(dim=config.head_dim, eps=config.r...

[View in documentation](modular_gemma3.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ..., -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_gemma3.py_docs.md)

### `query_pre_attn_scalar`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         query_pre_attn_scalar (`float`, *optional*, defaults to 256):          ...

[View in documentation](modular_gemma3.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_gemma3.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...eddings, embedding_dim, padding_idx)         self.register_buffer("embed_scale", torch.tensor(embed_scale), persist...

[View in documentation](modular_gemma3.py_docs.md)

### `requests`

Occurrences: 1

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_gemma3.py_docs.md)

### `reshaped_vision_outputs`

Occurrences: 6

Context: ...ze, _, seq_length = vision_outputs.shape          reshaped_vision_outputs = vision_outputs.transpose(1, 2)         reshaped...

[View in documentation](modular_gemma3.py_docs.md)

### `return_dict`

Occurrences: 13

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         **lm_kwargs,     ...

[View in documentation](modular_gemma3.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...        ...     return_dict=True,         ...     return_tensors="pt",         ...     add_generation_prompt=True ...

[View in documentation](modular_gemma3.py_docs.md)

### `rms_norm_eps`

Occurrences: 10

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_gemma3.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...     RopeParameters,     dynamic_rope_update,     rope_config_validation,     standardize_rope_params, ) from ...modeling_...

[View in documentation](modular_gemma3.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ...ayer_type] = rope_params["rope_type"]             rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modular_gemma3.py_docs.md)

### `rope_local_base_freq`

Occurrences: 3

Context: ... getattr(self, "rope_theta", 1_000_000.0)         rope_local_base_freq = getattr(self, "rope_local_base_freq", 10000.0) ...

[View in documentation](modular_gemma3.py_docs.md)

### `rope_parameters`

Occurrences: 12

Context: ...tanh softcapping on the attention scores.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_gemma3.py_docs.md)

### `rope_parameters_dict`

Occurrences: 1

Context: ...    # For backward compatibility standardize the `rope_parameters_dict` if it uses old format         base = config.rope...

[View in documentation](modular_gemma3.py_docs.md)

### `rope_params`

Occurrences: 3

Context: ...  for layer_type in self.layer_types:             rope_params = self.config.rope_parameters[layer_type]        ...

[View in documentation](modular_gemma3.py_docs.md)

### `rope_scaling`

Occurrences: 6

Context: ....layer_types = layer_types          # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_gemma3.py_docs.md)

### `rope_theta`

Occurrences: 6

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_gemma3.py_docs.md)

### `rope_type`

Occurrences: 6

Context: ...        rope_parameters = {"sliding_attention": {"rope_type": "default"}, "full_attention": rope_scaling}    ...

[View in documentation](modular_gemma3.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...           position_embeddings[layer_type] = self.rotary_emb(hidden_states, position_ids, layer_type)         ...

[View in documentation](modular_gemma3.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...type = config.layer_types[layer_idx]         self.self_attn = Gemma3Attention(config=config, layer_idx=layer_...

[View in documentation](modular_gemma3.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ..._layernorm(hidden_states)          hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_gemma3.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,         layer_type: Option...

[View in documentation](modular_gemma3.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...on_outputs: torch.Tensor):         batch_size, _, seq_length = vision_outputs.shape          reshaped_vision_o...

[View in documentation](modular_gemma3.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_gemma3.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...return self.model.get_input_embeddings()      def set_input_embeddings(self, value):         self.model.set_input_embedd...

[View in documentation](modular_gemma3.py_docs.md)

### `shift_attention_mask`

Occurrences: 3

Context: ...happens in PrefixTuning with peft                 shift_attention_mask = attention_mask[:, -shift_logits.shape[1] :].to(...

[View in documentation](modular_gemma3.py_docs.md)

### `shift_labels`

Occurrences: 7

Context: ...   shift_logits = logits[..., :-1, :]             shift_labels = labels[..., 1:]             if attention_mask i...

[View in documentation](modular_gemma3.py_docs.md)

### `shift_logits`

Occurrences: 8

Context: ...s             logits = logits.float()             shift_logits = logits[..., :-1, :]             shift_labels = ...

[View in documentation](modular_gemma3.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> processor.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_gemma3.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_gemma3.py_docs.md)

### `sliding_attention`

Occurrences: 6

Context: ...ters is None:                 rope_parameters = {"sliding_attention": {"rope_type": "default"}, "full_attention": rop...

[View in documentation](modular_gemma3.py_docs.md)

### `sliding_mask_kwargs`

Occurrences: 3

Context: ...ion_ids": position_ids,             }             sliding_mask_kwargs = mask_kwargs.copy()              if self.config....

[View in documentation](modular_gemma3.py_docs.md)

### `sliding_window`

Occurrences: 14

Context: ...aling factor used on the attention scores         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_gemma3.py_docs.md)

### `sliding_window_pattern`

Occurrences: 1

Context: ...       self._sliding_window_pattern = kwargs.get("sliding_window_pattern", 6)          if self.layer_types is None:       ...

[View in documentation](modular_gemma3.py_docs.md)

### `special_image_mask`

Occurrences: 4

Context: ...ig.image_token_id >= self.vocab_size:             special_image_mask = input_ids == self.config.image_token_id        ...

[View in documentation](modular_gemma3.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...amic_rope_update,     rope_config_validation,     standardize_rope_params, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modular_gemma3.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...     "eoi_token_id": "eoi_token_index",     }     sub_configs = {         "text_config": Gemma3TextConfig,     ...

[View in documentation](modular_gemma3.py_docs.md)

### `text_config`

Occurrences: 21

Context: ...Config`] for more information.      Args:         text_config (`Union[Gemma3TextConfig, dict]`, *optional*):   ...

[View in documentation](modular_gemma3.py_docs.md)

### `text_config_dtype`

Occurrences: 1

Context: ...        super().__init__(config)         del self.text_config_dtype      def get_image_features(self, pixel_values: t...

[View in documentation](modular_gemma3.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...            Beginning of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_gemma3.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modular_gemma3.py_docs.md)

### `token_type_ids`

Occurrences: 18

Context: ...e],     position_ids: Optional[torch.Tensor],     token_type_ids: Optional[torch.Tensor] = None,     pixel_values:...

[View in documentation](modular_gemma3.py_docs.md)

### `token_type_ids_mask_function`

Occurrences: 2

Context: ...GemmaModel,     PaligemmaModelOutputWithPast,     token_type_ids_mask_function, ) from ..siglip import SiglipVisionConfig   logg...

[View in documentation](modular_gemma3.py_docs.md)

### `tokens_per_side`

Occurrences: 2

Context: ... // config.vision_config.patch_size)         self.tokens_per_side = int(config.mm_tokens_per_image**0.5)         se...

[View in documentation](modular_gemma3.py_docs.md)

### `torch`

Occurrences: 84

Context: ...e from typing import Any, Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modular_gemma3.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... import Any, Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modular_gemma3.py_docs.md)

### `transformer_outputs`

Occurrences: 5

Context: ...is computed (Cross-Entropy).         """          transformer_outputs = self.model(             input_ids,             ...

[View in documentation](modular_gemma3.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...or for vision tokens.      ```python     >>> from transformers import Gemma3TextModel, Gemma3TextConfig     >>> ...

[View in documentation](modular_gemma3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_gemma3.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...n_weight)         return projected_vision_outputs.type_as(vision_outputs)   def create_causal_mask_mapping(...

[View in documentation](modular_gemma3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from typing import Any, Optional, Union  import torch import ...

[View in documentation](modular_gemma3.py_docs.md)

### `use_bidirectional_attention`

Occurrences: 7

Context: ...   with longer `max_position_embeddings`.         use_bidirectional_attention (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_gemma3.py_docs.md)

### `use_cache`

Occurrences: 33

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_gemma3.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # Replace image id with PAD if the image...

[View in documentation](modular_gemma3.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...hape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_gemma3.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_gemma3.py_docs.md)

### `vision_config`

Occurrences: 18

Context: ...  The config object of the text backbone.         vision_config (`Union[AutoConfig, dict]`,  *optional*):        ...

[View in documentation](modular_gemma3.py_docs.md)

### `vision_outputs`

Occurrences: 6

Context: ..., stride=self.kernel_size)      def forward(self, vision_outputs: torch.Tensor):         batch_size, _, seq_length...

[View in documentation](modular_gemma3.py_docs.md)

### `vision_tower`

Occurrences: 3

Context: ...dim)`).         """         vision_outputs = self.vision_tower(pixel_values=pixel_values).last_hidden_state     ...

[View in documentation](modular_gemma3.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 262208):         ...

[View in documentation](modular_gemma3.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...d self.training and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modular_gemma3.py_docs.md)

