# Keywords: modular_granite.py

**File**: `src/transformers/models/granite/modular_granite.py`
**Keywords extracted**: 90

---

## Keyword Index

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...reate_causal_mask from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...processing_utils ...

[View in documentation](modular_granite.py_docs.md)

### `Cache`

Occurrences: 5

Context: ... from torch import nn  from ...cache_utils import Cache, DynamicCache from ...masking_utils import create...

[View in documentation](modular_granite.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...orch import nn  from ...cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask f...

[View in documentation](modular_granite.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...]] = None,         **kwargs,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_granite.py_docs.md)

### `GraniteAttention`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class GraniteAttention(LlamaAttention):     """Multi-headed attention fr...

[View in documentation](modular_granite.py_docs.md)

### `GraniteConfig`

Occurrences: 4

Context: ...rainedModel, ) from .configuration_granite import GraniteConfig   logger = logging.get_logger(__name__)   class G...

[View in documentation](modular_granite.py_docs.md)

### `GraniteDecoderLayer`

Occurrences: 2

Context: ...elf.scaling = config.attention_multiplier   class GraniteDecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_granite.py_docs.md)

### `GraniteForCausalLM`

Occurrences: 2

Context: ...     attentions=all_self_attns,         )   class GraniteForCausalLM(LlamaForCausalLM):     def forward(         self,...

[View in documentation](modular_granite.py_docs.md)

### `GraniteModel`

Occurrences: 2

Context: ...inedModel(LlamaPreTrainedModel):     pass   class GraniteModel(LlamaModel):     def __init__(self, config: Grani...

[View in documentation](modular_granite.py_docs.md)

### `GranitePreTrainedModel`

Occurrences: 2

Context: ...lf_attn_weights,)          return outputs   class GranitePreTrainedModel(LlamaPreTrainedModel):     pass   class GraniteMo...

[View in documentation](modular_granite.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 IBM and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modular_granite.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ... logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,    ...

[View in documentation](modular_granite.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaModel,     LlamaP...

[View in documentation](modular_granite.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...     LlamaDecoderLayer,     LlamaForCausalLM,     LlamaModel,     LlamaPreTrainedModel, ) from .configuration_...

[View in documentation](modular_granite.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...rLayer,     LlamaForCausalLM,     LlamaModel,     LlamaPreTrainedModel, ) from .configuration_granite import GraniteConf...

[View in documentation](modular_granite.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modular_granite.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...fig.embedding_multiplier         self.layers = nn.ModuleList(             [GraniteDecoderLayer(config, layer_i...

[View in documentation](modular_granite.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...limitations under the License. from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_granite.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..llama.modeling_llama import (    ...

[View in documentation](modular_granite.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...lLMOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_granite.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_granite.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(self, config: GraniteConfig, layer_idx: Optional[...

[View in documentation](modular_granite.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...s=position_ids)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_granite.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modular_granite.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_granite.py_docs.md)

### `attention_multiplier`

Occurrences: 1

Context: ...(config, layer_idx)         self.scaling = config.attention_multiplier   class GraniteDecoderLayer(LlamaDecoderLayer):  ...

[View in documentation](modular_granite.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...ional*):                 attention mask of size `(batch_size, sequence_length)` if flash attention is used or ...

[View in documentation](modular_granite.py_docs.md)

### `cache_position`

Occurrences: 15

Context: ...       use_cache: Optional[bool] = False,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_granite.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...Union  import torch from torch import nn  from ...cache_utils import Cache, DynamicCache from ...masking_utils ...

[View in documentation](modular_granite.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_granite.py_docs.md)

### `configuration_granite`

Occurrences: 1

Context: ...    LlamaModel,     LlamaPreTrainedModel, ) from .configuration_granite import GraniteConfig   logger = logging.get_logge...

[View in documentation](modular_granite.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ... Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_granite.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modular_granite.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modular_granite.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modular_granite.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_granite.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modular_granite.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          inputs_embeds = inputs_embeds...

[View in documentation](modular_granite.py_docs.md)

### `embedding_multiplier`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.embedding_multiplier = config.embedding_multiplier         self.layers...

[View in documentation](modular_granite.py_docs.md)

### `forward`

Occurrences: 3

Context: ...tion(config=config, layer_idx=layer_idx)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_granite.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_granite import GraniteConfig   logger = logging.get_logger(__name__)   class GraniteAttention(LlamaAttention...

[View in documentation](modular_granite.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_granite.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ... of input_ids or inputs_embeds")          if self.gradient_checkpointing and self.training and use_cache:             logg...

[View in documentation](modular_granite.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...tional embeddings of shape `(batch_size, seq_len, head_dim)`,                 with `head_dim` being the embe...

[View in documentation](modular_granite.py_docs.md)

### `hidden_states`

Occurrences: 32

Context: ...ayer_idx)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_granite.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_granite.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_granite.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...ual = hidden_states          hidden_states = self.input_layernorm(hidden_states)          # Self Attention         ...

[View in documentation](modular_granite.py_docs.md)

### `inputs_embeds`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_granite.py_docs.md)

### `key_sequence_length`

Occurrences: 1

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.             outpu...

[View in documentation](modular_granite.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_granite.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...""      def __init__(self, config: GraniteConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_granite.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modular_granite.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modular_granite.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])         logit...

[View in documentation](modular_granite.py_docs.md)

### `logits_scaling`

Occurrences: 1

Context: ...ndices, :])         logits = logits / self.config.logits_scaling  # main diff with Llama          loss = None     ...

[View in documentation](modular_granite.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_granite.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_granite.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_granite.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...s import TransformersKwargs, logging from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_granite.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modular_granite.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )      def forward(         self,      ...

[View in documentation](modular_granite.py_docs.md)

### `output_attentions`

Occurrences: 21

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modular_granite.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_granite.py_docs.md)

### `past_key_values`

Occurrences: 22

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modular_granite.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_granite.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_granite.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_granite.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.post_attention_layernorm(hidden_states)         hidden_states = self.mlp(h...

[View in documentation](modular_granite.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_granite.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modular_granite.py_docs.md)

### `residual_multiplier`

Occurrences: 4

Context: ... super().__init__(config, layer_idx)         self.residual_multiplier = config.residual_multiplier         self.self_at...

[View in documentation](modular_granite.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids=position_ids)        ...

[View in documentation](modular_granite.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...tiplier = config.residual_multiplier         self.self_attn = GraniteAttention(config=config, layer_idx=layer...

[View in documentation](modular_granite.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_granite.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modular_granite.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...             attention mask of size `(batch_size, sequence_length)` if flash attention is used or `(batch_size, 1, ...

[View in documentation](modular_granite.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_granite.py_docs.md)

### `torch`

Occurrences: 29

Context: ...cense. from typing import Optional, Union  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modular_granite.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_granite.py_docs.md)

### `use_cache`

Occurrences: 20

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_granite.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ... self.loss_function(logits=logits, labels=labels, vocab_size=self.config.vocab_size, **kwargs)          return...

[View in documentation](modular_granite.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...d self.training and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modular_granite.py_docs.md)

