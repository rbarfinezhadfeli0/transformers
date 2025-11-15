# Keywords: modular_diffllama.py

**File**: `src/transformers/models/diffllama/modular_diffllama.py`
**Keywords extracted**: 122

---

## Keyword Index

### `Cache`

Occurrences: 4

Context: ...initialization as init from ...cache_utils import Cache, StaticCache from ...modeling_flash_attention_uti...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlama`

Occurrences: 3

Context: ...t_logger(__name__)  _CHECKPOINT_FOR_DOC = "kajuma/DiffLlama-0.3B-handcut" _CONFIG_FOR_DOC = "DiffLlamaConfig"...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaAttention`

Occurrences: 8

Context: ...Embedding(LlamaRotaryEmbedding):     pass   class DiffLlamaAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaAttention.forward`

Occurrences: 1

Context: ...dapt to     SDPA API.     """      # Adapted from DiffLlamaAttention.forward     def forward(         self,         hidden_sta...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaConfig`

Occurrences: 4

Context: ...t MistralMLP from .configuration_diffllama import DiffLlamaConfig   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaDecoderLayer`

Occurrences: 1

Context: ...n2,     "sdpa": DiffLlamaSdpaAttention, }   class DiffLlamaDecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaFlashAttention2`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class DiffLlamaFlashAttention2(DiffLlamaAttention):     """     DiffLlama flash ...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaForCausalLM`

Occurrences: 2

Context: ...lass DiffLlamaModel(LlamaModel):     pass   class DiffLlamaForCausalLM(GemmaForCausalLM):     pass   class DiffLlamaForS...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaForQuestionAnswering`

Occurrences: 2

Context: ...LlamaForSequenceClassification):     pass   class DiffLlamaForQuestionAnswering(LlamaForQuestionAnswering):     pass   class Diff...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaForSequenceClassification`

Occurrences: 2

Context: ...maForCausalLM(GemmaForCausalLM):     pass   class DiffLlamaForSequenceClassification(LlamaForSequenceClassification):     pass   class...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaForTokenClassification`

Occurrences: 2

Context: ...ring(LlamaForQuestionAnswering):     pass   class DiffLlamaForTokenClassification(LlamaForTokenClassification):     pass   __all__ ...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaMLP`

Occurrences: 1

Context: ...dcut" _CONFIG_FOR_DOC = "DiffLlamaConfig"   class DiffLlamaMLP(MistralMLP):     pass   def lambda_init_fn(layer_...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaModel`

Occurrences: 2

Context: ...lambda_k2, 0, self.config.lambda_std_dev)   class DiffLlamaModel(LlamaModel):     pass   class DiffLlamaForCausalL...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaPreTrainedModel`

Occurrences: 2

Context: ...tion](config=config, layer_idx=layer_idx)   class DiffLlamaPreTrainedModel(LlamaPreTrainedModel):     _supports_flex_attn = ...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaRotaryEmbedding`

Occurrences: 1

Context: ...rn 0.8 - 0.6 * math.exp(-0.3 * layer_idx)   class DiffLlamaRotaryEmbedding(LlamaRotaryEmbedding):     pass   class DiffLlama...

[View in documentation](modular_diffllama.py_docs.md)

### `DiffLlamaSdpaAttention`

Occurrences: 2

Context: ..._output)         return attn_output, None   class DiffLlamaSdpaAttention(DiffLlamaAttention):     """     DiffLlama attent...

[View in documentation](modular_diffllama.py_docs.md)

### `GemmaForCausalLM`

Occurrences: 2

