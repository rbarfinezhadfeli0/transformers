# Keywords: modular_blt.py

**File**: `src/transformers/models/blt/modular_blt.py`
**Keywords extracted**: 248

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_blt.py_docs.md)

### `AttributeError`

Occurrences: 3

Context: ...   def _init_weights(self, module):         raise AttributeError("No need to inherit it!")      def _update_causal...

[View in documentation](modular_blt.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...reate_causal_mask from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modular_blt.py_docs.md)

### `BltConfig`

Occurrences: 7

Context: ...n_forward, ) from .configuration_blt import (     BltConfig,     BltGlobalTransformerConfig,     BltLocalDeco...

[View in documentation](modular_blt.py_docs.md)

### `BltCrossAttention`

Occurrences: 3

Context: ...      super().__init__(config, layer_idx)   class BltCrossAttention(MllamaTextCrossAttention):     """Cross-attention...

[View in documentation](modular_blt.py_docs.md)

### `BltForCausalLM`

Occurrences: 2

Context: ...squeeze(0).unsqueeze(-1)).sum(dim=-1) - 1   class BltForCausalLM(MllamaForCausalLM):     config: BltConfig     _ca...

[View in documentation](modular_blt.py_docs.md)

### `BltGlobalTransformer`

Occurrences: 2

Context: ...norm(hidden_states)         return logits   class BltGlobalTransformer(BltPreTrainedModel):     config: BltGlobalTransfo...

[View in documentation](modular_blt.py_docs.md)

### `BltGlobalTransformerConfig`

Occurrences: 3

Context: ...om .configuration_blt import (     BltConfig,     BltGlobalTransformerConfig,     BltLocalDecoderConfig,     BltLocalEncoderCo...

[View in documentation](modular_blt.py_docs.md)

### `BltLocalDecoder`

Occurrences: 2

Context: ...es, :]          return reduced_embeddings   class BltLocalDecoder(BltPreTrainedModel):     config: BltLocalDecoderC...

[View in documentation](modular_blt.py_docs.md)

### `BltLocalDecoderConfig`

Occurrences: 3

Context: ...   BltConfig,     BltGlobalTransformerConfig,     BltLocalDecoderConfig,     BltLocalEncoderConfig,     BltPatcherConfig,...

[View in documentation](modular_blt.py_docs.md)

### `BltLocalEncoder`

Occurrences: 2

Context: ... AttributeError("No need to inherit it!")   class BltLocalEncoder(BltPreTrainedModel):     config: BltLocalEncoderC...

[View in documentation](modular_blt.py_docs.md)

### `BltLocalEncoderConfig`

Occurrences: 3

Context: ...TransformerConfig,     BltLocalDecoderConfig,     BltLocalEncoderConfig,     BltPatcherConfig, )   logger = logging.get_l...

[View in documentation](modular_blt.py_docs.md)

### `BltMLP`

Occurrences: 2

Context: ...dded[:, :last_nonzero]      return padded   class BltMLP(MllamaTextMLP):     pass   class BltRMSNorm(Mllam...

[View in documentation](modular_blt.py_docs.md)

### `BltModel`

Occurrences: 3

Context: ...art_ids + 1          return patch_lengths   class BltModel(BltPreTrainedModel):     def __init__(self, confi...

[View in documentation](modular_blt.py_docs.md)

### `BltPatcher`

Occurrences: 3

Context: ...           )         return hidden_states   class BltPatcher(BltPreTrainedModel):     config: BltPatcherConfig...

[View in documentation](modular_blt.py_docs.md)

### `BltPatcherConfig`

Occurrences: 3

Context: ...ocalDecoderConfig,     BltLocalEncoderConfig,     BltPatcherConfig, )   logger = logging.get_logger(__name__)   def ...

[View in documentation](modular_blt.py_docs.md)

### `BltPreTrainedModel`

Occurrences: 7

Context: ...attn_output, attn_weights   @auto_docstring class BltPreTrainedModel(MllamaPreTrainedModel):     config: BltConfig    ...

[View in documentation](modular_blt.py_docs.md)

### `BltRMSNorm`

Occurrences: 7

Context: ...d   class BltMLP(MllamaTextMLP):     pass   class BltRMSNorm(MllamaTextRMSNorm):     pass   class BltRotaryEmb...

[View in documentation](modular_blt.py_docs.md)

### `BltRotaryEmbedding`

Occurrences: 5

Context: ...s BltRMSNorm(MllamaTextRMSNorm):     pass   class BltRotaryEmbedding(LlamaRotaryEmbedding):     @torch.no_grad()     @...

[View in documentation](modular_blt.py_docs.md)

### `BltSelfAttention`

Occurrences: 5

Context: ...     super().__init__()          self.self_attn = BltSelfAttention(config=config, layer_idx=layer_idx)         self....

[View in documentation](modular_blt.py_docs.md)

### `BltTransformerLayer`

Occurrences: 7

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class BltTransformerLayer(MllamaSelfAttentionDecoderLayer):     def __init_...

[View in documentation](modular_blt.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ch.nn.functional as F  from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...maskin...

[View in documentation](modular_blt.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...here appropriate."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modular_blt.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...unctional as F  from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import...

[View in documentation](modular_blt.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 2

Context: ...  from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import create_causal_mask f...

[View in documentation](modular_blt.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_blt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_blt.py_docs.md)

### `Llama`

Occurrences: 1

Context: ....repeat_interleave(freqs, 2, dim=-1)  # diff from Llama: we interleave() instead of cat()             cos...

[View in documentation](modular_blt.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...  # noqa: F401 from ..llama.modeling_llama import LlamaRotaryEmbedding from ..mllama.modeling_mllama import (     Mllama...

[View in documentation](modular_blt.py_docs.md)

### `LongTensor`

Occurrences: 20

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.Te...

[View in documentation](modular_blt.py_docs.md)

### `Mllama`

Occurrences: 1

Context: ...he License. """Blt modular model, inheriting from Mllama where appropriate."""  from collections.abc impor...

[View in documentation](modular_blt.py_docs.md)

### `MllamaPreTrainedModel`

Occurrences: 2

Context: ...deling_mllama import (     MllamaForCausalLM,     MllamaPreTrainedModel,     MllamaSelfAttentionDecoderLayer,     MllamaT...

[View in documentation](modular_blt.py_docs.md)

### `MllamaSelfAttentionDecoderLayer`

Occurrences: 2

Context: ...MllamaForCausalLM,     MllamaPreTrainedModel,     MllamaSelfAttentionDecoderLayer,     MllamaTextCrossAttention,     MllamaTextMLP,...

[View in documentation](modular_blt.py_docs.md)

### `MllamaTextCrossAttention`

Occurrences: 2

Context: ...edModel,     MllamaSelfAttentionDecoderLayer,     MllamaTextCrossAttention,     MllamaTextMLP,     MllamaTextRMSNorm,     Ml...

[View in documentation](modular_blt.py_docs.md)

### `MllamaTextSelfAttention`

Occurrences: 2

Context: ...on,     MllamaTextMLP,     MllamaTextRMSNorm,     MllamaTextSelfAttention,     eager_attention_forward, ) from .configurati...

[View in documentation](modular_blt.py_docs.md)

### `ModuleList`

Occurrences: 6

Context: ...    self.config = config         self.layers = nn.ModuleList(             [BltTransformerLayer(config, layer_i...

[View in documentation](modular_blt.py_docs.md)

### `Optional`

Occurrences: 56

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.distributions i...

[View in documentation](modular_blt.py_docs.md)

### `OutputRecorder`

Occurrences: 5

Context: ...o_docstring, logging from ...utils.generic import OutputRecorder, check_model_inputs from ..cohere2.modeling_coher...

[View in documentation](modular_blt.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_blt.py_docs.md)

### `Unpack`

Occurrences: 8

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_blt.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ntion_mask.shape != expected_shape:         raise ValueError(             f"Cross attention mask shape {cross_...

[View in documentation](modular_blt.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...erLayer(MllamaSelfAttentionDecoderLayer):     def __init__(self, config, layer_idx: int):         super().__...

[View in documentation](modular_blt.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ex=1, layer_name="local_decoder"),     }      def _init_weights(self, module):         raise AttributeError("No n...

[View in documentation](modular_blt.py_docs.md)

### `_patch_ids_from_lengths`

Occurrences: 3

Context: ...ength,                 )         patch_ids = self._patch_ids_from_lengths(patch_lengths, sequence_length)         if cache_...

[View in documentation](modular_blt.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ...AttributeError("No need to inherit it!")      def _prepare_4d_causal_attention_mask_with_cache_position(self, module):         raise AttributeError("No n...

[View in documentation](modular_blt.py_docs.md)

### `_prepare_patch_cross_attention_mask`

Occurrences: 3

Context: ...  embedding_idx += 1      return embeddings   def _prepare_patch_cross_attention_mask(     patch_ids: torch.Tensor,     num_patches: in...

[View in documentation](modular_blt.py_docs.md)

### `_update_causal_mask`

Occurrences: 1

Context: ...AttributeError("No need to inherit it!")      def _update_causal_mask(self, module):         raise AttributeError("No n...

[View in documentation](modular_blt.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_heads, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_blt.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...on_states: Optional[torch.Tensor] = None,         attention_mask: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_blt.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ...stead of cat()             cos = emb.cos() * self.attention_scaling             sin = emb.sin() * self.attention_scal...

[View in documentation](modular_blt.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_blt.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_blt.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_blt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ... BltConfig     _can_compile_fullgraph = False     base_model_prefix = "model"     _tied_weights_keys = {"model.local_...

[View in documentation](modular_blt.py_docs.md)

### `batch_size`

Occurrences: 39

Context: ...      Args:         token_tensor (torch.Tensor): [batch_size, seq_len, group_size] containing token IDs to has...

[View in documentation](modular_blt.py_docs.md)

### `byte_group_hash_function`

Occurrences: 2

Context: ...ch.sum(token_tensor * prime_powers, dim=-1)   def byte_group_hash_function(     token_ids: torch.Tensor, group_size: int = 2...

[View in documentation](modular_blt.py_docs.md)

### `cache_position`

Occurrences: 27

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modular_blt.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...nn as nn import torch.nn.functional as F  from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modular_blt.py_docs.md)

### `causal_mask`

Occurrences: 5

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_blt.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from ..cohere2.modeling_cohere2 import rotate_hal...

[View in documentation](modular_blt.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...nheriting from Mllama where appropriate."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_blt.py_docs.md)

### `compute_hash_embeddings`

Occurrences: 2

Context: ...= hashes % max_hash      return hash_values   def compute_hash_embeddings(     local_encoder_tokens: torch.Tensor,     loca...

[View in documentation](modular_blt.py_docs.md)

### `configuration_blt`

Occurrences: 1

Context: ...lfAttention,     eager_attention_forward, ) from .configuration_blt import (     BltConfig,     BltGlobalTransformerC...

[View in documentation](modular_blt.py_docs.md)

### `create_causal_mask`

Occurrences: 4

Context: ... EncoderDecoderCache from ...masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_blt.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ..._ids,             past_key_values=past_key_values.cross_attention_cache if past_key_values is not None else None,        ...

[View in documentation](modular_blt.py_docs.md)

### `cross_attention_mask`

Occurrences: 14

Context: ... Tuple[torch.Tensor, torch.Tensor]:             - cross_attention_mask: 4D tensor [batch_size, 1, q_len, kv_len]     """...

[View in documentation](modular_blt.py_docs.md)

### `cross_attention_output`

Occurrences: 4

Context: ...nfig.cross_attn_all_layers else 0                 cross_attention_output, _ = self.cross_attn_layers[layer_idx](          ...

[View in documentation](modular_blt.py_docs.md)

### `cross_attention_states`

Occurrences: 9

Context: ...elf,         hidden_states: torch.Tensor,         cross_attention_states: Optional[torch.Tensor] = None,         attention...

[View in documentation](modular_blt.py_docs.md)

### `cross_attn_all_layers`

Occurrences: 5

Context: ...ayers_to_add = config.num_hidden_layers if config.cross_attn_all_layers else 1         for layer_idx in range(layers_to_a...

[View in documentation](modular_blt.py_docs.md)

### `cross_attn_decoder`

Occurrences: 2

Context: ...= False         self.config = config         self.cross_attn_decoder = True         self.layers = nn.ModuleList(      ...

[View in documentation](modular_blt.py_docs.md)

### `cross_attn_k`

Occurrences: 14

Context: ...h: int,     patches_as_queries: bool = False,     cross_attn_k: int = 1,     dtype: torch.dtype = torch.float32,...

[View in documentation](modular_blt.py_docs.md)

### `cross_attn_layers`

Occurrences: 6

Context: ...nfig.vocab_size, config.hidden_size)         self.cross_attn_layers = nn.ModuleList()         layers_to_add = config....

[View in documentation](modular_blt.py_docs.md)

### `cross_attn_mask_dec`

Occurrences: 2

Context: ...hs(patch_lengths[:, 1:], sequence_length)         cross_attn_mask_dec = _prepare_patch_cross_attention_mask(           ...

[View in documentation](modular_blt.py_docs.md)

### `cross_attn_mask_enc`

Occurrences: 2

Context: ...    position_ids=position_ids,         )          cross_attn_mask_enc = _prepare_patch_cross_attention_mask(           ...

[View in documentation](modular_blt.py_docs.md)

### `decoder_config`

Occurrences: 2

Context: ...      self.local_decoder = BltLocalDecoder(config.decoder_config)         num_embeddings = config.encoder_hash_byt...

[View in documentation](modular_blt.py_docs.md)

### `decoder_patch_ids`

Occurrences: 2

Context: ...tion_ids,             **kwargs,         )         decoder_patch_ids = self._patch_ids_from_lengths(patch_lengths[:, 1...

[View in documentation](modular_blt.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_blt.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_blt.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...lamaTextRMSNorm,     MllamaTextSelfAttention,     eager_attention_forward, ) from .configuration_blt import (     BltConfig...

[View in documentation](modular_blt.py_docs.md)

### `embed_tokens`

Occurrences: 8

Context: ...3367900313,     ]      embeddings = local_encoder.embed_tokens(local_encoder_tokens)     embedding_idx = 0     f...

[View in documentation](modular_blt.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ...      batch_size = hidden_states.shape[0]         embedding_dim = hidden_states.shape[-1]          patch_ids = pa...

[View in documentation](modular_blt.py_docs.md)

### `embedding_idx`

Occurrences: 3

Context: ...al_encoder.embed_tokens(local_encoder_tokens)     embedding_idx = 0     for func_nb in range(encoder_hash_byte_gr...

[View in documentation](modular_blt.py_docs.md)

### `encoder_attention_mask`

Occurrences: 6

Context: ...ition: Optional[torch.LongTensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         num_patch...

[View in documentation](modular_blt.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...ncoderConfig     _can_record_outputs = {         "encoder_attentions": OutputRecorder(BltSelfAttention, index=1, layer...

[View in documentation](modular_blt.py_docs.md)

### `encoder_config`

Occurrences: 2

Context: ...      self.local_encoder = BltLocalEncoder(config.encoder_config)         self.global_transformer = BltGlobalTrans...

[View in documentation](modular_blt.py_docs.md)

### `encoder_cross_output_size`

Occurrences: 2

Context: ...no projection needed)         if getattr(config, "encoder_cross_output_size", None) is not None:             self.token_embed...

[View in documentation](modular_blt.py_docs.md)

### `encoder_cross_states`

Occurrences: 9

Context: ...s = patch_embeds + cross_attention_output         encoder_cross_states = patch_embeds         return hidden_states, enco...

[View in documentation](modular_blt.py_docs.md)

### `encoder_embeds`

Occurrences: 8

Context: ...        if inputs_embeds is not None:             encoder_embeds = inputs_embeds             batch_size, sequence_...

[View in documentation](modular_blt.py_docs.md)

### `encoder_hash_byte_group_nb_functions`

Occurrences: 4

Context: ...    encoder_hash_tok_embedding: nn.Embedding,     encoder_hash_byte_group_nb_functions: int,     encoder_hash_byte_group_size: list,    ...

[View in documentation](modular_blt.py_docs.md)

### `encoder_hash_byte_group_size`

Occurrences: 4

Context: ...   encoder_hash_byte_group_nb_functions: int,     encoder_hash_byte_group_size: list,     encoder_hash_byte_group_vocab: int, ) ...

[View in documentation](modular_blt.py_docs.md)

### `encoder_hash_byte_group_vocab`

Occurrences: 5

Context: ... int,     encoder_hash_byte_group_size: list,     encoder_hash_byte_group_vocab: int, ) -> torch.Tensor:     """Compute token emb...

[View in documentation](modular_blt.py_docs.md)

### `encoder_hash_tok_embedding`

Occurrences: 4

Context: ...oder_tokens: torch.Tensor,     local_encoder,     encoder_hash_tok_embedding: nn.Embedding,     encoder_hash_byte_group_nb_fun...

[View in documentation](modular_blt.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...    dtype=encoder_embeds.dtype,         )         encoder_hidden_states, encoder_cross_states = self.local_encoder(      ...

[View in documentation](modular_blt.py_docs.md)

### `expected_shape`

Occurrences: 3

Context: ...k, dim=repeat_dim)      # Validate dimensions     expected_shape = (batch_size, q_len, kv_len)     if cross_attent...

[View in documentation](modular_blt.py_docs.md)

### `forward`

Occurrences: 9

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded...

[View in documentation](modular_blt.py_docs.md)

### `full_chunks`

Occurrences: 2

Context: ...]:             length = length.item()             full_chunks, remainder = divmod(length, max_patch_length)    ...

[View in documentation](modular_blt.py_docs.md)

### `full_like`

Occurrences: 2

Context: ...).expand(batch_size, -1)         sentinel = torch.full_like(token_indices, seq_len)         padded_indices = ...

[View in documentation](modular_blt.py_docs.md)

### `full_text_row_masked_out_mask`

Occurrences: 3

Context: ..._mask: Optional[torch.LongTensor] = None,         full_text_row_masked_out_mask: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_blt.py_docs.md)

### `func_nb`

Occurrences: 2

Context: ...cal_encoder_tokens)     embedding_idx = 0     for func_nb in range(encoder_hash_byte_group_nb_functions):  ...

[View in documentation](modular_blt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...st_key_values=past_key_values,         )      def get_input_embeddings(self):         return self.local_encoder.embed_to...

[View in documentation](modular_blt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...onfig,     BltPatcherConfig, )   logger = logging.get_logger(__name__)   def rolling_polynomial_hash(token_ten...

[View in documentation](modular_blt.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_blt.py_docs.md)

### `global_attentions`

Occurrences: 1

Context: ...formerConfig     _can_record_outputs = {         "global_attentions": OutputRecorder(BltSelfAttention, index=1, layer...

[View in documentation](modular_blt.py_docs.md)

### `global_cache_position`

Occurrences: 3

Context: ...w(batch_size, patch_lengths.shape[1], -1)         global_cache_position = torch.arange(0, encoder_cross_states.shape[1], ...

[View in documentation](modular_blt.py_docs.md)

### `global_causal_mask`

Occurrences: 2

Context: ..._ids = global_cache_position.unsqueeze(0)         global_causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_blt.py_docs.md)

### `global_config`

Occurrences: 1

Context: ....global_transformer = BltGlobalTransformer(config.global_config)         self.local_decoder = BltLocalDecoder(con...

[View in documentation](modular_blt.py_docs.md)

### `global_hidden_states`

Occurrences: 2

Context: ...            position_ids=None,         )          global_hidden_states = self.global_transformer(             input_embe...

[View in documentation](modular_blt.py_docs.md)

### `global_position_ids`

Occurrences: 2

Context: ...e[1], device=encoder_cross_states.device)         global_position_ids = global_cache_position.unsqueeze(0)         glob...

[View in documentation](modular_blt.py_docs.md)

### `global_transformer`

Occurrences: 3

Context: ...utRecorder(BltSelfAttention, index=1, layer_name="global_transformer"),     }      def __init__(self, config: BltGloba...

[View in documentation](modular_blt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.gradient_checkpointing = False         self.config = config         self...

[View in documentation](modular_blt.py_docs.md)

### `group_size`

Occurrences: 6

Context: ...oken_tensor (torch.Tensor): [batch_size, seq_len, group_size] containing token IDs to hash         prime (int)...

[View in documentation](modular_blt.py_docs.md)

### `hash_ids`

Occurrences: 2

Context: ...size in encoder_hash_byte_group_size:             hash_ids = byte_group_hash_function(local_encoder_tokens, ...

[View in documentation](modular_blt.py_docs.md)

### `hash_values`

Occurrences: 2

Context: ...= rolling_polynomial_hash(windows, prime)         hash_values = hashes % max_hash      return hash_values   def...

[View in documentation](modular_blt.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ...uery_states.view(bsz, q_len, self.num_heads, self.head_dim).transpose(1, 2)          cross_attention_states ...

[View in documentation](modular_blt.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ...         self.input_layernorm = BltRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_atten...

[View in documentation](modular_blt.py_docs.md)

### `hidden_size_global`

Occurrences: 1

Context: ...ction = nn.Linear(             in_features=config.hidden_size_global,             out_features=config.hidden_size * co...

[View in documentation](modular_blt.py_docs.md)

### `hidden_states`

Occurrences: 51

Context: ...norm_eps)      def forward(         self,         hidden_states: torch.Tensor,         cross_attention_states: Op...

[View in documentation](modular_blt.py_docs.md)

### `in_features`

Occurrences: 2

Context: ...tch_embedding_projection = nn.Linear(             in_features=config.hidden_size,             out_features=conf...

[View in documentation](modular_blt.py_docs.md)

### `include_self`

Occurrences: 1

Context: ...patch_ids,             reduce="amax",             include_self=False,         )         reduced_embeddings = red...

[View in documentation](modular_blt.py_docs.md)

### `init_tokens`

Occurrences: 3

Context: ... include token 0 and 1 as starting tokens         init_tokens = (             torch.tensor([0, 1], dtype=torch....

[View in documentation](modular_blt.py_docs.md)

### `input_embeds`

Occurrences: 9

Context: ...st_init()      def forward(         self,         input_embeds: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_blt.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ...st_init()      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_blt.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...x)         self.mlp = BltMLP(config)         self.input_layernorm = BltRMSNorm(config.hidden_size, eps=config.rms_n...

[View in documentation](modular_blt.py_docs.md)

### `inputs_embeds`

Occurrences: 37

Context: ...t_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         patch_emb...

[View in documentation](modular_blt.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ..., position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(position_ids.shape[...

[View in documentation](modular_blt.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modular_blt.py_docs.md)

### `inverted_cross_attn_mask`

Occurrences: 3

Context: ...0.0 (attend), False -> 1.0 (will become -inf)     inverted_cross_attn_mask = 1.0 - cross_attention_mask.to(dtype)     cross_...

[View in documentation](modular_blt.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ... = None):         super().__init__()         self.is_causal = False         self.q_norm = BltRMSNorm(self.hid...

[View in documentation](modular_blt.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.k_norm = BltRMSNorm(self.hidden_size, eps=config.rms_nor...

[View in documentation](modular_blt.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...cross_attention_states)         key_states = self.k_proj(cross_attention_states)         value_states = se...

[View in documentation](modular_blt.py_docs.md)

### `key_states`

Occurrences: 4

Context: ...tes = self.k_norm(cross_attention_states)         key_states = self.k_proj(cross_attention_states)         val...

[View in documentation](modular_blt.py_docs.md)

### `kv_len`

Occurrences: 5

Context: ..._attention_mask: 4D tensor [batch_size, 1, q_len, kv_len]     """     batch_size, seq_len = patch_ids.shap...

[View in documentation](modular_blt.py_docs.md)

### `kv_patch_ids`

Occurrences: 3

Context: ...tch_size, num_patches, seq_len)         )         kv_patch_ids = patch_ids.unsqueeze(1).expand(batch_size, num_p...

[View in documentation](modular_blt.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=output,             past_key_values=past_key_valu...

[View in documentation](modular_blt.py_docs.md)

### `last_nonzero`

Occurrences: 2

Context: ...!= 0).any(dim=0).sum() < padded.shape[1]:         last_nonzero = (padded != 0).any(dim=0).nonzero().max().item()...

[View in documentation](modular_blt.py_docs.md)

### `last_token`

Occurrences: 2

Context: ...end positions by shifting start positions         last_token = torch.full_like(patch_start_ids[:, :1], sequenc...

[View in documentation](modular_blt.py_docs.md)

### `layer_idx`

Occurrences: 22

Context: ...tionDecoderLayer):     def __init__(self, config, layer_idx: int):         super().__init__()          self.s...

[View in documentation](modular_blt.py_docs.md)

### `layer_name`

Occurrences: 4

Context: ...es": OutputRecorder(BltTransformerLayer, index=0, layer_name="local_decoder"),         "attentions": OutputRec...

[View in documentation](modular_blt.py_docs.md)

### `layers_to_add`

Occurrences: 4

Context: ... self.cross_attn_layers = nn.ModuleList()         layers_to_add = config.num_hidden_layers if config.cross_attn_a...

[View in documentation](modular_blt.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ..._size, eps=self.config.rms_norm_eps)         self.lm_head = nn.Linear(             self.config.hidden_size,...

[View in documentation](modular_blt.py_docs.md)

### `local_decoder`

Occurrences: 4

Context: ...ecorder(BltTransformerLayer, index=0, layer_name="local_decoder"),         "attentions": OutputRecorder(BltSelfAt...

[View in documentation](modular_blt.py_docs.md)

### `local_encoder`

Occurrences: 9

Context: ...ings(     local_encoder_tokens: torch.Tensor,     local_encoder,     encoder_hash_tok_embedding: nn.Embedding,   ...

[View in documentation](modular_blt.py_docs.md)

### `local_encoder_tokens`

Occurrences: 3

Context: ...rn hash_values   def compute_hash_embeddings(     local_encoder_tokens: torch.Tensor,     local_encoder,     encoder_has...

[View in documentation](modular_blt.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_blt.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modular_blt.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...  cross_attention_mask = inverted_cross_attn_mask.masked_fill(         inverted_cross_attn_mask.to(torch.bool),...

[View in documentation](modular_blt.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ... Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_blt.py_docs.md)

### `max_hash`

Occurrences: 3

Context: ...or, group_size: int = 2, prime: int = 1000000007, max_hash: int = 30000 ):     """Hash token groups and map ...

[View in documentation](modular_blt.py_docs.md)

### `max_len`

Occurrences: 3

Context: ...      Returns:         torch.Tensor: [batch_size, max_len] tensor of split and padded patch lengths.     ""...

[View in documentation](modular_blt.py_docs.md)

### `max_num_patches`

Occurrences: 3

Context: ...states      def patch_reduce(self, hidden_states, max_num_patches, patch_ids):         """         Reduce variable ...

[View in documentation](modular_blt.py_docs.md)

### `max_patch_length`

Occurrences: 11

Context: ...rocess_patch_lengths(patch_lengths: torch.Tensor, max_patch_length: Optional[int]) -> torch.Tensor:     """     Spli...

[View in documentation](modular_blt.py_docs.md)

### `max_valid_patches`

Occurrences: 2

Context: ...padded_mask].reshape(batch_size, seq_len)         max_valid_patches = patch_mask.sum(dim=1).max()         patch_start...

[View in documentation](modular_blt.py_docs.md)

### `model`

Occurrences: 7

Context: ...d # limitations under the License. """Blt modular model, inheriting from Mllama where appropriate."""  fr...

[View in documentation](modular_blt.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...re2 import rotate_half  # noqa: F401 from ..llama.modeling_llama import LlamaRotaryEmbedding from ..mllama.modelin...

[View in documentation](modular_blt.py_docs.md)

### `modeling_mllama`

Occurrences: 1

Context: ...g_llama import LlamaRotaryEmbedding from ..mllama.modeling_mllama import (     MllamaForCausalLM,     MllamaPreTrai...

[View in documentation](modular_blt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modular_blt.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils...

[View in documentation](modular_blt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_rope_utils import dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_blt.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...and map to range [0, max_hash]."""     with torch.no_grad():         batch_size, seq_len = token_ids.shape ...

[View in documentation](modular_blt.py_docs.md)

### `num_embeddings`

Occurrences: 2

Context: ... = BltLocalDecoder(config.decoder_config)         num_embeddings = config.encoder_hash_byte_group_nb_functions * l...

[View in documentation](modular_blt.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...query_states = query_states.view(bsz, q_len, self.num_heads, self.head_dim).transpose(1, 2)          cross_at...

[View in documentation](modular_blt.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.rotary_emb = BltRotaryEm...

[View in documentation](modular_blt.py_docs.md)

### `num_key_value_heads`

Occurrences: 2

Context: ...       key_states = key_states.view(bsz, -1, self.num_key_value_heads, self.head_dim).transpose(1, 2)         value_sta...

[View in documentation](modular_blt.py_docs.md)

### `num_patches`

Occurrences: 16

Context: ..._attention_mask(     patch_ids: torch.Tensor,     num_patches: int,     sequence_length: int,     patches_as_qu...

[View in documentation](modular_blt.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ..._len, -1).contiguous()         attn_output = self.o_proj(attn_output)         attn_output = attn_output + ...

[View in documentation](modular_blt.py_docs.md)

### `offset_hash_ids`

Occurrences: 2

Context: ... correct slice of the fused embedding             offset_hash_ids = hash_ids + embedding_idx * encoder_hash_byte_gr...

[View in documentation](modular_blt.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...      in_features=config.hidden_size,             out_features=config.hidden_size * config.cross_attn_k,        ...

[View in documentation](modular_blt.py_docs.md)

### `padded_indices`

Occurrences: 2

Context: ...= torch.full_like(token_indices, seq_len)         padded_indices = torch.cat([token_indices, sentinel], dim=1)    ...

[View in documentation](modular_blt.py_docs.md)

### `padded_mask`

Occurrences: 2

Context: ... with inverse to align sentinel correctly         padded_mask = torch.cat([patch_mask, ~patch_mask], dim=1)    ...

[View in documentation](modular_blt.py_docs.md)

### `padded_tokens`

Occurrences: 2

Context: ...ype=torch.int64, device=token_ids.device)         padded_tokens = torch.cat([padding, token_ids], dim=1)         ...

[View in documentation](modular_blt.py_docs.md)

### `past_key_values`

Occurrences: 38

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_blt.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_blt.py_docs.md)

### `patch_embedding_projection`

Occurrences: 4

Context: ... = BltRotaryEmbedding(config=config)         self.patch_embedding_projection = nn.Linear(             in_features=config.hidde...

[View in documentation](modular_blt.py_docs.md)

### `patch_embeds`

Occurrences: 21

Context: ...ts_embeds: Optional[torch.Tensor] = None,         patch_embeds: Optional[torch.Tensor] = None,         attention...

[View in documentation](modular_blt.py_docs.md)

### `patch_ends`

Occurrences: 2

Context: ...ch_start_ids[:, :1], sequence_length - 1)         patch_ends = torch.cat((patch_start_ids[:, 1:] - 1, last_tok...

[View in documentation](modular_blt.py_docs.md)

### `patch_ids`

Occurrences: 18

Context: ...gs   def _prepare_patch_cross_attention_mask(     patch_ids: torch.Tensor,     num_patches: int,     sequence...

[View in documentation](modular_blt.py_docs.md)

### `patch_in_forward`

Occurrences: 1

Context: ...ncoder_config.hidden_size)         if self.config.patch_in_forward:             self.patcher = BltPatcher(config.pat...

[View in documentation](modular_blt.py_docs.md)

### `patch_lengths`

Occurrences: 34

Context: ... cross_attention_mask   def process_patch_lengths(patch_lengths: torch.Tensor, max_patch_length: Optional[int]) -...

[View in documentation](modular_blt.py_docs.md)

### `patch_lengths_from_entropies`

Occurrences: 2

Context: ...ize is not None:             patch_lengths = self.patch_lengths_from_entropies(                 entropies=prediction_entropies, ...

[View in documentation](modular_blt.py_docs.md)

### `patch_mask`

Occurrences: 5

Context: ...tropy values to define patch start points         patch_mask = entropies > threshold          seq_len = patch_...

[View in documentation](modular_blt.py_docs.md)

### `patch_reduce`

Occurrences: 2

Context: ...n_all_layers:                 patch_embeds = self.patch_reduce(hidden_states, num_patches, patch_ids)           ...

[View in documentation](modular_blt.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         patch_size: Optional[int] = None,         threshold: Optiona...

[View in documentation](modular_blt.py_docs.md)

### `patch_start_ids`

Occurrences: 4

Context: ...rts to account for the two initial tokens         patch_start_ids = torch.cat((init_tokens, patch_starts + offset),...

[View in documentation](modular_blt.py_docs.md)

### `patch_starts`

Occurrences: 6

Context: ...      # Select indices where mask is True         patch_starts = padded_indices[padded_mask].reshape(batch_size,...

[View in documentation](modular_blt.py_docs.md)

### `patcher_config`

Occurrences: 1

Context: ...ard:             self.patcher = BltPatcher(config.patcher_config)             self.patcher.eval()             for ...

[View in documentation](modular_blt.py_docs.md)

### `patches_as_queries`

Occurrences: 6

Context: ...  num_patches: int,     sequence_length: int,     patches_as_queries: bool = False,     cross_attn_k: int = 1,     dty...

[View in documentation](modular_blt.py_docs.md)

### `patching_batch_size`

Occurrences: 2

Context: ...self.config.max_patch_length,                     patching_batch_size=self.config.patching_batch_size,                 ...

[View in documentation](modular_blt.py_docs.md)

### `patching_mode`

Occurrences: 1

Context: ...patch_lengths is None:             if self.config.patching_mode == "entropy" and self.patcher is not None:       ...

[View in documentation](modular_blt.py_docs.md)

### `patching_threshold`

Occurrences: 1

Context: ...h_size,                     threshold=self.config.patching_threshold,                     max_patch_length=self.config...

[View in documentation](modular_blt.py_docs.md)

### `position_embeddings`

Occurrences: 12

Context: ...(0).expand(batch_size, -1)             )          position_embeddings = self.rotary_emb(hidden_states, position_ids)   ...

[View in documentation](modular_blt.py_docs.md)

### `position_ids`

Occurrences: 35

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modular_blt.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...at().expand(position_ids.shape[0], -1, 1)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modular_blt.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = BltRMSNorm(config.hidden_size, eps=config.rms_n...

[View in documentation](modular_blt.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e=config.hidden_size)             )          self.post_init()      def forward(         self,         input_i...

[View in documentation](modular_blt.py_docs.md)

### `prediction_entropies`

Occurrences: 3

Context: ... = self.lm_head(self.norm(hidden_states))         prediction_entropies = torch.distributions.Categorical(logits=logits)....

[View in documentation](modular_blt.py_docs.md)

### `prime_powers`

Occurrences: 2

Context: ...tensor.shape[-1], device=token_tensor.device)     prime_powers = prime_tensor**powers     return torch.sum(token...

[View in documentation](modular_blt.py_docs.md)

### `prime_tensor`

Occurrences: 2

Context: ... # hash[1] = 4*31^0 + 5*31^1 + 6*31^2     """     prime_tensor = torch.tensor(prime, dtype=torch.int64, device=t...

[View in documentation](modular_blt.py_docs.md)

### `process_patch_lengths`

Occurrences: 3

Context: ....min     )      return cross_attention_mask   def process_patch_lengths(patch_lengths: torch.Tensor, max_patch_length: Op...

[View in documentation](modular_blt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_blt.py_docs.md)

### `q_len`

Occurrences: 8

Context: ...- cross_attention_mask: 4D tensor [batch_size, 1, q_len, kv_len]     """     batch_size, seq_len = patch_...

[View in documentation](modular_blt.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...t__()         self.is_causal = False         self.q_norm = BltRMSNorm(self.hidden_size, eps=config.rms_nor...

[View in documentation](modular_blt.py_docs.md)

### `q_patch_ids`

Occurrences: 3

Context: ...       # Create patch-to-sequence mapping         q_patch_ids = (             torch.arange(num_patches, device=...

[View in documentation](modular_blt.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...q_norm(hidden_states)         query_states = self.q_proj(query_states)         query_states = query_states...

[View in documentation](modular_blt.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...     bsz, q_len, _ = hidden_states.size()         query_states = self.q_norm(hidden_states)         query_states...

[View in documentation](modular_blt.py_docs.md)

### `reduced_embeddings`

Occurrences: 6

Context: ....expand(-1, -1, hidden_states.shape[-1])          reduced_embeddings = torch.zeros(             (batch_size, max_num_p...

[View in documentation](modular_blt.py_docs.md)

### `repeat_dim`

Occurrences: 2

Context: ...lier by repeating along appropriate dimension     repeat_dim = 1 if patches_as_queries else -1     cross_atten...

[View in documentation](modular_blt.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...1     cross_attention_mask = cross_attention_mask.repeat_interleave(cross_attn_k, dim=repeat_dim)      # Validate dim...

[View in documentation](modular_blt.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ... self.patcher.parameters():                 param.requires_grad = False         else:             self.patcher = ...

[View in documentation](modular_blt.py_docs.md)

### `rms_norm_eps`

Occurrences: 6

Context: ...rnorm = BltRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = BltRMSNo...

[View in documentation](modular_blt.py_docs.md)

### `rolling_polynomial_hash`

Occurrences: 3

Context: ..., )   logger = logging.get_logger(__name__)   def rolling_polynomial_hash(token_tensor, prime: int = 1000000007):     """  ...

[View in documentation](modular_blt.py_docs.md)

### `rotary_emb`

Occurrences: 8

Context: ...config.num_hidden_layers)]         )         self.rotary_emb = BltRotaryEmbedding(config=config)         self....

[View in documentation](modular_blt.py_docs.md)

### `rotate_half`

Occurrences: 1

Context: ...del_inputs from ..cohere2.modeling_cohere2 import rotate_half  # noqa: F401 from ..llama.modeling_llama import ...

[View in documentation](modular_blt.py_docs.md)

### `scatter_reduce`

Occurrences: 1

Context: ...          reduced_embeddings = reduced_embeddings.scatter_reduce(             src=hidden_states,             dim=1...

[View in documentation](modular_blt.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...tion,             past_key_values=past_key_values.self_attention_cache if past_key_values is not None else None,        ...

[View in documentation](modular_blt.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...x: int):         super().__init__()          self.self_attn = BltSelfAttention(config=config, layer_idx=layer...

[View in documentation](modular_blt.py_docs.md)

### `seq_len`

Occurrences: 17

Context: ...        token_tensor (torch.Tensor): [batch_size, seq_len, group_size] containing token IDs to hash        ...

[View in documentation](modular_blt.py_docs.md)

### `sequence_length`

Occurrences: 19

Context: ...atch_ids: torch.Tensor,     num_patches: int,     sequence_length: int,     patches_as_queries: bool = False,     c...

[View in documentation](modular_blt.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.local_encoder.embed_tokens      def set_input_embeddings(self, value):         self.local_encoder.embed_to...

[View in documentation](modular_blt.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...hidden_states = outputs.last_hidden_state         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_blt.py_docs.md)

### `token`

Occurrences: 9

Context: ...or): [batch_size, seq_len, group_size] containing token IDs to hash         prime (int): Prime number use...

[View in documentation](modular_blt.py_docs.md)

### `token_embedding_projection`

Occurrences: 3

Context: ...output_size", None) is not None:             self.token_embedding_projection = nn.Linear(                 config.encoder_cross...

[View in documentation](modular_blt.py_docs.md)

### `token_ids`

Occurrences: 4

Context: ...wers, dim=-1)   def byte_group_hash_function(     token_ids: torch.Tensor, group_size: int = 2, prime: int = ...

[View in documentation](modular_blt.py_docs.md)

### `token_indices`

Occurrences: 3

Context: ...), and add a sentinel to ensure alignment         token_indices = torch.arange(seq_len, device=entropies.device)....

[View in documentation](modular_blt.py_docs.md)

### `token_n`

Occurrences: 1

Context: ... = (token_0 * prime^0 + token_1 * prime^1 + ... + token_n * prime^n)      The rolling hash allows the model...

[View in documentation](modular_blt.py_docs.md)

### `token_positions`

Occurrences: 2

Context: ...         ],             dim=-1,         )         token_positions = torch.arange(seq_len, device=patch_lengths.devi...

[View in documentation](modular_blt.py_docs.md)

### `token_tensor`

Occurrences: 6

Context: ...et_logger(__name__)   def rolling_polynomial_hash(token_tensor, prime: int = 1000000007):     """     A polynomi...

[View in documentation](modular_blt.py_docs.md)

### `torch`

Occurrences: 108

Context: ...llable from typing import Optional, Union  import torch import torch.distributions import torch.nn as nn ...

[View in documentation](modular_blt.py_docs.md)

### `torch.distributions`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.distributions import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_blt.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...n  import torch import torch.distributions import torch.nn as nn import torch.nn.functional as F  from ...ca...

[View in documentation](modular_blt.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... torch.distributions import torch.nn as nn import torch.nn.functional as F  from ...cache_utils import Cache, DynamicCa...

[View in documentation](modular_blt.py_docs.md)

### `total_vocab_size`

Occurrences: 2

Context: ... len(config.encoder_hash_byte_group_size)         total_vocab_size = config.encoder_hash_byte_group_vocab * num_embe...

[View in documentation](modular_blt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...te."""  from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modular_blt.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_blt.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...oss_attention_states)         value_states = self.v_proj(cross_attention_states)         key_states = key_...

[View in documentation](modular_blt.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tes = self.k_proj(cross_attention_states)         value_states = self.v_proj(cross_attention_states)         key...

[View in documentation](modular_blt.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...)         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_size)         self.cross_attn_laye...

[View in documentation](modular_blt.py_docs.md)

