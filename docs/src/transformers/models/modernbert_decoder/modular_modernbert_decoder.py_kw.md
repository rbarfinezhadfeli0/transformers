# Keywords: modular_modernbert_decoder.py

**File**: `src/transformers/models/modernbert_decoder/modular_modernbert_decoder.py`
**Keywords extracted**: 216

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `AttributeError`

Occurrences: 3

Context: ...ttn_implementation, is_init_check):         raise AttributeError("No need to inherit!")      def _maybe_set_compil...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, ModernBertDecoderForCausalLM          >>> model ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutput...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...initialization as init from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...ization as init from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...r] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...import PreTrainedConfig from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...window_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...t 2025 Johns Hopkins University, LightOn, and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...er_idx]         self.attn_norm = (             nn.LayerNorm(config.hidden_size, eps=config.norm_eps, bias=con...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `LightOn`

Occurrences: 1

Context: ...# Copyright 2025 Johns Hopkins University, LightOn, and the HuggingFace Inc. team. All rights reserv...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `LongTensor`

Occurrences: 13

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[TransformersKwa...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBert`

Occurrences: 6

Context: ...rnBertDecoderModel`]. It is used to instantiate a ModernBert     decoder model according to the specified argu...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertDecoderAttention`

Occurrences: 5

Context: ... pass   def eager_attention_forward(     module: "ModernBertDecoderAttention",     query: torch.Tensor,     key: torch.Tensor,...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertDecoderConfig`

Occurrences: 9

Context: ...)   logger = logging.get_logger(__name__)   class ModernBertDecoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertDecoderEmbeddings`

Occurrences: 3

Context: ...attention // 2 if local_attention else -1   class ModernBertDecoderEmbeddings(ModernBertEmbeddings):     pass   class ModernBer...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertDecoderForCausalLM`

Occurrences: 5

Context: ...tds["final_out"])         elif isinstance(module, ModernBertDecoderForCausalLM):             init_weight(module.decoder, stds["o...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertDecoderForSequenceClassification`

Occurrences: 4

Context: ...nse, stds["out"])         elif isinstance(module, ModernBertDecoderForSequenceClassification):             init_weight(module.classifier, stds...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertDecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class ModernBertDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertDecoderMLP`

Occurrences: 3

Context: ...mbeddings(ModernBertEmbeddings):     pass   class ModernBertDecoderMLP(ModernBertMLP):     pass   class ModernBertDecode...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertDecoderModel`

Occurrences: 8

Context: ...iguration class to store the configuration of a [`ModernBertDecoderModel`]. It is used to instantiate a ModernBert     dec...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertDecoderPreTrainedModel`

Occurrences: 5

Context: ...PredictionHead):     pass   @auto_docstring class ModernBertDecoderPreTrainedModel(ModernBertPreTrainedModel):     _skip_keys_device...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertDecoderPredictionHead`

Occurrences: 4

Context: ...+ mlp_output         return hidden_states   class ModernBertDecoderPredictionHead(ModernBertPredictionHead):     pass   @auto_docst...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertDecoderRotaryEmbedding`

Occurrences: 2

Context: ...rnBertDecoderMLP(ModernBertMLP):     pass   class ModernBertDecoderRotaryEmbedding(ModernBertRotaryEmbedding):     pass   def eager_...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertEmbeddings`

Occurrences: 2

Context: ...rom ..modernbert.modeling_modernbert import (     ModernBertEmbeddings,     ModernBertMLP,     ModernBertPredictionHead,...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertPreTrainedModel`

Occurrences: 2

Context: ... ModernBertMLP,     ModernBertPredictionHead,     ModernBertPreTrainedModel,     ModernBertRotaryEmbedding,     apply_rotary_...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertPredictionHead`

Occurrences: 2

Context: ...     ModernBertEmbeddings,     ModernBertMLP,     ModernBertPredictionHead,     ModernBertPreTrainedModel,     ModernBertRot...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModernBertRotaryEmbedding`

Occurrences: 2

Context: ...redictionHead,     ModernBertPreTrainedModel,     ModernBertRotaryEmbedding,     apply_rotary_pos_emb, )   logger = logging.g...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ecoderEmbeddings(config)         self.layers = nn.ModuleList(             [ModernBertDecoderLayer(config, laye...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `Optional`

Occurrences: 66

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig from ...generation import GenerationMixin from .....

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...OutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ... BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutputWithPast from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...onfig.num_attention_heads != 0:             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `_check_and_adjust_attn_implementation`

Occurrences: 1

Context: ...                init.zeros_(module.bias)      def _check_and_adjust_attn_implementation(self, attn_implementation, is_init_check):       ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...derAttention,     }      @torch.no_grad()     def _init_weights(self, module: nn.Module):         cutoff_factor =...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `_maybe_set_compile`

Occurrences: 1

Context: ...se AttributeError("No need to inherit!")      def _maybe_set_compile(self):         raise AttributeError("No need to i...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...m_heads = config.num_attention_heads         self.all_head_size = self.head_dim * self.num_heads         self.sca...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...eTrainedModel,     ModernBertRotaryEmbedding,     apply_rotary_pos_emb, )   logger = logging.get_logger(__name__)   clas...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `attention_bias`

Occurrences: 8

Context: ... 50282):             Separation token id.         attention_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `attention_mask`

Occurrences: 19

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     dropout: float = 0.0...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `attention_type`

Occurrences: 3

Context: ...g         self.layer_idx = layer_idx         self.attention_type = config.layer_types[layer_idx]         self.attn...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...  def _check_and_adjust_attn_implementation(self, attn_implementation, is_init_check):         raise AttributeError("No...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `attn_norm`

Occurrences: 2

Context: ...type = config.layer_types[layer_idx]         self.attn_norm = (             nn.LayerNorm(config.hidden_size, ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `attn_outputs`

Occurrences: 2

Context: ...(hidden_states)          # Self Attention         attn_outputs = self.attn(             hidden_states=hidden_sta...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...ead_dim**-0.5      # Compute attention scores     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...```"""      model_type = "modernbert-decoder"     attribute_map = {"rope_theta": "global_rope_theta"}     keys_to...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ts.input_ids, max_length=1)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...ntion_mask(input_ids, attention_mask)             batch_size, seq_length = input_ids.shape[:2]         else:  ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...282):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 50281):          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `cache_position`

Occurrences: 15

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...s  from ... import initialization as init from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import check_model...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...ng      # Use the pre-computed attention mask     causal_mask = attention_mask[:, :, :, : key.shape[-2]]     at...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import check_model_inputs from ..modernbert.modeling_modernbert import (   ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `classifier_activation`

Occurrences: 4

Context: ...   Whether to use bias in the classifier.         classifier_activation (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `classifier_bias`

Occurrences: 5

Context: ...    The dropout ratio for the classifier.         classifier_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `classifier_dropout`

Occurrences: 5

Context: ...hether to use bias in the decoder layers.         classifier_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "The capital of France is Paris...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `cls_token_id`

Occurrences: 4

Context: ...            Beginning of stream token id.         cls_token_id (`int`, *optional*, defaults to 50281):          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...past_key_values,         )   @auto_docstring(     custom_intro="""     The ModernBert Decoder Model with a langu...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `cutoff_factor`

Occurrences: 5

Context: ...f _init_weights(self, module: nn.Module):         cutoff_factor = self.config.initializer_cutoff_factor         i...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `decoder_bias`

Occurrences: 5

Context: ...    The dropout ratio for the MLP layers.         decoder_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `decoder_layer`

Occurrences: 4

Context: ...ates, position_ids, layer_type)          for idx, decoder_layer in enumerate(self.layers):             hidden_sta...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...edding(ModernBertRotaryEmbedding):     pass   def eager_attention_forward(     module: "ModernBertDecoderAttention",     qu...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `embedding_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         embedding_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... to 50283):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 50282):          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `final_norm`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.final_norm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `final_out`

Occurrences: 2

Context: ...ing": self.config.initializer_range,             "final_out": self.config.hidden_size**-0.5,         }       ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `forward`

Occurrences: 5

Context: ...er_idx] == "sliding_attention" else None      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> model = ModernBertDecoderForCausalLM.from_pretrained("blab-jhu/test-32m-dec")         >>> tokenizer = ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `full_attention`

Occurrences: 4

Context: ...    `global_attn_every_n_layers`. Should contain "full_attention" or "sliding_attention".         rope_parameters ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=1) ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inting = False          self.post_init()      def get_input_embeddings(self):         return self.embeddings.tok_embeddi...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g,     apply_rotary_pos_emb, )   logger = logging.get_logger(__name__)   class ModernBertDecoderConfig(PreTrai...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.decoder      def set_o...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `global_attn_every_n_layers`

Occurrences: 7

Context: ...of the sliding window size, so 128 => 64.         global_attn_every_n_layers (`int`, *optional*, defaults to 3):             E...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `global_rope_theta`

Occurrences: 2

Context: ...bert-decoder"     attribute_map = {"rope_theta": "global_rope_theta"}     keys_to_ignore_at_inference = ["past_key_va...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...ecoderRotaryEmbedding(config=config)         self.gradient_checkpointing = False          self.post_init()      def get_in...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...     if scaling is None:         scaling = module.head_dim**-0.5      # Compute attention scores     attn_we...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `hidden_activation`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         hidden_activation (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `hidden_size`

Occurrences: 18

Context: ...d when calling [`ModernBertDecoderModel`]         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `hidden_states`

Occurrences: 39

Context: ...else None      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: torch...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `init_weight`

Occurrences: 11

Context: ... None:             cutoff_factor = 3          def init_weight(module: nn.Module, std: float):             init....

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...cache_utils import Cache, Dynamic...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `initializer_cutoff_factor`

Occurrences: 5

Context: ...zer for initializing all weight matrices.         initializer_cutoff_factor (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": hidden_states,                 "attention_mask"...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `inputs_embeds`

Occurrences: 17

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.Tensor] = None,         use_cache...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`ModernBertDecoderModel`]  ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 1152):           ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...pout = self.config.attention_dropout         self.is_causal = True          if config.hidden_size % config.nu...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         local_attention (`int`, *optional*...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `is_init_check`

Occurrences: 1

Context: ...st_attn_implementation(self, attn_implementation, is_init_check):         raise AttributeError("No need to inheri...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `is_sliding`

Occurrences: 1

Context: ... = None):         super().__init__()         self.is_sliding = config.layer_types[layer_idx] == "sliding_atten...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...ze, bias=self.config.attention_bias)         self.k_proj = nn.Linear(self.config.hidden_size, self.all_hea...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...ute_map = {"rope_theta": "global_rope_theta"}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `layer_id`

Occurrences: 2

Context: ...            self.layer_types = []             for layer_id in range(num_hidden_layers):                 if l...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `layer_idx`

Occurrences: 15

Context: ...f __init__(self, config: ModernBertDecoderConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `layer_type`

Occurrences: 3

Context: ...  }          position_embeddings = {}         for layer_type in self.config.layer_types:             position_...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `layer_types`

Occurrences: 14

Context: ...bal attention instead of local attention.         layer_types (`list[str]`, *optional*):             List of la...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...del = ModernBertDecoderModel(config)         self.lm_head = ModernBertDecoderPredictionHead(config)        ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `local_attention`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         local_attention (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `local_rope_theta`

Occurrences: 1

Context: ....0)         rope_local_base_freq = getattr(self, "local_rope_theta", 10000.0)         standardize_rope_params(      ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `loss_fct`

Occurrences: 9

Context: ...us()             # Flatten the tokens             loss_fct = CrossEntropyLoss()             shift_logits = s...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from typing ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=1)         >>> tokenizer.batch_decode(generate_id...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...to `"gelu"`             if not specified.         max_position_embeddings (`int`, *optional*, defaults to 8192):           ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `mlp_dropout`

Occurrences: 4

Context: ...   Whether to use bias in the MLP layers.         mlp_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `mlp_norm`

Occurrences: 2

Context: ...(config=config, layer_idx=layer_idx)         self.mlp_norm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `mlp_output`

Occurrences: 2

Context: ...den_states = self.mlp_norm(hidden_states)         mlp_output = self.mlp(hidden_states)         hidden_states =...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "modernbert-decoder"     attribute_map = {"rope...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `modeling_modernbert`

Occurrences: 1

Context: ...neric import check_model_inputs from ..modernbert.modeling_modernbert import (     ModernBertEmbeddings,     ModernBert...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `modeling_outputs`

Occurrences: 2

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ithPast, SequenceClassifierOutputWithPast from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...self.decoder      def set_output_embeddings(self, new_embeddings):         self.decoder = new_embeddings      @can...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...s": ModernBertDecoderAttention,     }      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `norm_bias`

Occurrences: 7

Context: ...lon used by the rms normalization layers.         norm_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `norm_eps`

Occurrences: 7

Context: ...zer for initializing all weight matrices.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...n_size // config.num_attention_heads         self.num_heads = config.num_attention_heads         self.all_hea...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 22):             ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.model = ModernBe...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `out_drop`

Occurrences: 2

Context: ...en_size, bias=config.attention_bias)         self.out_drop = nn.Dropout(config.attention_dropout)          s...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `pad_token_id`

Occurrences: 10

Context: ... to use bias in the normalization layers.         pad_token_id (`int`, *optional*, defaults to 50283):          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `past_key_values`

Occurrences: 30

Context: ..._rope_theta"}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vocab_...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `pooled_logits`

Occurrences: 6

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `position_ids`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...self.gradient_checkpointing = False          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ted QKV) so be sure to adapt to this         self.q_proj = nn.Linear(self.config.hidden_size, self.all_hea...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `reference_compile`

Occurrences: 1

Context: ...   # for consistency with ModernBert         self.reference_compile = False          # Set up layer_types for standar...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...se AttributeError("No need to inherit!")      def resize_token_embeddings(self, *args, **kwargs):         raise AttributeEr...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...France is"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `rope_local_base_freq`

Occurrences: 2

Context: ...ttr(self, "global_rope_theta", 160_000.0)         rope_local_base_freq = getattr(self, "local_rope_theta", 10000.0)     ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ... "full_attention" or "sliding_attention".         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ... global_attn_every_n_layers         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...fig.norm_eps, bias=config.norm_bias)         self.rotary_emb = ModernBertDecoderRotaryEmbedding(config=config)...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `sep_token_id`

Occurrences: 4

Context: ...81):             Classification token id.         sep_token_id (`int`, *optional*, defaults to 50282):          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...nput_ids, attention_mask)             batch_size, seq_length = input_ids.shape[:2]         else:             b...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...   return self.embeddings.tok_embeddings      def set_input_embeddings(self, value):         self.embeddings.tok_embeddi...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...dings(self):         return self.decoder      def set_output_embeddings(self, new_embeddings):         self.decoder = new...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `shift_labels`

Occurrences: 6

Context: ...ts = logits[..., :-1, :].contiguous()             shift_labels = labels[..., 1:].contiguous()             # Flat...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `shift_logits`

Occurrences: 5

Context: ... # Shift so that tokens < n predict n             shift_logits = logits[..., :-1, :].contiguous()             sh...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...e         # Only compute necessary logits         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `sliding_attention`

Occurrences: 6

Context: ...ry_n_layers`. Should contain "full_attention" or "sliding_attention".         rope_parameters (`RopeParameters`, *opt...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `sliding_window`

Occurrences: 6

Context: ...es ModernBERT but is only half of it         self.sliding_window = local_attention // 2 if local_attention else -1...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `tok_embeddings`

Occurrences: 4

Context: ...ecoderEmbeddings):             init_weight(module.tok_embeddings, stds["embedding"])         elif isinstance(modul...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `torch`

Occurrences: 53

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `transformer_outputs`

Occurrences: 5

Context: ... is computed (Cross-Entropy).         """         transformer_outputs = self.model(             input_ids,             ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ings`.      Examples:      ```python     >>> from transformers import ModernBertDecoderModel, ModernBertDecoderC...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...(module: nn.Module, std: float):             init.trunc_normal_(                 module.weight,                 m...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         ini...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `use_cache`

Occurrences: 14

Context: ...e activation function for the classifier.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...ze, bias=self.config.attention_bias)         self.v_proj = nn.Linear(self.config.hidden_size, self.all_hea...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 50368):          ...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...       if input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             batch_size...

[View in documentation](modular_modernbert_decoder.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...       last_non_pad_token = -1             logger.warning_once(                 f"{self.__class__.__name__} will...

[View in documentation](modular_modernbert_decoder.py_docs.md)

