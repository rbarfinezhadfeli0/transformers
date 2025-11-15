# Keywords: modeling_blt.py

**File**: `src/transformers/models/blt/modeling_blt.py`
**Keywords extracted**: 303

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...ch.nn.functional as F  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_blt.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_blt.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, BltForCausalLM          >>> model = BltForCausal...

[View in documentation](modeling_blt.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_blt.py_docs.md)

### `BltConfig`

Occurrences: 9

Context: ...model_inputs from .configuration_blt import (     BltConfig,     BltGlobalTransformerConfig,     BltLocalDeco...

[View in documentation](modeling_blt.py_docs.md)

### `BltCrossAttention`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class BltCrossAttention(nn.Module):     """Cross-attention module for Blt...

[View in documentation](modeling_blt.py_docs.md)

### `BltForCausalLM`

Occurrences: 4

Context: ... a language modeling head on top.     """ ) class BltForCausalLM(BltPreTrainedModel, GenerationMixin):     config:...

[View in documentation](modeling_blt.py_docs.md)

### `BltGlobalTransformer`

Occurrences: 2

Context: ...norm(hidden_states)         return logits   class BltGlobalTransformer(BltPreTrainedModel):     config: BltGlobalTransfo...

[View in documentation](modeling_blt.py_docs.md)

### `BltGlobalTransformerConfig`

Occurrences: 3

Context: ...om .configuration_blt import (     BltConfig,     BltGlobalTransformerConfig,     BltLocalDecoderConfig,     BltLocalEncoderCo...

[View in documentation](modeling_blt.py_docs.md)

### `BltLocalDecoder`

Occurrences: 2

Context: ...es, :]          return reduced_embeddings   class BltLocalDecoder(BltPreTrainedModel):     config: BltLocalDecoderC...

[View in documentation](modeling_blt.py_docs.md)

### `BltLocalDecoderConfig`

Occurrences: 3

Context: ...   BltConfig,     BltGlobalTransformerConfig,     BltLocalDecoderConfig,     BltLocalEncoderConfig,     BltPatcherConfig,...

[View in documentation](modeling_blt.py_docs.md)

### `BltLocalEncoder`

Occurrences: 2

Context: ...dex=1, layer_name="local_decoder"),     }   class BltLocalEncoder(BltPreTrainedModel):     config: BltLocalEncoderC...

[View in documentation](modeling_blt.py_docs.md)

### `BltLocalEncoderConfig`

Occurrences: 3

Context: ...TransformerConfig,     BltLocalDecoderConfig,     BltLocalEncoderConfig,     BltPatcherConfig, )   class BltMLP(nn.Module...

[View in documentation](modeling_blt.py_docs.md)

### `BltMLP`

Occurrences: 2

Context: ...calEncoderConfig,     BltPatcherConfig, )   class BltMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blt.py_docs.md)

### `BltModel`

Occurrences: 3

Context: ...in     )      return cross_attention_mask   class BltModel(BltPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_blt.py_docs.md)

### `BltPatcher`

Occurrences: 3

Context: ...dded[:, :last_nonzero]      return padded   class BltPatcher(BltPreTrainedModel):     config: BltPatcherConfig...

[View in documentation](modeling_blt.py_docs.md)

### `BltPatcherConfig`

Occurrences: 3

Context: ...ocalDecoderConfig,     BltLocalEncoderConfig,     BltPatcherConfig, )   class BltMLP(nn.Module):     def __init__(se...

[View in documentation](modeling_blt.py_docs.md)

### `BltPreTrainedModel`

Occurrences: 8

Context: ...attn_output, attn_weights   @auto_docstring class BltPreTrainedModel(PreTrainedModel):     config: BltConfig     input...

[View in documentation](modeling_blt.py_docs.md)

### `BltRMSNorm`

Occurrences: 8

Context: ...self.up_proj(x))         return down_proj   class BltRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_blt.py_docs.md)

### `BltRotaryEmbedding`

Occurrences: 5

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class BltRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_blt.py_docs.md)

### `BltSelfAttention`

Occurrences: 5

Context: ...ze = config.hidden_size          self.self_attn = BltSelfAttention(config=config, layer_idx=layer_idx)         self....

[View in documentation](modeling_blt.py_docs.md)

### `BltTransformerLayer`

Occurrences: 7

Context: ...dels.llama.modeling_llama.LlamaDecoderLayer class BltTransformerLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_blt.py_docs.md)

### `Cache`

Occurrences: 9

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_blt.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_blt.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_blt.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 2

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_blt.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_blt.py_docs.md)

### `FloatTensor`

Occurrences: 11

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_blt.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_blt.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_blt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_blt.py_docs.md)

### `Llama`

Occurrences: 4

Context: ....repeat_interleave(freqs, 2, dim=-1)  # diff from Llama: we interleave() instead of cat()             cos...

[View in documentation](modeling_blt.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaDecoderLayer class BltTransformerLayer(GradientCheckpointingLa...

[View in documentation](modeling_blt.py_docs.md)

### `LongTensor`

Occurrences: 24

Context: ...or]] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_blt.py_docs.md)

### `ModuleList`

Occurrences: 6

Context: ...    self.config = config         self.layers = nn.ModuleList(             [BltTransformerLayer(config, layer_i...

[View in documentation](modeling_blt.py_docs.md)

### `Optional`

Occurrences: 72

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.distributions i...

[View in documentation](modeling_blt.py_docs.md)

### `OutputRecorder`

Occurrences: 5

Context: ...ng, can_return_tuple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_blt impor...

[View in documentation](modeling_blt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_blt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_blt.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_blt.py_docs.md)

### `TransformersKwargs`

Occurrences: 9

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_blt.py_docs.md)

### `Unpack`

Occurrences: 10

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_blt.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_blt.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...tcherConfig, )   class BltMLP(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_blt.py_docs.md)

### `_patch_ids_from_lengths`

Occurrences: 3

Context: ...ength,                 )         patch_ids = self._patch_ids_from_lengths(patch_lengths, sequence_length)         if cache_...

[View in documentation](modeling_blt.py_docs.md)

### `_prepare_patch_cross_attention_mask`

Occurrences: 3

Context: ...  embedding_idx += 1      return embeddings   def _prepare_patch_cross_attention_mask(     patch_ids: torch.Tensor,     num_patches: in...

[View in documentation](modeling_blt.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...e, bias=False)         # Ignore copy         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_blt.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ..., x1], dim=-1).flatten(-2)     return rot_x   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_blt.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_blt.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward          if s...

[View in documentation](modeling_blt.py_docs.md)

### `attention_mask`

Occurrences: 36

Context: ...tion_mask: Optional[torch.Tensor] = None,         attention_mask: Optional[torch.Tensor] = None,         full_text...

[View in documentation](modeling_blt.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_blt.py_docs.md)

### `attn_output`

Occurrences: 18

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_blt.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_blt.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import Ou...

[View in documentation](modeling_blt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ... BltConfig     _can_compile_fullgraph = False     base_model_prefix = "model"     _tied_weights_keys = {"model.local_...

[View in documentation](modeling_blt.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ..., temperature=0.6)         >>> result = tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_blt.py_docs.md)

### `batch_size`

Occurrences: 48

Context: ...ional*):                 attention mask of size `(batch_size, sequence_length)` if flash attention is used or ...

[View in documentation](modeling_blt.py_docs.md)

### `byte_group_hash_function`

Occurrences: 2

Context: ...ch.sum(token_tensor * prime_powers, dim=-1)   def byte_group_hash_function(     token_ids: torch.Tensor, group_size: int = 2...

[View in documentation](modeling_blt.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_blt.py_docs.md)

### `cache_position`

Occurrences: 35

Context: ...       use_cache: Optional[bool] = False,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_blt.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...l as F  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_blt.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import OutputRecorder, chec...

[View in documentation](modeling_blt.py_docs.md)

### `causal_mask`

Occurrences: 7

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_blt.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...uple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_blt import (     BltConfig,  ...

[View in documentation](modeling_blt.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         >>> print(result)         If I ...

[View in documentation](modeling_blt.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_blt.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_blt.py_docs.md)

### `compute_hash_embeddings`

Occurrences: 2

Context: ...= hashes % max_hash      return hash_values   def compute_hash_embeddings(     local_encoder_tokens: torch.Tensor,     loca...

[View in documentation](modeling_blt.py_docs.md)

### `configuration_blt`

Occurrences: 1

Context: ...c import OutputRecorder, check_model_inputs from .configuration_blt import (     BltConfig,     BltGlobalTransformerC...

[View in documentation](modeling_blt.py_docs.md)

### `create_causal_mask`

Occurrences: 4

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_blt.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ..._ids,             past_key_values=past_key_values.cross_attention_cache if past_key_values is not None else None,        ...

[View in documentation](modeling_blt.py_docs.md)

### `cross_attention_mask`

Occurrences: 17

Context: ...on_states: Optional[torch.Tensor] = None,         cross_attention_mask: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_blt.py_docs.md)

### `cross_attention_output`

Occurrences: 4

Context: ...nfig.cross_attn_all_layers else 0                 cross_attention_output, _ = self.cross_attn_layers[layer_idx](          ...

[View in documentation](modeling_blt.py_docs.md)

### `cross_attention_states`

Occurrences: 11

Context: ...elf,         hidden_states: torch.Tensor,         cross_attention_states: Optional[torch.Tensor] = None,         cross_att...

[View in documentation](modeling_blt.py_docs.md)

### `cross_attn_all_layers`

Occurrences: 5

Context: ...ayers_to_add = config.num_hidden_layers if config.cross_attn_all_layers else 1         for layer_idx in range(layers_to_a...

[View in documentation](modeling_blt.py_docs.md)

### `cross_attn_decoder`

Occurrences: 2

Context: ...= False         self.config = config         self.cross_attn_decoder = True         self.layers = nn.ModuleList(      ...

[View in documentation](modeling_blt.py_docs.md)

### `cross_attn_k`

Occurrences: 14

Context: ...         out_features=config.hidden_size * config.cross_attn_k,             bias=False,         )         self.e...

[View in documentation](modeling_blt.py_docs.md)

### `cross_attn_layers`

Occurrences: 6

Context: ...nfig.vocab_size, config.hidden_size)         self.cross_attn_layers = nn.ModuleList()         layers_to_add = config....

[View in documentation](modeling_blt.py_docs.md)

### `cross_attn_mask_dec`

Occurrences: 2

Context: ...hs(patch_lengths[:, 1:], sequence_length)         cross_attn_mask_dec = _prepare_patch_cross_attention_mask(           ...

[View in documentation](modeling_blt.py_docs.md)

### `cross_attn_mask_enc`

Occurrences: 2

Context: ...    position_ids=position_ids,         )          cross_attn_mask_enc = _prepare_patch_cross_attention_mask(           ...

[View in documentation](modeling_blt.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...ueeze(-1)).sum(dim=-1) - 1   @auto_docstring(     custom_intro="""     The Blt Text Model with a language modeli...

[View in documentation](modeling_blt.py_docs.md)

### `decoder_config`

Occurrences: 2

Context: ...      self.local_decoder = BltLocalDecoder(config.decoder_config)         num_embeddings = config.encoder_hash_byt...

[View in documentation](modeling_blt.py_docs.md)

### `decoder_patch_ids`

Occurrences: 2

Context: ...tion_ids,             **kwargs,         )         decoder_patch_ids = self._patch_ids_from_lengths(patch_lengths[:, 1...

[View in documentation](modeling_blt.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_blt.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...= model.generate(inputs.input_ids, max_length=40, do_sample=True, temperature=0.6)         >>> result = token...

[View in documentation](modeling_blt.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_blt.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_blt.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_blt.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modeling_blt.py_docs.md)

### `embed_tokens`

Occurrences: 8

Context: ...k,             bias=False,         )         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_blt.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ...      batch_size = hidden_states.shape[0]         embedding_dim = hidden_states.shape[-1]          patch_ids = pa...

[View in documentation](modeling_blt.py_docs.md)

### `embedding_idx`

Occurrences: 3

Context: ...al_encoder.embed_tokens(local_encoder_tokens)     embedding_idx = 0     for func_nb in range(encoder_hash_byte_gr...

[View in documentation](modeling_blt.py_docs.md)

### `encoder_attention_mask`

Occurrences: 6

Context: ...ition: Optional[torch.LongTensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         num_patch...

[View in documentation](modeling_blt.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...ncoderConfig     _can_record_outputs = {         "encoder_attentions": OutputRecorder(BltSelfAttention, index=1, layer...

[View in documentation](modeling_blt.py_docs.md)

### `encoder_config`

Occurrences: 2

Context: ...      self.local_encoder = BltLocalEncoder(config.encoder_config)         self.global_transformer = BltGlobalTrans...

[View in documentation](modeling_blt.py_docs.md)

### `encoder_cross_output_size`

Occurrences: 2

Context: ...no projection needed)         if getattr(config, "encoder_cross_output_size", None) is not None:             self.token_embed...

[View in documentation](modeling_blt.py_docs.md)

### `encoder_cross_states`

Occurrences: 9

Context: ...s = patch_embeds + cross_attention_output         encoder_cross_states = patch_embeds         return hidden_states, enco...

[View in documentation](modeling_blt.py_docs.md)

### `encoder_embeds`

Occurrences: 8

Context: ...        if inputs_embeds is not None:             encoder_embeds = inputs_embeds             batch_size, sequence_...

[View in documentation](modeling_blt.py_docs.md)

### `encoder_hash_byte_group_nb_functions`

Occurrences: 4

Context: ...    encoder_hash_tok_embedding: nn.Embedding,     encoder_hash_byte_group_nb_functions: int,     encoder_hash_byte_group_size: list,    ...

[View in documentation](modeling_blt.py_docs.md)

### `encoder_hash_byte_group_size`

Occurrences: 4

Context: ...   encoder_hash_byte_group_nb_functions: int,     encoder_hash_byte_group_size: list,     encoder_hash_byte_group_vocab: int, ) ...

[View in documentation](modeling_blt.py_docs.md)

### `encoder_hash_byte_group_vocab`

Occurrences: 5

Context: ... int,     encoder_hash_byte_group_size: list,     encoder_hash_byte_group_vocab: int, ) -> torch.Tensor:     """Compute token emb...

[View in documentation](modeling_blt.py_docs.md)

### `encoder_hash_tok_embedding`

Occurrences: 4

Context: ...oder_tokens: torch.Tensor,     local_encoder,     encoder_hash_tok_embedding: nn.Embedding,     encoder_hash_byte_group_nb_fun...

[View in documentation](modeling_blt.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...    dtype=encoder_embeds.dtype,         )         encoder_hidden_states, encoder_cross_states = self.local_encoder(      ...

[View in documentation](modeling_blt.py_docs.md)

### `expected_shape`

Occurrences: 3

Context: ...k, dim=repeat_dim)      # Validate dimensions     expected_shape = (batch_size, q_len, kv_len)     if cross_attent...

[View in documentation](modeling_blt.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_blt.py_docs.md)

### `forward`

Occurrences: 14

Context: ... self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = self.down_proj(self...

[View in documentation](modeling_blt.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ltForCausalLM          >>> model = BltForCausalLM.from_pretrained("Llama-3.2-11B-Vision")         >>> tokenizer = A...

[View in documentation](modeling_blt.py_docs.md)

### `full_chunks`

Occurrences: 2

Context: ...]:             length = length.item()             full_chunks, remainder = divmod(length, max_patch_length)    ...

[View in documentation](modeling_blt.py_docs.md)

### `full_like`

Occurrences: 2

Context: ...).expand(batch_size, -1)         sentinel = torch.full_like(token_indices, seq_len)         padded_indices = ...

[View in documentation](modeling_blt.py_docs.md)

### `full_text_row_masked_out_mask`

Occurrences: 5

Context: ...tion_mask: Optional[torch.Tensor] = None,         full_text_row_masked_out_mask: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_blt.py_docs.md)

### `func_nb`

Occurrences: 2

Context: ...cal_encoder_tokens)     embedding_idx = 0     for func_nb in range(encoder_hash_byte_group_nb_functions):  ...

[View in documentation](modeling_blt.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_blt.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=40,...

[View in documentation](modeling_blt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...st_key_values=past_key_values,         )      def get_input_embeddings(self):         return self.local_encoder.embed_to...

[View in documentation](modeling_blt.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_blt.py_docs.md)

### `get_text_config`

Occurrences: 2

Context: ...nfig: BltConfig):         super().__init__(config.get_text_config())         self.text_config = config.get_text_con...

[View in documentation](modeling_blt.py_docs.md)

### `global_attentions`

Occurrences: 1

Context: ...formerConfig     _can_record_outputs = {         "global_attentions": OutputRecorder(BltSelfAttention, index=1, layer...

[View in documentation](modeling_blt.py_docs.md)

### `global_cache_position`

Occurrences: 3

Context: ...w(batch_size, patch_lengths.shape[1], -1)         global_cache_position = torch.arange(0, encoder_cross_states.shape[1], ...

[View in documentation](modeling_blt.py_docs.md)

### `global_causal_mask`

Occurrences: 2

Context: ..._ids = global_cache_position.unsqueeze(0)         global_causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modeling_blt.py_docs.md)

### `global_config`

Occurrences: 1

Context: ....global_transformer = BltGlobalTransformer(config.global_config)         self.local_decoder = BltLocalDecoder(con...

[View in documentation](modeling_blt.py_docs.md)

### `global_hidden_states`

Occurrences: 2

Context: ...            position_ids=None,         )          global_hidden_states = self.global_transformer(             input_embe...

[View in documentation](modeling_blt.py_docs.md)

### `global_position_ids`

Occurrences: 2

Context: ...e[1], device=encoder_cross_states.device)         global_position_ids = global_cache_position.unsqueeze(0)         glob...

[View in documentation](modeling_blt.py_docs.md)

### `global_transformer`

Occurrences: 3

Context: ...utRecorder(BltSelfAttention, index=1, layer_name="global_transformer"),     }      def __init__(self, config: BltGloba...

[View in documentation](modeling_blt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.gradient_checkpointing = False         self.config = config         self...

[View in documentation](modeling_blt.py_docs.md)

### `group_size`

Occurrences: 6

Context: ...oken_tensor (torch.Tensor): [batch_size, seq_len, group_size] containing token IDs to hash         prime (int)...

[View in documentation](modeling_blt.py_docs.md)

### `hash_ids`

Occurrences: 2

Context: ...size in encoder_hash_byte_group_size:             hash_ids = byte_group_hash_function(local_encoder_tokens, ...

[View in documentation](modeling_blt.py_docs.md)

### `hash_values`

Occurrences: 2

Context: ...= rolling_polynomial_hash(windows, prime)         hash_values = hashes % max_hash      return hash_values   def...

[View in documentation](modeling_blt.py_docs.md)

### `head_dim`

Occurrences: 29

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_blt.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...# Ignore copy         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_blt.py_docs.md)

### `hidden_size`

Occurrences: 46

Context: ...nit__()         self.config = config         self.hidden_size = config.hidden_size         self.intermediate_si...

[View in documentation](modeling_blt.py_docs.md)

### `hidden_size_global`

Occurrences: 1

Context: ...ction = nn.Linear(             in_features=config.hidden_size_global,             out_features=config.hidden_size * co...

[View in documentation](modeling_blt.py_docs.md)

### `hidden_states`

Occurrences: 88

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_blt.py_docs.md)

### `in_features`

Occurrences: 2

Context: ...tch_embedding_projection = nn.Linear(             in_features=config.hidden_size,             out_features=conf...

[View in documentation](modeling_blt.py_docs.md)

### `include_self`

Occurrences: 1

Context: ...patch_ids,             reduce="amax",             include_self=False,         )         reduced_embeddings = red...

[View in documentation](modeling_blt.py_docs.md)

### `init_tokens`

Occurrences: 3

Context: ... include token 0 and 1 as starting tokens         init_tokens = (             torch.tensor([0, 1], dtype=torch....

[View in documentation](modeling_blt.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_blt.py_docs.md)

### `input_embeds`

Occurrences: 9

Context: ...st_init()      def forward(         self,         input_embeds: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_blt.py_docs.md)

### `input_ids`

Occurrences: 29

Context: ...st_init()      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_blt.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...x)         self.mlp = BltMLP(config)         self.input_layernorm = BltRMSNorm(config.hidden_size, eps=config.rms_n...

[View in documentation](modeling_blt.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: BltConfig     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_blt.py_docs.md)

### `inputs_embeds`

Occurrences: 37

Context: ...t_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         patch_emb...

[View in documentation](modeling_blt.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_blt.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...ilon}"   class BltRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_blt.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_blt.py_docs.md)

### `inverted_cross_attn_mask`

Occurrences: 3

Context: ...0.0 (attend), False -> 1.0 (will become -inf)     inverted_cross_attn_mask = 1.0 - cross_attention_mask.to(dtype)     cross_...

[View in documentation](modeling_blt.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...          self.layer_idx = layer_idx         self.is_causal = True          self.q_proj = nn.Linear(self.hidd...

[View in documentation](modeling_blt.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_blt.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.k_norm = BltRMSNorm(self.hidden_size, eps=config.rms_nor...

[View in documentation](modeling_blt.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...m_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_blt.py_docs.md)

### `key_sequence_length`

Occurrences: 1

Context: ...h_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is used.              use_...

[View in documentation](modeling_blt.py_docs.md)

### `key_states`

Occurrences: 15

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_blt.py_docs.md)

### `kv_len`

Occurrences: 5

Context: ..._attention_mask: 4D tensor [batch_size, 1, q_len, kv_len]     """     batch_size, seq_len = patch_ids.shap...

[View in documentation](modeling_blt.py_docs.md)

### `kv_patch_ids`

Occurrences: 3

Context: ...tch_size, num_patches, seq_len)         )         kv_patch_ids = patch_ids.unsqueeze(1).expand(batch_size, num_p...

[View in documentation](modeling_blt.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=output,             past_key_values=past_key_valu...

[View in documentation](modeling_blt.py_docs.md)

### `last_nonzero`

Occurrences: 2

Context: ...!= 0).any(dim=0).sum() < padded.shape[1]:         last_nonzero = (padded != 0).any(dim=0).nonzero().max().item()...

[View in documentation](modeling_blt.py_docs.md)

### `last_token`

Occurrences: 2

Context: ...end positions by shifting start positions         last_token = torch.full_like(patch_start_ids[:, :1], sequenc...

[View in documentation](modeling_blt.py_docs.md)

### `layer_idx`

Occurrences: 28

Context: ...eckpointingLayer):     def __init__(self, config, layer_idx: int):         super().__init__()         self.hi...

[View in documentation](modeling_blt.py_docs.md)

### `layer_name`

Occurrences: 4

Context: ...es": OutputRecorder(BltTransformerLayer, index=0, layer_name="local_decoder"),         "attentions": OutputRec...

[View in documentation](modeling_blt.py_docs.md)

### `layers_to_add`

Occurrences: 4

Context: ... self.cross_attn_layers = nn.ModuleList()         layers_to_add = config.num_hidden_layers if config.cross_attn_a...

[View in documentation](modeling_blt.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ..._size, eps=self.config.rms_norm_eps)         self.lm_head = nn.Linear(             self.config.hidden_size,...

[View in documentation](modeling_blt.py_docs.md)

### `local_decoder`

Occurrences: 4

Context: ...ecorder(BltTransformerLayer, index=0, layer_name="local_decoder"),         "attentions": OutputRecorder(BltSelfAt...

[View in documentation](modeling_blt.py_docs.md)

### `local_encoder`

Occurrences: 9

Context: ...utRecorder(BltSelfAttention, index=1, layer_name="local_encoder"),     }      def __init__(self, config: BltLocal...

[View in documentation](modeling_blt.py_docs.md)

### `local_encoder_tokens`

Occurrences: 3

Context: ...rn hash_values   def compute_hash_embeddings(     local_encoder_tokens: torch.Tensor,     local_encoder,     encoder_has...

[View in documentation](modeling_blt.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_blt.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_blt.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...  cross_attention_mask = inverted_cross_attn_mask.masked_fill(         inverted_cross_attn_mask.to(torch.bool),...

[View in documentation](modeling_blt.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modeling_blt.py_docs.md)

### `max_hash`

Occurrences: 3

Context: ...or, group_size: int = 2, prime: int = 1000000007, max_hash: int = 30000 ):     """Hash token groups and map ...

[View in documentation](modeling_blt.py_docs.md)

### `max_len`

Occurrences: 3

Context: ...      Returns:         torch.Tensor: [batch_size, max_len] tensor of split and padded patch lengths.     ""...

[View in documentation](modeling_blt.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=40, do_sample=True, temperature=0.6)         >>> ...

[View in documentation](modeling_blt.py_docs.md)

### `max_num_images`

Occurrences: 1

Context: ...`torch.Tensor` of shape `(batch_size, seq_length, max_num_images, max_num_tiles)`, *optional*):             Cross-...

[View in documentation](modeling_blt.py_docs.md)

### `max_num_patches`

Occurrences: 3

Context: ...states      def patch_reduce(self, hidden_states, max_num_patches, patch_ids):         """         Reduce variable ...

[View in documentation](modeling_blt.py_docs.md)

### `max_num_tiles`

Occurrences: 1

Context: ...f shape `(batch_size, seq_length, max_num_images, max_num_tiles)`, *optional*):             Cross-attention mask ...

[View in documentation](modeling_blt.py_docs.md)

### `max_patch_length`

Occurrences: 11

Context: ...rocess_patch_lengths(patch_lengths: torch.Tensor, max_patch_length: Optional[int]) -> torch.Tensor:     """     Spli...

[View in documentation](modeling_blt.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_blt.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_blt.py_docs.md)

### `max_valid_patches`

Occurrences: 2

Context: ...padded_mask].reshape(batch_size, seq_len)         max_valid_patches = patch_mask.sum(dim=1).max()         patch_start...

[View in documentation](modeling_blt.py_docs.md)

### `model`

Occurrences: 12

Context: ...sformers.PreTrainedConfig`]):                 The model configuration.             device (`torch.device`...

[View in documentation](modeling_blt.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_blt.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_blt.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...type)   # Modified from transformers.models.llama.modeling_llama.LlamaDecoderLayer class BltTransformerLayer(Gradi...

[View in documentation](modeling_blt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_blt.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_blt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_blt.py_docs.md)

### `modular_blt`

Occurrences: 2

Context: ...ically generated from src/transformers/models/blt/modular_blt.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_blt.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...ates   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_blt.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_blt.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_blt.py_docs.md)

### `num_embeddings`

Occurrences: 2

Context: ... = BltLocalDecoder(config.decoder_config)         num_embeddings = config.encoder_hash_byte_group_nb_functions * l...

[View in documentation](modeling_blt.py_docs.md)

### `num_heads`

Occurrences: 12

Context: ...nit__()         self.config = config         self.num_heads = config.num_attention_heads         self.dropout...

[View in documentation](modeling_blt.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.rotary_emb = BltRotaryEm...

[View in documentation](modeling_blt.py_docs.md)

### `num_key_value_groups`

Occurrences: 4

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_blt.py_docs.md)

### `num_key_value_heads`

Occurrences: 18

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_blt.py_docs.md)

### `num_patches`

Occurrences: 16

Context: ...tion_mask: Optional[torch.Tensor] = None,         num_patches: Optional[int] = None,         patch_ids: Optiona...

[View in documentation](modeling_blt.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...e_heads * self.head_dim, bias=False)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modeling_blt.py_docs.md)

### `offset_hash_ids`

Occurrences: 2

Context: ... correct slice of the fused embedding             offset_hash_ids = hash_ids + embedding_idx * encoder_hash_byte_gr...

[View in documentation](modeling_blt.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_blt.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_blt.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...      in_features=config.hidden_size,             out_features=config.hidden_size * config.cross_attn_k,        ...

[View in documentation](modeling_blt.py_docs.md)

### `padded_indices`

Occurrences: 2

Context: ...= torch.full_like(token_indices, seq_len)         padded_indices = torch.cat([token_indices, sentinel], dim=1)    ...

[View in documentation](modeling_blt.py_docs.md)

### `padded_mask`

Occurrences: 2

Context: ... with inverse to align sentinel correctly         padded_mask = torch.cat([patch_mask, ~patch_mask], dim=1)    ...

[View in documentation](modeling_blt.py_docs.md)

### `padded_tokens`

Occurrences: 2

Context: ...ype=torch.int64, device=token_ids.device)         padded_tokens = torch.cat([padding, token_ids], dim=1)         ...

[View in documentation](modeling_blt.py_docs.md)

### `past_key_values`

Occurrences: 47

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         use_cache: Optio...

[View in documentation](modeling_blt.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_blt.py_docs.md)

### `patch_embedding_projection`

Occurrences: 4

Context: ... = BltRotaryEmbedding(config=config)         self.patch_embedding_projection = nn.Linear(             in_features=config.hidde...

[View in documentation](modeling_blt.py_docs.md)

### `patch_embeds`

Occurrences: 21

Context: ...ts_embeds: Optional[torch.Tensor] = None,         patch_embeds: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_blt.py_docs.md)

### `patch_ends`

Occurrences: 2

Context: ...ch_start_ids[:, :1], sequence_length - 1)         patch_ends = torch.cat((patch_start_ids[:, 1:] - 1, last_tok...

[View in documentation](modeling_blt.py_docs.md)

### `patch_ids`

Occurrences: 18

Context: ...       num_patches: Optional[int] = None,         patch_ids: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_blt.py_docs.md)

### `patch_in_forward`

Occurrences: 1

Context: ...ncoder_config.hidden_size)         if self.config.patch_in_forward:             self.patcher = BltPatcher(config.pat...

[View in documentation](modeling_blt.py_docs.md)

### `patch_lengths`

Occurrences: 34

Context: ... handles variable length patches by assuming that patch_lengths will be 0 for any         extra patches on the *r...

[View in documentation](modeling_blt.py_docs.md)

### `patch_lengths_from_entropies`

Occurrences: 2

Context: ...ize is not None:             patch_lengths = self.patch_lengths_from_entropies(                 entropies=prediction_entropies, ...

[View in documentation](modeling_blt.py_docs.md)

### `patch_mask`

Occurrences: 5

Context: ...tropy values to define patch start points         patch_mask = entropies > threshold          seq_len = patch_...

[View in documentation](modeling_blt.py_docs.md)

### `patch_reduce`

Occurrences: 2

Context: ...n_all_layers:                 patch_embeds = self.patch_reduce(hidden_states, num_patches, patch_ids)           ...

[View in documentation](modeling_blt.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         patch_size: Optional[int] = None,         threshold: Optiona...

[View in documentation](modeling_blt.py_docs.md)

### `patch_start_ids`

Occurrences: 4

Context: ...rts to account for the two initial tokens         patch_start_ids = torch.cat((init_tokens, patch_starts + offset),...

[View in documentation](modeling_blt.py_docs.md)

### `patch_starts`

Occurrences: 6

Context: ...      # Select indices where mask is True         patch_starts = padded_indices[padded_mask].reshape(batch_size,...

[View in documentation](modeling_blt.py_docs.md)

### `patcher_config`

Occurrences: 1

Context: ...ard:             self.patcher = BltPatcher(config.patcher_config)             self.patcher.eval()             for ...

[View in documentation](modeling_blt.py_docs.md)

### `patches_as_queries`

Occurrences: 6

Context: ...  num_patches: int,     sequence_length: int,     patches_as_queries: bool = False,     cross_attn_k: int = 1,     dty...

[View in documentation](modeling_blt.py_docs.md)

### `patching_batch_size`

Occurrences: 2

Context: ...self.config.max_patch_length,                     patching_batch_size=self.config.patching_batch_size,                 ...

[View in documentation](modeling_blt.py_docs.md)

### `patching_mode`

Occurrences: 1

Context: ...patch_lengths is None:             if self.config.patching_mode == "entropy" and self.patcher is not None:       ...

[View in documentation](modeling_blt.py_docs.md)

### `patching_threshold`

Occurrences: 1

Context: ...h_size,                     threshold=self.config.patching_threshold,                     max_patch_length=self.config...

[View in documentation](modeling_blt.py_docs.md)

### `position_embeddings`

Occurrences: 18

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_blt.py_docs.md)

### `position_ids`

Occurrences: 46

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_blt.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...at().expand(position_ids.shape[0], -1, 1)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_blt.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = BltRMSNorm(config.hidden_size, eps=config.rms_n...

[View in documentation](modeling_blt.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e=config.hidden_size)             )          self.post_init()      def forward(         self,         input_i...

[View in documentation](modeling_blt.py_docs.md)

### `prediction_entropies`

Occurrences: 3

Context: ... = self.lm_head(self.norm(hidden_states))         prediction_entropies = torch.distributions.Categorical(logits=logits)....

[View in documentation](modeling_blt.py_docs.md)

### `prime_powers`

Occurrences: 2

Context: ...tensor.shape[-1], device=token_tensor.device)     prime_powers = prime_tensor**powers     return torch.sum(token...

[View in documentation](modeling_blt.py_docs.md)

### `prime_tensor`

Occurrences: 2

Context: ... # hash[1] = 4*31^0 + 5*31^1 + 6*31^2     """     prime_tensor = torch.tensor(prime, dtype=torch.int64, device=t...

[View in documentation](modeling_blt.py_docs.md)

### `process_patch_lengths`

Occurrences: 3

Context: ...             )         return hidden_states   def process_patch_lengths(patch_lengths: torch.Tensor, max_patch_length: Op...

[View in documentation](modeling_blt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_blt.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_blt.py_docs.md)

### `q_len`

Occurrences: 13

Context: ...ition=None,         **kwargs,     ):         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_blt.py_docs.md)

### `q_norm`

Occurrences: 2

Context: ...d_dim, self.hidden_size, bias=False)         self.q_norm = BltRMSNorm(self.hidden_size, eps=config.rms_nor...

[View in documentation](modeling_blt.py_docs.md)

### `q_patch_ids`

Occurrences: 3

Context: ...       # Create patch-to-sequence mapping         q_patch_ids = (             torch.arange(num_patches, device=...

[View in documentation](modeling_blt.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...r_idx         self.is_causal = True          self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_blt.py_docs.md)

### `query_sequence_length`

Occurrences: 1

Context: ...ntion is used or `(batch_size, 1,                 query_sequence_length, key_sequence_length)` if default attention is us...

[View in documentation](modeling_blt.py_docs.md)

### `query_states`

Occurrences: 12

Context: ...    bsz, q_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modeling_blt.py_docs.md)

### `reduced_embeddings`

Occurrences: 6

Context: ....expand(-1, -1, hidden_states.shape[-1])          reduced_embeddings = torch.zeros(             (batch_size, max_num_p...

[View in documentation](modeling_blt.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: BltConfig, devic...

[View in documentation](modeling_blt.py_docs.md)

### `repeat_dim`

Occurrences: 2

Context: ...lier by repeating along appropriate dimension     repeat_dim = 1 if patches_as_queries else -1     cross_atten...

[View in documentation](modeling_blt.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ....float()).transpose(1, 2)             emb = torch.repeat_interleave(freqs, 2, dim=-1)  # diff from Llama: we interlea...

[View in documentation](modeling_blt.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...hidden_states          return hidden_states   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_blt.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ... self.patcher.parameters():                 param.requires_grad = False         else:             self.patcher = ...

[View in documentation](modeling_blt.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...would be:"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_blt.py_docs.md)

### `rms_norm_eps`

Occurrences: 6

Context: ...rnorm = BltRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = BltRMSNo...

[View in documentation](modeling_blt.py_docs.md)

### `rolling_polynomial_hash`

Occurrences: 3

Context: ...start_ids + 1          return patch_lengths   def rolling_polynomial_hash(token_tensor, prime: int = 1000000007):     """  ...

[View in documentation](modeling_blt.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_blt.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_blt.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_blt.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_blt.py_docs.md)

### `rot_x`

Occurrences: 2

Context: ...a.     x1 = x[..., ::2]     x2 = x[..., 1::2]     rot_x = torch.stack([-x2, x1], dim=-1).flatten(-2)     ...

[View in documentation](modeling_blt.py_docs.md)

### `rotary_emb`

Occurrences: 8

Context: ...config.num_hidden_layers)]         )         self.rotary_emb = BltRotaryEmbedding(config=config)         self....

[View in documentation](modeling_blt.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...ous()      return attn_output, attn_weights   def rotate_half(x):     # Split and rotate. Note that this functi...

[View in documentation](modeling_blt.py_docs.md)

### `scatter_reduce`

Occurrences: 1

Context: ...          reduced_embeddings = reduced_embeddings.scatter_reduce(             src=hidden_states,             dim=1...

[View in documentation](modeling_blt.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...tion,             past_key_values=past_key_values.self_attention_cache if past_key_values is not None else None,        ...

[View in documentation](modeling_blt.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = BltSelfAttention(config=config, layer_idx=layer...

[View in documentation](modeling_blt.py_docs.md)

### `self_attn_weights`

Occurrences: 1

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_blt.py_docs.md)

### `seq_len`

Occurrences: 24

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_blt.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...ntion_mask (`torch.Tensor` of shape `(batch_size, seq_length, max_num_images, max_num_tiles)`, *optional*):   ...

[View in documentation](modeling_blt.py_docs.md)

### `sequence_length`

Occurrences: 22

Context: ...             attention mask of size `(batch_size, sequence_length)` if flash attention is used or `(batch_size, 1, ...

[View in documentation](modeling_blt.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.local_encoder.embed_tokens      def set_input_embeddings(self, value):         self.local_encoder.embed_to...

[View in documentation](modeling_blt.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...>>> result = tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_blt.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...hidden_states = outputs.last_hidden_state         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_blt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["BltTransformerLa...

[View in documentation](modeling_blt.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...).__init__(config.get_text_config())         self.text_config = config.get_text_config()         self.vocab_siz...

[View in documentation](modeling_blt.py_docs.md)

### `token`

Occurrences: 16

Context: ...tRotaryEmbedding(config=config)          # Create token embedding projection (use nn.Identity() when no p...

[View in documentation](modeling_blt.py_docs.md)

### `token_embedding_projection`

Occurrences: 3

Context: ...output_size", None) is not None:             self.token_embedding_projection = nn.Linear(                 config.encoder_cross...

[View in documentation](modeling_blt.py_docs.md)

### `token_ids`

Occurrences: 4

Context: ...wers, dim=-1)   def byte_group_hash_function(     token_ids: torch.Tensor, group_size: int = 2, prime: int = ...

[View in documentation](modeling_blt.py_docs.md)

### `token_indices`

Occurrences: 3

Context: ...), and add a sentinel to ensure alignment         token_indices = torch.arange(seq_len, device=entropies.device)....

[View in documentation](modeling_blt.py_docs.md)

### `token_n`

Occurrences: 1

Context: ... = (token_0 * prime^0 + token_1 * prime^1 + ... + token_n * prime^n)      The rolling hash allows the model...

[View in documentation](modeling_blt.py_docs.md)

### `token_positions`

Occurrences: 2

Context: ...         ],             dim=-1,         )         token_positions = torch.arange(seq_len, device=patch_lengths.devi...

[View in documentation](modeling_blt.py_docs.md)

### `token_tensor`

Occurrences: 6

Context: ...eturn patch_lengths   def rolling_polynomial_hash(token_tensor, prime: int = 1000000007):     """     A polynomi...

[View in documentation](modeling_blt.py_docs.md)

### `torch`

Occurrences: 165

Context: ...llable from typing import Optional, Union  import torch import torch.distributions import torch.nn as nn ...

[View in documentation](modeling_blt.py_docs.md)

### `torch.distributions`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.distributions import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_blt.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...n  import torch import torch.distributions import torch.nn as nn import torch.nn.functional as F  from ...ac...

[View in documentation](modeling_blt.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... torch.distributions import torch.nn as nn import torch.nn.functional as F  from ...activations import ACT2FN from ...c...

[View in documentation](modeling_blt.py_docs.md)

### `total_vocab_size`

Occurrences: 2

Context: ... len(config.encoder_hash_byte_group_size)         total_vocab_size = config.encoder_hash_byte_group_vocab * num_embe...

[View in documentation](modeling_blt.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/blt/modular_blt.py. #               Do NOT...

[View in documentation](modeling_blt.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaDecoderLayer`

Occurrences: 1

Context: ...x.dtype), sin.to(dtype=x.dtype)   # Modified from transformers.models.llama.modeling_llama.LlamaDecoderLayer class BltTransformerLayer(GradientCheckpointingLa...

[View in documentation](modeling_blt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_blt.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_blt.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_blt.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_blt.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_blt.py_docs.md)

### `value_states`

Occurrences: 12

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_blt.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_blt.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...)         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_size)         self.cross_attn_laye...

[View in documentation](modeling_blt.py_docs.md)