Context: ...import logging from ..gemma.modeling_gemma import GemmaForCausalLM from ..llama.modeling_llama import (     LlamaDec...

[View in documentation](modular_diffllama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2024 weak-kajuma and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modular_diffllama.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... & inference so it is recommended to not cast the LayerNorms         # in fp32. (DiffLlamaRMSNorm handles it c...

[View in documentation](modular_diffllama.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...CausalLM from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaForQuestionAnswering,     LlamaForSeque...

[View in documentation](modular_diffllama.py_docs.md)

### `LlamaForQuestionAnswering`

Occurrences: 2

Context: ...odeling_llama import (     LlamaDecoderLayer,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaFor...

[View in documentation](modular_diffllama.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...aDecoderLayer,     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaModel,...

[View in documentation](modular_diffllama.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...nswering,     LlamaForSequenceClassification,     LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     Ll...

[View in documentation](modular_diffllama.py_docs.md)

### `LlamaModel`

Occurrences: 2

Context: ...ssification,     LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     LlamaRotaryEmbeddi...

[View in documentation](modular_diffllama.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ... LlamaForTokenClassification,     LlamaModel,     LlamaPreTrainedModel,     LlamaRotaryEmbedding,     apply_rotary_pos_e...

[View in documentation](modular_diffllama.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...on,     LlamaModel,     LlamaPreTrainedModel,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     repeat_kv, ) from ...

[View in documentation](modular_diffllama.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modular_diffllama.py_docs.md)

### `MistralMLP`

Occurrences: 2

Context: ...peat_kv, ) from ..mistral.modeling_mistral import MistralMLP from .configuration_diffllama import DiffLlamaCon...

[View in documentation](modular_diffllama.py_docs.md)

### `Optional`

Occurrences: 18

Context: ...under the License. import math from typing import Optional  import torch from torch import nn  from ... impo...

[View in documentation](modular_diffllama.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ports_top_left_mask from ...modeling_utils import PreTrainedModel from ...utils import logging from ..gemma.modelin...

[View in documentation](modular_diffllama.py_docs.md)

### `RoCm`

Occurrences: 1

Context: ... TODO: Should be removed once Flash Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 genera...

[View in documentation](modular_diffllama.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ...ization as init from ...cache_utils import Cache, StaticCache from ...modeling_flash_attention_utils import _fl...

[View in documentation](modular_diffllama.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...(past_key_values, StaticCache):             raise ValueError(                 "`static` cache implementation i...

[View in documentation](modular_diffllama.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...rom 'Attention Is All You Need' paper"""      def __init__(self, config: DiffLlamaConfig, layer_idx: Optiona...

[View in documentation](modular_diffllama.py_docs.md)

### `_flash_attention_forward`

Occurrences: 3

Context: ...che from ...modeling_flash_attention_utils import _flash_attention_forward, flash_attn_supports_top_left_mask from ...modeli...

[View in documentation](modular_diffllama.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ion_backend = False      @torch.no_grad()     def _init_weights(self, module):         PreTrainedModel._init_weig...

[View in documentation](modular_diffllama.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 4

Context: ...amaPreTrainedModel,     LlamaRotaryEmbedding,     apply_rotary_pos_emb,     repeat_kv, ) from ..mistral.modeling_mistral...

[View in documentation](modular_diffllama.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...size, self.num_heads * self.head_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size...

[View in documentation](modular_diffllama.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...creating this class."             )          self.attention_dropout = config.attention_dropout         self.hidden_si...

[View in documentation](modular_diffllama.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_diffllama.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...tic` cache implementation is not compatible with `attn_implementation==flash_attention_2` "                 "make sure ...

[View in documentation](modular_diffllama.py_docs.md)

### `attn_mask`

Occurrences: 2

Context: ....2) bugged with non-contiguous inputs with custom attn_mask,         # Reference: https://github.com/pytorch/...

[View in documentation](modular_diffllama.py_docs.md)

### `attn_output`

Occurrences: 34

Context: ...= lambda_1 - lambda_2 + self.lambda_init          attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modular_diffllama.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...states = value_states.repeat(1, 2, 1, 1)          attn_weights = torch.matmul(query_states, key_states.transpose...

[View in documentation](modular_diffllama.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...on requires the input to have the shape         # batch_size x seq_length x head_dim x hidden_dim         # th...

[View in documentation](modular_diffllama.py_docs.md)

### `cache_kwargs`

Occurrences: 6

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_diffllama.py_docs.md)

### `cache_position`

Occurrences: 12

Context: ... = None,         use_cache: bool = False,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_diffllama.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...cache_utils import Cache, StaticCache from ...modeling_flash_...

[View in documentation](modular_diffllama.py_docs.md)

### `causal_mask`

Occurrences: 8

Context: ...o matter the length, we just slice it             causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modular_diffllama.py_docs.md)

### `configuration_diffllama`

Occurrences: 1

Context: ....mistral.modeling_mistral import MistralMLP from .configuration_diffllama import DiffLlamaConfig   logger = logging.get_log...

[View in documentation](modular_diffllama.py_docs.md)

### `device_type`

Occurrences: 2

Context: ...         input_dtype = query_states.dtype         device_type = query_states.device.type if query_states.device...

[View in documentation](modular_diffllama.py_docs.md)

### `dropout_p`

Occurrences: 1

Context: ...s,             attn_mask=causal_mask,             dropout_p=self.attention_dropout if self.training else 0.0,...

[View in documentation](modular_diffllama.py_docs.md)

### `dropout_rate`

Occurrences: 3

Context: ...ue_states = value_states.transpose(1, 2)          dropout_rate = self.attention_dropout if self.training else 0....

[View in documentation](modular_diffllama.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...SNorm(2 * self.head_dim, eps=config.rms_norm_eps, elementwise_affine=False)      def forward(         self,         hi...

[View in documentation](modular_diffllama.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...sh Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 generates top-left aligned causal mask, while...

[View in documentation](modular_diffllama.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 2

Context: ..._attention_utils import _flash_attention_forward, flash_attn_supports_top_left_mask from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_diffllama.py_docs.md)

### `forward`

Occurrences: 7

Context: ...will "                 "lead to errors during the forward call if caching is used. Please make sure to prov...

[View in documentation](modular_diffllama.py_docs.md)

### `get_autocast_dtype`

Occurrences: 2

Context: ...       target_dtype = (                     torch.get_autocast_dtype(device_type)                     if hasattr(torch...

[View in documentation](modular_diffllama.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 1

Context: ...t_autocast_dtype")                     else torch.get_autocast_gpu_dtype()                 )             # Handle the case...

[View in documentation](modular_diffllama.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ffllama import DiffLlamaConfig   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "kajuma/DiffLlam...

[View in documentation](modular_diffllama.py_docs.md)

### `head_dim`

Occurrences: 23

Context: ...m_heads = config.num_attention_heads         self.head_dim = getattr(config, "head_dim", self.hidden_size //...

[View in documentation](modular_diffllama.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...pe         # batch_size x seq_length x head_dim x hidden_dim         # therefore we just need to keep the orig...

[View in documentation](modular_diffllama.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...n_dropout = config.attention_dropout         self.hidden_size = config.hidden_size         self.num_heads = con...

[View in documentation](modular_diffllama.py_docs.md)

### `hidden_states`

Occurrences: 15

Context: ...ne=False)      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_diffllama.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...cache_utils import Cache, StaticC...

[View in documentation](modular_diffllama.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ... (DiffLlamaRMSNorm handles it correctly)          input_dtype = query_states.dtype         device_type = query_...

[View in documentation](modular_diffllama.py_docs.md)

### `is_autocast_enabled`

Occurrences: 1

Context: ...nput_dtype == torch.float32:             if torch.is_autocast_enabled():                 target_dtype = (              ...

[View in documentation](modular_diffllama.py_docs.md)

### `is_causal`

Occurrences: 9

Context: ...ngs = config.max_position_embeddings         self.is_causal = True          self.q_proj = nn.Linear(self.hidd...

[View in documentation](modular_diffllama.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modular_diffllama.py_docs.md)

### `k_seqlen`

Occurrences: 1

Context: ...eware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) produces a wr...

[View in documentation](modular_diffllama.py_docs.md)

### `key_states`

Occurrences: 37

Context: ...query_states = self.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modular_diffllama.py_docs.md)

### `lambda_full`

Occurrences: 6

Context: ...             query_states.dtype         )         lambda_full = lambda_1 - lambda_2 + self.lambda_init         ...

[View in documentation](modular_diffllama.py_docs.md)

### `lambda_init`

Occurrences: 7

Context: ...n_size, bias=config.attention_bias)          self.lambda_init = lambda_init_fn(layer_idx)         self.lambda_q...

[View in documentation](modular_diffllama.py_docs.md)

### `lambda_init_fn`

Occurrences: 2

Context: ...   class DiffLlamaMLP(MistralMLP):     pass   def lambda_init_fn(layer_idx):     return 0.8 - 0.6 * math.exp(-0.3 ...

[View in documentation](modular_diffllama.py_docs.md)

### `lambda_std_dev`

Occurrences: 8

Context: ...f.lambda_q1 = nn.Parameter(torch.normal(0, config.lambda_std_dev, size=(self.head_dim,)))         self.lambda_k1 =...

[View in documentation](modular_diffllama.py_docs.md)

### `layer_idx`

Occurrences: 16

Context: ...amaMLP(MistralMLP):     pass   def lambda_init_fn(layer_idx):     return 0.8 - 0.6 * math.exp(-0.3 * layer_id...

[View in documentation](modular_diffllama.py_docs.md)

### `logging`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import logging from ..gemma.modeling_gemma import GemmaForCausal...

[View in documentation](modular_diffllama.py_docs.md)

### `math`

Occurrences: 3

Context: ...sions and # limitations under the License. import math from typing import Optional  import torch from to...

[View in documentation](modular_diffllama.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...ds         # under this are not used         self.max_position_embeddings = config.max_position_embeddings         self.is_...

[View in documentation](modular_diffllama.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ... ...cache_utils import Cache, StaticCache from ...modeling_flash_attention_utils import _flash_attention_forward, flash_attn_suppo...

[View in documentation](modular_diffllama.py_docs.md)

### `modeling_gemma`

Occurrences: 1

Context: ...edModel from ...utils import logging from ..gemma.modeling_gemma import GemmaForCausalLM from ..llama.modeling_lla...

[View in documentation](modular_diffllama.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...deling_gemma import GemmaForCausalLM from ..llama.modeling_llama import (     LlamaDecoderLayer,     LlamaForQuest...

[View in documentation](modular_diffllama.py_docs.md)

### `modeling_mistral`

Occurrences: 1

Context: ...y_rotary_pos_emb,     repeat_kv, ) from ..mistral.modeling_mistral import MistralMLP from .configuration_diffllama i...

[View in documentation](modular_diffllama.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...orward, flash_attn_supports_top_left_mask from ...modeling_utils import PreTrainedModel from ...utils import loggi...

[View in documentation](modular_diffllama.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...  _supports_attention_backend = False      @torch.no_grad()     def _init_weights(self, module):         Pr...

[View in documentation](modular_diffllama.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = getattr(config, "head_dim...

[View in documentation](modular_diffllama.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modular_diffllama.py_docs.md)

### `num_key_value_groups`

Occurrences: 5

Context: ...e_heads = config.num_key_value_heads         self.num_key_value_groups = self.num_heads // self.num_key_value_heads     ...

[View in documentation](modular_diffllama.py_docs.md)

### `num_key_value_heads`

Occurrences: 11

Context: ... self.hidden_size // self.num_heads)         self.num_key_value_heads = config.num_key_value_heads         self.num_key...

[View in documentation](modular_diffllama.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modular_diffllama.py_docs.md)

### `past_key_values`

Occurrences: 10

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         use_cache: bool ...

[View in documentation](modular_diffllama.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_diffllama.py_docs.md)

### `position_ids`

Occurrences: 7

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_diffllama.py_docs.md)

### `q_len`

Occurrences: 18

Context: ...bsz, target_len, _ = hidden_states.size()         q_len = target_len          query_states = self.q_proj(...

[View in documentation](modular_diffllama.py_docs.md)

### `q_proj`

Occurrences: 5

Context: ...dings         self.is_causal = True          self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modular_diffllama.py_docs.md)

### `q_seqlen`

Occurrences: 2

Context: ...         # Beware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) p...

[View in documentation](modular_diffllama.py_docs.md)

### `query_states`

Occurrences: 36

Context: ...states.size()         q_len = target_len          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modular_diffllama.py_docs.md)

### `repeat_kv`

Occurrences: 5

Context: ...amaRotaryEmbedding,     apply_rotary_pos_emb,     repeat_kv, ) from ..mistral.modeling_mistral import Mistral...

[View in documentation](modular_diffllama.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...upnorm = nn.RMSNorm(2 * self.head_dim, eps=config.rms_norm_eps, elementwise_affine=False)      def forward(     ...

[View in documentation](modular_diffllama.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 2

Context: ...fLlama attention module using torch.nn.functional.scaled_dot_product_attention. This module inherits from     `DiffLlamaAttentio...

[View in documentation](modular_diffllama.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...super().__init__(config, layer_idx)          self.self_attn = DIFFLLAMA_ATTENTION_CLASSES[config._attn_implem...

[View in documentation](modular_diffllama.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...he input to have the shape         # batch_size x seq_length x head_dim x hidden_dim         # therefore we ju...

[View in documentation](modular_diffllama.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ... Flash Attention requires the layout [batch_size, sequence_length, num_heads, head_dim]. We would need to refactor ...

[View in documentation](modular_diffllama.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...ds,             dropout=dropout_rate,             sliding_window=getattr(self, "sliding_window", None),           ...

[View in documentation](modular_diffllama.py_docs.md)

### `target_dtype`

Occurrences: 7

Context: ...  if torch.is_autocast_enabled():                 target_dtype = (                     torch.get_autocast_dtype(...

[View in documentation](modular_diffllama.py_docs.md)

### `target_len`

Occurrences: 2

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, target_len, _ = hidden_states.size()         q_len = target_...

[View in documentation](modular_diffllama.py_docs.md)

### `torch`

Occurrences: 71

Context: .... import math from typing import Optional  import torch from torch import nn  from ... import initializat...

[View in documentation](modular_diffllama.py_docs.md)

### `typing`

Occurrences: 1

Context: ...# limitations under the License. import math from typing import Optional  import torch from torch import n...

[View in documentation](modular_diffllama.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ... past_key_values: Optional[Cache] = None,         use_cache: bool = False,         cache_position: Optional[t...

[View in documentation](modular_diffllama.py_docs.md)

### `use_top_left_mask`

Occurrences: 2

Context: ...etattr(self, "sliding_window", None),             use_top_left_mask=self._flash_attn_uses_top_left_mask,             ...

[View in documentation](modular_diffllama.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modular_diffllama.py_docs.md)

### `value_states`

Occurrences: 36

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          query_state...

[View in documentation](modular_diffllama.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modular_diffllama.py_docs.md)

