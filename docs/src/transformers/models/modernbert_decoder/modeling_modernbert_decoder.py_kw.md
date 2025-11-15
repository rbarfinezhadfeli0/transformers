# Keywords: modeling_modernbert_decoder.py

**File**: `src/transformers/models/modernbert_decoder/modeling_modernbert_decoder.py`
**Keywords extracted**: 221

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, ModernBertDecoderForCausalLM          >>> model ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutput...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `BertEmbeddings`

Occurrences: 1

Context: ...DecoderEmbeddings(nn.Module):     """     Same as BertEmbeddings with a tiny tweak for positional embeddings index...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...es :class:`~transformers.model.bert.modeling_bert.BertIntermediate`     and :class:`~transformers.model.bert.modelin...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...License.  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...r] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...window_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...t 2025 Johns Hopkins University, LightOn, and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...g_idx=config.pad_token_id)         self.norm = nn.LayerNorm(config.hidden_size, eps=config.norm_eps, bias=con...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `LightOn`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨 # Copyright 2025 Johns Hopkins University, LightOn, and the HuggingFace Inc. team. All rights reserv...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `LongTensor`

Occurrences: 15

Context: ...   def compiled_embeddings(self, input_ids: torch.LongTensor) -> torch.Tensor:         return self.drop(self.n...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBert`

Occurrences: 2

Context: ...)   @auto_docstring(     custom_intro="""     The ModernBert Decoder Model with a language modeling head on to...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoder`

Occurrences: 1

Context: ...odule):     """Applies the GLU at the end of each ModernBertDecoder layer.      Compared to the default BERT architec...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderAttention`

Occurrences: 5

Context: ...embed   def eager_attention_forward(     module: "ModernBertDecoderAttention",     query: torch.Tensor,     key: torch.Tensor,...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderConfig`

Occurrences: 12

Context: ...uts from .configuration_modernbert_decoder import ModernBertDecoderConfig   logger = logging.get_logger(__name__)   class M...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderEmbeddings`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class ModernBertDecoderEmbeddings(nn.Module):     """     Same as BertEmbeddings wi...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderForCausalLM`

Occurrences: 5

Context: ...tds["final_out"])         elif isinstance(module, ModernBertDecoderForCausalLM):             init_weight(module.decoder, stds["o...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderForSequenceClassification`

Occurrences: 4

Context: ...nse, stds["out"])         elif isinstance(module, ModernBertDecoderForSequenceClassification):             init_weight(module.classifier, stds...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class ModernBertDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderMLP`

Occurrences: 3

Context: ...           )         return hidden_states   class ModernBertDecoderMLP(nn.Module):     """Applies the GLU at the end of ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderModel`

Occurrences: 4

Context: ... init.zeros_(module.bias)   @auto_docstring class ModernBertDecoderModel(ModernBertDecoderPreTrainedModel):     def __init...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderPreTrainedModel`

Occurrences: 5

Context: ...lf.dense(hidden_states)))   @auto_docstring class ModernBertDecoderPreTrainedModel(PreTrainedModel):     config: ModernBertDecoderCo...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderPredictionHead`

Occurrences: 4

Context: ...+ mlp_output         return hidden_states   class ModernBertDecoderPredictionHead(nn.Module):     def __init__(self, config: Modern...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModernBertDecoderRotaryEmbedding`

Occurrences: 2

Context: ...elf.Wo(self.drop(self.act(input) * gate))   class ModernBertDecoderRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ecoderEmbeddings(config)         self.layers = nn.ModuleList(             [ModernBertDecoderLayer(config, laye...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `Optional`

Occurrences: 42

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `SelfOutput`

Occurrences: 1

Context: ...nd :class:`~transformers.model.bert.modeling_bert.SelfOutput` with a single module that has similar functional...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ... BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...onfig.num_attention_heads != 0:             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `__init__`

Occurrences: 18

Context: ... positional embeddings indexing.     """      def __init__(self, config: ModernBertDecoderConfig):         s...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...derAttention,     }      @torch.no_grad()     def _init_weights(self, module: nn.Module):         cutoff_factor =...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...m_heads = config.num_attention_heads         self.all_head_size = self.head_dim * self.num_heads         self.sca...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...hidden_size, self.all_head_size, bias=self.config.attention_bias)         self.k_proj = nn.Linear(self.config.hidd...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = self.config.attention_dropout         self.is_c...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `attention_mask`

Occurrences: 19

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     dropout: float = 0.0...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ...= getattr(self, f"{layer_type}_inv_freq")         attention_scaling = getattr(self, f"{layer_type}_attention_scaling"...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `attention_type`

Occurrences: 3

Context: ...g         self.layer_idx = layer_idx         self.attention_type = config.layer_types[layer_idx]         self.attn...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `attn_norm`

Occurrences: 2

Context: ...type = config.layer_types[layer_idx]         self.attn_norm = (             nn.LayerNorm(config.hidden_size, ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `attn_outputs`

Occurrences: 2

Context: ...(hidden_states)          # Self Attention         attn_outputs = self.attn(             hidden_states=hidden_sta...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...ead_dim**-0.5      # Compute attention scores     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...edModel):     config: ModernBertDecoderConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ts.input_ids, max_length=1)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `cache_position`

Occurrences: 15

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import check_model...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...ng      # Use the pre-computed attention mask     causal_mask = attention_mask[:, :, :, : key.shape[-2]]     at...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `causal_mask_mapping`

Occurrences: 3

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import check_model_inputs from .configuration_modernbert_decoder import Mod...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `classifier_activation`

Occurrences: 1

Context: ...classifier_bias)         self.act = ACT2FN[config.classifier_activation]         self.norm = nn.LayerNorm(config.hidden_s...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `classifier_bias`

Occurrences: 2

Context: ...ar(config.hidden_size, config.hidden_size, config.classifier_bias)         self.act = ACT2FN[config.classifier_acti...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `classifier_dropout`

Occurrences: 1

Context: ...bias)         self.drop = torch.nn.Dropout(config.classifier_dropout)          # Initialize weights and apply final pr...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "The capital of France is Paris...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `compiled_embeddings`

Occurrences: 2

Context: ...ropout)      @torch.compile(dynamic=True)     def compiled_embeddings(self, input_ids: torch.LongTensor) -> torch.Tenso...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ..._type"]             rope_init_fn: Callable = self.compute_default_rope_parameters             if self.rope_type[layer_type] != "def...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `configuration_modernbert_decoder`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_modernbert_decoder import ModernBertDecoderConfig   logger = logging...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `curr_attention_scaling`

Occurrences: 2

Context: ...rope_type[layer_type]]             curr_inv_freq, curr_attention_scaling = rope_init_fn(self.config, device, layer_type=la...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `curr_inv_freq`

Occurrences: 3

Context: ...FUNCTIONS[self.rope_type[layer_type]]             curr_inv_freq, curr_attention_scaling = rope_init_fn(self.confi...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...past_key_values,         )   @auto_docstring(     custom_intro="""     The ModernBert Decoder Model with a langu...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `cutoff_factor`

Occurrences: 5

Context: ...f _init_weights(self, module: nn.Module):         cutoff_factor = self.config.initializer_cutoff_factor         i...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `decoder_bias`

Occurrences: 1

Context: ...onfig.hidden_size, config.vocab_size, bias=config.decoder_bias)          # Initialize weights and apply final pr...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `decoder_layer`

Occurrences: 4

Context: ...ates, position_ids, layer_type)          for idx, decoder_layer in enumerate(self.layers):             hidden_sta...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ..._half(k) * sin)     return q_embed, k_embed   def eager_attention_forward(     module: "ModernBertDecoderAttention",     qu...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `embedding_dropout`

Occurrences: 1

Context: ....norm_bias)         self.drop = nn.Dropout(config.embedding_dropout)      @torch.compile(dynamic=True)     def compil...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `final_norm`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.final_norm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `final_out`

Occurrences: 2

Context: ...ing": self.config.initializer_range,             "final_out": self.config.hidden_size**-0.5,         }       ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `forward`

Occurrences: 9

Context: ...lf.norm(self.tok_embeddings(input_ids)))      def forward(         self, input_ids: Optional[torch.LongTens...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> model = ModernBertDecoderForCausalLM.from_pretrained("blab-jhu/test-32m-dec")         >>> tokenizer = ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...         causal_mask_mapping = {                 "full_attention": create_causal_mask(**mask_kwargs),             ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=1) ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inting = False          self.post_init()      def get_input_embeddings(self):         return self.embeddings.tok_embeddi...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...import ModernBertDecoderConfig   logger = logging.get_logger(__name__)   class ModernBertDecoderEmbeddings(nn....

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.decoder      def set_o...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...ecoderRotaryEmbedding(config=config)         self.gradient_checkpointing = False          self.post_init()      def get_in...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...ype]["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `hidden_activation`

Occurrences: 1

Context: ...config.mlp_bias)         self.act = ACT2FN[config.hidden_activation]         self.drop = nn.Dropout(config.mlp_dropou...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.no...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `hidden_states`

Occurrences: 46

Context: ...        if inputs_embeds is not None:             hidden_states = self.drop(self.norm(inputs_embeds))         els...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `init_weight`

Occurrences: 11

Context: ... None:             cutoff_factor = 3          def init_weight(module: nn.Module, std: float):             init....

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `initializer_cutoff_factor`

Occurrences: 1

Context: ...: nn.Module):         cutoff_factor = self.config.initializer_cutoff_factor         if cutoff_factor is None:             cut...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...)          stds = {             "in": self.config.initializer_range,             "out": self.config.initializer_range...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": hidden_states,                 "attention_mask"...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ...e(dynamic=True)     def compiled_embeddings(self, input_ids: torch.LongTensor) -> torch.Tensor:         retur...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `inputs_embeds`

Occurrences: 20

Context: ...lf, input_ids: Optional[torch.LongTensor] = None, inputs_embeds: Optional[torch.Tensor] = None     ) -> torch.Ten...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...elf.Wi = nn.Linear(config.hidden_size, int(config.intermediate_size) * 2, bias=config.mlp_bias)         self.act = AC...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ... ModernBertDecoderRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...self, f"{layer_type}_attention_scaling")          inv_freq_expanded = inv_freq[None, :, None].float().expand(position...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...pout = self.config.attention_dropout         self.is_causal = True          if config.hidden_size % config.nu...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `is_sliding`

Occurrences: 1

Context: ... = None):         super().__init__()         self.is_sliding = config.layer_types[layer_idx] == "sliding_atten...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...ze, bias=self.config.attention_bias)         self.k_proj = nn.Linear(self.config.hidden_size, self.all_hea...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `layer_idx`

Occurrences: 15

Context: ...f __init__(self, config: ModernBertDecoderConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `layer_type`

Occurrences: 19

Context: ...r_types))         self.rope_type = {}         for layer_type in self.layer_types:             rope_params = se...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `layer_types`

Occurrences: 8

Context: ...dings          self.config = config          self.layer_types = list(set(config.layer_types))         self.rope...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...del = ModernBertDecoderModel(config)         self.lm_head = ModernBertDecoderPredictionHead(config)        ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `loss_fct`

Occurrences: 9

Context: ...us()             # Flatten the tokens             loss_fct = CrossEntropyLoss()             shift_logits = s...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=1)         >>> tokenizer.batch_decode(generate_id...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `mlp_bias`

Occurrences: 2

Context: ...e, int(config.intermediate_size) * 2, bias=config.mlp_bias)         self.act = ACT2FN[config.hidden_activati...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `mlp_dropout`

Occurrences: 1

Context: ...activation]         self.drop = nn.Dropout(config.mlp_dropout)         self.Wo = nn.Linear(config.intermediate_...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `mlp_norm`

Occurrences: 2

Context: ...(config=config, layer_idx=layer_idx)         self.mlp_norm = nn.LayerNorm(config.hidden_size, eps=config.nor...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `mlp_output`

Occurrences: 2

Context: ...den_states = self.mlp_norm(hidden_states)         mlp_output = self.mlp(hidden_states)         hidden_states =...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `modeling_bert`

Occurrences: 2

Context: ...s block replaces :class:`~transformers.model.bert.modeling_bert.BertIntermediate`     and :class:`~transformers.m...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `modeling_outputs`

Occurrences: 2

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ithPast, SequenceClassifierOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `modernbert_decoder`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/modernbert_decoder/modular_modernbert_decoder.py. #               Do...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `modular_modernbert_decoder`

Occurrences: 2

Context: ...d from src/transformers/models/modernbert_decoder/modular_modernbert_decoder.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...self.decoder      def set_output_embeddings(self, new_embeddings):         self.decoder = new_embeddings      @can...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `norm_bias`

Occurrences: 5

Context: ...fig.hidden_size, eps=config.norm_eps, bias=config.norm_bias)         self.drop = nn.Dropout(config.embedding_...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `norm_eps`

Occurrences: 5

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.norm_eps, bias=config.norm_bias)         self.drop = nn.Dr...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...n_size // config.num_attention_heads         self.num_heads = config.num_attention_heads         self.all_hea...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...g.initializer_range / math.sqrt(2.0 * self.config.num_hidden_layers),             "embedding": self.config.initialize...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.model = ModernBe...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `out_drop`

Occurrences: 2

Context: ...en_size, bias=config.attention_bias)         self.out_drop = nn.Dropout(config.attention_dropout)          s...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.norm = nn.LayerNorm(config.hidden_s...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.norm = nn.Layer...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `past_key_values`

Occurrences: 29

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `pooled_logits`

Occurrences: 6

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids, layer_type=None):         inv_freq = getattr(sel...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...self.gradient_checkpointing = False          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ted QKV) so be sure to adapt to this         self.q_proj = nn.Linear(self.config.hidden_size, self.all_hea...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `reference_compile`

Occurrences: 1

Context: ...eddings(input_ids)                 if self.config.reference_compile                 else self.drop(self.norm(self.tok...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: ModernBertDecode...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...France is"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ...ayer_type] = rope_params["rope_type"]             rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ayer_types:             rope_params = self.config.rope_parameters[layer_type]             if rope_params is None:  ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `rope_parameters_dict`

Occurrences: 1

Context: ...    # For backward compatibility standardize the `rope_parameters_dict` if it uses old format         base = config.rope...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `rope_params`

Occurrences: 3

Context: ...  for layer_type in self.layer_types:             rope_params = self.config.rope_parameters[layer_type]        ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       base = config.rope_parameters[layer_type]["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `rope_type`

Occurrences: 5

Context: ...ypes = list(set(config.layer_types))         self.rope_type = {}         for layer_type in self.layer_types: ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...fig.norm_eps, bias=config.norm_bias)         self.rotary_emb = ModernBertDecoderRotaryEmbedding(config=config)...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,         layer_type: Option...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...nput_ids, attention_mask)             batch_size, seq_length = input_ids.shape[:2]         else:             b...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...   return self.embeddings.tok_embeddings      def set_input_embeddings(self, value):         self.embeddings.tok_embeddi...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...dings(self):         return self.decoder      def set_output_embeddings(self, new_embeddings):         self.decoder = new...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `shift_labels`

Occurrences: 6

Context: ...ts = logits[..., :-1, :].contiguous()             shift_labels = labels[..., 1:].contiguous()             # Flat...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `shift_logits`

Occurrences: 5

Context: ... # Shift so that tokens < n predict n             shift_logits = logits[..., :-1, :].contiguous()             sh...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...e         # Only compute necessary logits         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...lf.is_sliding = config.layer_types[layer_idx] == "sliding_attention"         self.config = config         self.layer_...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...t = 0.0,     scaling: Optional[float] = None,     sliding_window: Optional[int] = None,     **kwargs, ) -> tuple[t...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...DecoderConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["ModernBertDecode...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `tok_embeddings`

Occurrences: 7

Context: ...nit__()         self.config = config         self.tok_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `torch`

Occurrences: 81

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `transformer_outputs`

Occurrences: 5

Context: ... is computed (Cross-Entropy).         """         transformer_outputs = self.model(             input_ids,             ...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/modernbert_decoder/modular_modernbert_deco...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...(module: nn.Module, std: float):             init.trunc_normal_(                 module.weight,                 m...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...ts_embeds: Optional[torch.Tensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...ze, bias=self.config.attention_bias)         self.v_proj = nn.Linear(self.config.hidden_size, self.all_hea...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...        self.tok_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...       if input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             batch_size...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...       last_non_pad_token = -1             logger.warning_once(                 f"{self.__class__.__name__} will...

[View in documentation](modeling_modernbert_decoder.py_docs.md)

