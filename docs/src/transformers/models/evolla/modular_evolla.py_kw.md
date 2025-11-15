# Keywords: modular_evolla.py

**File**: `src/transformers/models/evolla/modular_evolla.py`
**Keywords extracted**: 267

---

## Keyword Index

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...causal_mask from ...modeling_outputs import (     BaseModelOutputWithPast,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modular_evolla.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 3

Context: ...outputs import (     BaseModelOutputWithPast,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithPast,     ModelOutput, ) f...

[View in documentation](modular_evolla.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...initialization as init from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modular_evolla.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...ization as init from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modular_evolla.py_docs.md)

### `EsmAttention`

Occurrences: 2

Context: ...model_inputs from ..esm.modeling_esm import (     EsmAttention,     EsmEmbeddings,     EsmEncoder,     EsmInterm...

[View in documentation](modular_evolla.py_docs.md)

### `EsmEmbeddings`

Occurrences: 3

Context: .....esm.modeling_esm import (     EsmAttention,     EsmEmbeddings,     EsmEncoder,     EsmIntermediate,     EsmLaye...

[View in documentation](modular_evolla.py_docs.md)

### `EsmEncoder`

Occurrences: 2

Context: ...import (     EsmAttention,     EsmEmbeddings,     EsmEncoder,     EsmIntermediate,     EsmLayer,     EsmOutput...

[View in documentation](modular_evolla.py_docs.md)

### `EsmIntermediate`

Occurrences: 2

Context: ...Attention,     EsmEmbeddings,     EsmEncoder,     EsmIntermediate,     EsmLayer,     EsmOutput,     EsmPooler,     ...

[View in documentation](modular_evolla.py_docs.md)

### `EsmLayer`

Occurrences: 2

Context: ...eddings,     EsmEncoder,     EsmIntermediate,     EsmLayer,     EsmOutput,     EsmPooler,     EsmSelfAttenti...

[View in documentation](modular_evolla.py_docs.md)

### `EsmOutput`

Occurrences: 2

Context: ...smEncoder,     EsmIntermediate,     EsmLayer,     EsmOutput,     EsmPooler,     EsmSelfAttention,     EsmSelf...

[View in documentation](modular_evolla.py_docs.md)

### `EsmPooler`

Occurrences: 2

Context: ...EsmIntermediate,     EsmLayer,     EsmOutput,     EsmPooler,     EsmSelfAttention,     EsmSelfOutput, ) from ...

[View in documentation](modular_evolla.py_docs.md)

### `EsmSelfAttention`

Occurrences: 2

Context: ...,     EsmLayer,     EsmOutput,     EsmPooler,     EsmSelfAttention,     EsmSelfOutput, ) from ..llama.modeling_llama...

[View in documentation](modular_evolla.py_docs.md)

### `EsmSelfOutput`

Occurrences: 2

Context: ...mOutput,     EsmPooler,     EsmSelfAttention,     EsmSelfOutput, ) from ..llama.modeling_llama import (     Llama...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaAttention`

Occurrences: 1

Context: ...ass   class EvollaMLP(LlamaMLP):     pass   class EvollaAttention(LlamaAttention):     pass   class EvollaDecoderLa...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaConfig`

Occurrences: 5

Context: ...aryEmbedding, ) from .configuration_evolla import EvollaConfig, SaProtConfig   logger = logging.get_logger(__nam...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaDecoderLayer`

Occurrences: 3

Context: ...EvollaAttention(LlamaAttention):     pass   class EvollaDecoderLayer(LlamaDecoderLayer):     def __init__(self, config...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaFeedForward`

Occurrences: 3

Context: ...(1), -1)          return self.to_out(out)   class EvollaFeedForward(nn.Module):     def __init__(self, dim, mult=4): ...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaForProteinText2Text`

Occurrences: 4

Context: ...y_values,         )         return output   class EvollaForProteinText2Text(EvollaPreTrainedModel, GenerationMixin):     def ...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaMLP`

Occurrences: 1

Context: ...Embedding(LlamaRotaryEmbedding):     pass   class EvollaMLP(LlamaMLP):     pass   class EvollaAttention(Llama...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaModel`

Occurrences: 3

Context: ...ormal_(module.latents, mean=0.0, std=std)   class EvollaModel(EvollaPreTrainedModel):     def __init__(self, co...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaPreTrainedModel`

Occurrences: 4

Context: ...          )          return hidden_states   class EvollaPreTrainedModel(LlamaPreTrainedModel):     _supports_flash_attn =...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import EvollaProcessor, EvollaForProteinText2Text         >>> model = Ev...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaProteinEncoder`

Occurrences: 2

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class EvollaProteinEncoder(nn.Module):     def __init__(self, config: Evolla...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaProteinEncoderModelOutput`

Occurrences: 2

Context: ...ormed_feature)   @dataclass @auto_docstring class EvollaProteinEncoderModelOutput(ModelOutput):     sequence_compressor_output: Opt...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaRMSNorm`

Occurrences: 3

Context: ...f.value_msa = None          self.attention_norm = EvollaRMSNorm(self.hidden_size)          self.dropout = nn.Drop...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaRotaryEmbedding`

Occurrences: 2

Context: ...ass EvollaRMSNorm(LlamaRMSNorm):     pass   class EvollaRotaryEmbedding(LlamaRotaryEmbedding):     pass   class EvollaMLP...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtAttention`

Occurrences: 1

Context: ...SaProtSelfOutput(EsmSelfOutput):     pass   class EvollaSaProtAttention(EsmAttention):     pass   class EvollaSaProtInter...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class EvollaSaProtEmbeddings(EsmEmbeddings):     def __init__(self, config):  ...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtEncoder`

Occurrences: 2

Context: ...ass EvollaSaProtLayer(EsmLayer):     pass   class EvollaSaProtEncoder(EsmEncoder):     pass   class EvollaSaProtPooler(...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtIntermediate`

Occurrences: 1

Context: ...laSaProtAttention(EsmAttention):     pass   class EvollaSaProtIntermediate(EsmIntermediate):     pass   class EvollaSaProtOu...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtLayer`

Occurrences: 3

Context: ...s EvollaSaProtOutput(EsmOutput):     pass   class EvollaSaProtLayer(EsmLayer):     pass   class EvollaSaProtEncoder(E...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtOutput`

Occurrences: 1

Context: ...otIntermediate(EsmIntermediate):     pass   class EvollaSaProtOutput(EsmOutput):     pass   class EvollaSaProtLayer(Es...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtPooler`

Occurrences: 1

Context: ...EvollaSaProtEncoder(EsmEncoder):     pass   class EvollaSaProtPooler(EsmPooler):     pass   @auto_docstring class Evol...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtPreTrainedModel`

Occurrences: 2

Context: ...oler(EsmPooler):     pass   @auto_docstring class EvollaSaProtPreTrainedModel(PreTrainedModel):     config: SaProtConfig     _n...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtProteinEncoder`

Occurrences: 2

Context: ..._name="crossattention"),         ],     }   class EvollaSaProtProteinEncoder(EvollaSaProtPreTrainedModel):     def __init__(se...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtRotaryEmbedding`

Occurrences: 2

Context: ...rn (x * cos) + (rotate_half_esm(x) * sin)   class EvollaSaProtRotaryEmbedding(nn.Module):     """     Rotary position embedding...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtSelfAttention`

Occurrences: 3

Context: ..._sin_cached).to(dtype=k.dtype),         )   class EvollaSaProtSelfAttention(EsmSelfAttention):     def __init__(self, config,...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSaProtSelfOutput`

Occurrences: 1

Context: ...elf.is_decoder and not is_cross_attention   class EvollaSaProtSelfOutput(EsmSelfOutput):     pass   class EvollaSaProtAtte...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSequenceAlignerCrossAttention`

Occurrences: 4

Context: ...otein_output.last_hidden_state,         )   class EvollaSequenceAlignerCrossAttention(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSequenceCompressorAttention`

Occurrences: 2

Context: ...coder_outputs.cross_attentions,         )   class EvollaSequenceCompressorAttention(nn.Module):     def __init__(self, dim, dim_head=...

[View in documentation](modular_evolla.py_docs.md)

### `EvollaSequenceCompressorResampler`

Occurrences: 6

Context: ...(self.activation(self.fc1(self.norm(x))))   class EvollaSequenceCompressorResampler(nn.Module):     def __init__(self, config: Evolla...

[View in documentation](modular_evolla.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...):     sequence_compressor_output: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.Flo...

[View in documentation](modular_evolla.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modular_evolla.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tional Learning Lab (Fajie Yuan Lab) team and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_evolla.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ... = dim_head * heads          self.norm_media = nn.LayerNorm(dim)         self.norm_latents = nn.LayerNorm(dim...

[View in documentation](modular_evolla.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...utput, ) from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaMLP,     LlamaPr...

[View in documentation](modular_evolla.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 2

Context: ...a.modeling_llama import (     LlamaAttention,     LlamaDecoderLayer,     LlamaMLP,     LlamaPreTrainedModel,     Llam...

[View in documentation](modular_evolla.py_docs.md)

### `LlamaPreTrainedModel`

Occurrences: 2

Context: ...tention,     LlamaDecoderLayer,     LlamaMLP,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding, ) fr...

[View in documentation](modular_evolla.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...,     LlamaPreTrainedModel,     LlamaRMSNorm,     LlamaRotaryEmbedding, ) from .configuration_evolla import EvollaConfig...

[View in documentation](modular_evolla.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...turn_tuple     def forward(self, input_ids: torch.LongTensor, attention_mask: torch.FloatTensor, **kwargs):   ...

[View in documentation](modular_evolla.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...dCrossAttentions,     CausalLMOutputWithPast,     ModelOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modular_evolla.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...im), requires_grad=True)         self.layers = nn.ModuleList([])         for _ in range(config.resampler_depth...

[View in documentation](modular_evolla.py_docs.md)

### `Optional`

Occurrences: 43

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modular_evolla.py_docs.md)

### `OutputRecorder`

Occurrences: 3

Context: ...uple,     logging, ) from ...utils.generic import OutputRecorder, check_model_inputs from ..esm.modeling_esm impor...

[View in documentation](modular_evolla.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...     ModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (     auto_docstring,     ca...

[View in documentation](modular_evolla.py_docs.md)

### `RoFormer`

Occurrences: 1

Context: ...Rotary position embeddings based on those in     [RoFormer](https://huggingface.co/docs/transformers/model_d...

[View in documentation](modular_evolla.py_docs.md)

### `SaProtConfig`

Occurrences: 3

Context: ...) from .configuration_evolla import EvollaConfig, SaProtConfig   logger = logging.get_logger(__name__)   class E...

[View in documentation](modular_evolla.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modular_evolla.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...ss EvollaSaProtEmbeddings(EsmEmbeddings):     def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_evolla.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ssAttention",     ]      @torch.no_grad()     def _init_weights(self, module):         std = self.config.initiali...

[View in documentation](modular_evolla.py_docs.md)

### `_update_cos_sin_tables`

Occurrences: 2

Context: ...d = None         self._sin_cached = None      def _update_cos_sin_tables(self, x, seq_dimension=2):         seq_len = x.sh...

[View in documentation](modular_evolla.py_docs.md)

### `aa_seq`

Occurrences: 1

Context: ...         >>> protein_information = {             "aa_seq": "your amino acid sequence",             "foldse...

[View in documentation](modular_evolla.py_docs.md)

### `aligner_attention_probs_dropout_prob`

Occurrences: 1

Context: ...ze          attention_probs_dropout_prob = config.aligner_attention_probs_dropout_prob         enable_bias = config.aligner_enable_bias ...

[View in documentation](modular_evolla.py_docs.md)

### `aligner_enable_bias`

Occurrences: 1

Context: ...n_probs_dropout_prob         enable_bias = config.aligner_enable_bias         ffn_mult = config.aligner_ffn_mult       ...

[View in documentation](modular_evolla.py_docs.md)

### `aligner_ffn_mult`

Occurrences: 1

Context: ...fig.aligner_enable_bias         ffn_mult = config.aligner_ffn_mult          self.query = nn.Linear(self.hidden_size,...

[View in documentation](modular_evolla.py_docs.md)

### `aligner_num_add_layers`

Occurrences: 1

Context: ...idx + 1) % max(config.num_hidden_layers // config.aligner_num_add_layers, 1) == 0:             self.adapter = EvollaSequen...

[View in documentation](modular_evolla.py_docs.md)

### `all_head_size`

Occurrences: 13

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modular_evolla.py_docs.md)

### `apply_rotary_pos_emb_esm`

Occurrences: 3

Context: ...-1)     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb_esm(x, cos, sin):     cos = cos[:, :, : x.shape[-2], ...

[View in documentation](modular_evolla.py_docs.md)

### `attention_head_size`

Occurrences: 8

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modular_evolla.py_docs.md)

### `attention_mask`

Occurrences: 29

Context: ...       input_ids: Optional[torch.Tensor],         attention_mask: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modular_evolla.py_docs.md)

### `attention_norm`

Occurrences: 3

Context: ...e             self.value_msa = None          self.attention_norm = EvollaRMSNorm(self.hidden_size)          self.d...

[View in documentation](modular_evolla.py_docs.md)

### `attention_probs`

Occurrences: 3

Context: ...# [bs, numheads, querylength, keylength]          attention_probs = nn.Softmax(dim=-1)(attention_scores)          #...

[View in documentation](modular_evolla.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 3

Context: ...elf.all_head_size)          self.dropout = config.attention_probs_dropout_prob          self.rotary_embeddings = None         se...

[View in documentation](modular_evolla.py_docs.md)

### `attention_probs_dropped`

Occurrences: 1

Context: ...= nn.Softmax(dim=-1)(attention_scores)          # attention_probs_dropped = self.dropout(attention_probs)          context_...

[View in documentation](modular_evolla.py_docs.md)

### `attention_scores`

Occurrences: 2

Context: ...pdim=True).detach()  # To stabilize score         attention_scores = attn_weights.masked_fill(             (1 - atte...

[View in documentation](modular_evolla.py_docs.md)

### `attn_weights`

Occurrences: 6

Context: ...e the scaled dot-product attention scores         attn_weights = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modular_evolla.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...import PreTrainedModel from ...utils import (     auto_docstring,     can_return_tuple,     logging, ) from ...uti...

[View in documentation](modular_evolla.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...l.generate(**inputs)          >>> print(processor.batch_decode(outputs, skip_special_tokens=True))         ```""...

[View in documentation](modular_evolla.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...]:         input_shape = input_ids.size()         batch_size, seq_length = input_shape          device = input...

[View in documentation](modular_evolla.py_docs.md)

### `cache_position`

Occurrences: 11

Context: ...       use_cache: Optional[bool] = False,         cache_position: Optional[torch.LongTensor] = None,         prote...

[View in documentation](modular_evolla.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modular_evolla.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...el from ...utils import (     auto_docstring,     can_return_tuple,     logging, ) from ...utils.generic import Outp...

[View in documentation](modular_evolla.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...ape[0], device=protein_input_ids.device)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_evolla.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...g, ) from ...utils.generic import OutputRecorder, check_model_inputs from ..esm.modeling_esm import (     EsmAttention...

[View in documentation](modular_evolla.py_docs.md)

### `configuration_evolla`

Occurrences: 1

Context: ...  LlamaRMSNorm,     LlamaRotaryEmbedding, ) from .configuration_evolla import EvollaConfig, SaProtConfig   logger = logg...

[View in documentation](modular_evolla.py_docs.md)

### `context_layer`

Occurrences: 9

Context: ..._dropped = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)  # [...

[View in documentation](modular_evolla.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_outputs impo...

[View in documentation](modular_evolla.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_evolla.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ..._ffw = nn.Parameter(torch.tensor([0.0]))      def cross_attention(         self,         query_states,         prot...

[View in documentation](modular_evolla.py_docs.md)

### `cross_attentions`

Occurrences: 3

Context: ...tion, index=1, layer_name="attention")],         "cross_attentions": [             OutputRecorder(EvollaSaProtSelfAt...

[View in documentation](modular_evolla.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions under the License.  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modular_evolla.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_evolla.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers:             hidden_states = decod...

[View in documentation](modular_evolla.py_docs.md)

### `dim_head`

Occurrences: 6

Context: ...Attention(nn.Module):     def __init__(self, dim, dim_head=64, heads=8):         super().__init__()         ...

[View in documentation](modular_evolla.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ... self.vocab_size = config.vocab_size         self.embed_tokens = nn.Embedding(self.vocab_size, config.hidden_siz...

[View in documentation](modular_evolla.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modular_evolla.py_docs.md)

### `enable_bias`

Occurrences: 2

Context: ...nfig.aligner_attention_probs_dropout_prob         enable_bias = config.aligner_enable_bias         ffn_mult = c...

[View in documentation](modular_evolla.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...attention_mask=attention_mask,         )          encoder_outputs = self.encoder(inputs_embeds, attention_mask=atte...

[View in documentation](modular_evolla.py_docs.md)

### `ffn_mult`

Occurrences: 2

Context: ... enable_bias = config.aligner_enable_bias         ffn_mult = config.aligner_ffn_mult          self.query = n...

[View in documentation](modular_evolla.py_docs.md)

### `forward`

Occurrences: 10

Context: ...eturn self._cos_cached, self._sin_cached      def forward(self, q: torch.Tensor, k: torch.Tensor) -> tuple[...

[View in documentation](modular_evolla.py_docs.md)

### `from`

Occurrences: 16

Context: ...permissions and # limitations under the License.  from dataclasses import dataclass from typing import O...

[View in documentation](modular_evolla.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ext         >>> model = EvollaForProteinText2Text.from_pretrained("westlake/Evolla-10B-hf")         >>> processor =...

[View in documentation](modular_evolla.py_docs.md)

### `gate_attention`

Occurrences: 3

Context: ...dForward(self.hidden_size, ffn_mult)         self.gate_attention = nn.Parameter(torch.tensor([0.0]))         self....

[View in documentation](modular_evolla.py_docs.md)

### `gate_ffw`

Occurrences: 3

Context: ... = nn.Parameter(torch.tensor([0.0]))         self.gate_ffw = nn.Parameter(torch.tensor([0.0]))      def cros...

[View in documentation](modular_evolla.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...lf.encoder = EvollaSaProtEncoder(config)      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modular_evolla.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort EvollaConfig, SaProtConfig   logger = logging.get_logger(__name__)   class EvollaSaProtEmbeddings(EsmEmbed...

[View in documentation](modular_evolla.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_evolla.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.gradient_checkpointing = getattr(config, "gradient_checkpointing", False...

[View in documentation](modular_evolla.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ...)         self.config = config          if config.hidden_size % config.num_attention_heads != 0 and not hasattr...

[View in documentation](modular_evolla.py_docs.md)

### `hidden_states`

Occurrences: 48

Context: ...kend = True      _can_record_outputs = {         "hidden_states": EvollaSaProtLayer,         "attentions": [Outpu...

[View in documentation](modular_evolla.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...cache_utils import Cache, Dynamic...

[View in documentation](modular_evolla.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.initializer_range         PreTrainedModel._init_weights(self, modul...

[View in documentation](modular_evolla.py_docs.md)

### `inner_dim`

Occurrences: 7

Context: ...dim_head**-0.5         self.heads = heads         inner_dim = dim_head * heads          self.norm_media = nn....

[View in documentation](modular_evolla.py_docs.md)

### `input_embeds`

Occurrences: 2

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_evolla.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...l_inputs()     def forward(         self,         input_ids: Optional[torch.Tensor],         attention_mask: ...

[View in documentation](modular_evolla.py_docs.md)

### `input_key`

Occurrences: 1

Context: ...    # Apply linear transformation to input_query, input_key, and input_value         query_layer = self.query...

[View in documentation](modular_evolla.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...ual = hidden_states          hidden_states = self.input_layernorm(hidden_states)          # Self Attention         ...

[View in documentation](modular_evolla.py_docs.md)

### `input_query`

Occurrences: 2

Context: ...variable         # Apply linear transformation to input_query, input_key, and input_value         query_layer =...

[View in documentation](modular_evolla.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...odelOutputWithPoolingAndCrossAttentions]:         input_shape = input_ids.size()         batch_size, seq_length...

[View in documentation](modular_evolla.py_docs.md)

### `input_value`

Occurrences: 1

Context: ...ear transformation to input_query, input_key, and input_value         query_layer = self.query(query_layer)  # ...

[View in documentation](modular_evolla.py_docs.md)

### `inputs_embeds`

Occurrences: 15

Context: ...(batch_size, seq_length)), device=device)         inputs_embeds = self.embeddings(input_ids=input_ids, attention_...

[View in documentation](modular_evolla.py_docs.md)

### `inv_freq`

Occurrences: 6

Context: ... depend on their relative positions.     """      inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modular_evolla.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...layer_idx         self.scaling = 1.0         self.is_causal = self.is_decoder and not is_cross_attention   cl...

[View in documentation](modular_evolla.py_docs.md)

### `is_cross_attention`

Occurrences: 2

Context: ...ig, position_embedding_type=None, layer_idx=None, is_cross_attention=False):         nn.Module.__init__(self)         ...

[View in documentation](modular_evolla.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...dding(dim=self.attention_head_size)          self.is_decoder = config.is_decoder         self.layer_idx = laye...

[View in documentation](modular_evolla.py_docs.md)

### `key_layer`

Occurrences: 9

Context: ... None             value_layer_msa = None          key_layer = [key_layer_protein, key_layer_structure, key_la...

[View in documentation](modular_evolla.py_docs.md)

### `key_layer_msa`

Occurrences: 3

Context: ...msa_key_value_states.to(query_states)             key_layer_msa = self.key_msa(msa_key_value_states)  # [bs, keyl...

[View in documentation](modular_evolla.py_docs.md)

### `key_layer_protein`

Occurrences: 3

Context: ...ein_key_value_states.to(query_states)             key_layer_protein = self.key_protein(protein_key_value_states)  # [...

[View in documentation](modular_evolla.py_docs.md)

### `key_layer_structure`

Occurrences: 3

Context: ...ure_key_value_states.to(query_states)             key_layer_structure = self.key_structure(structure_key_value_states) ...

[View in documentation](modular_evolla.py_docs.md)

### `key_msa`

Occurrences: 4

Context: ... if msa_encoder_dim is not None:             self.key_msa = nn.Linear(msa_encoder_dim, self.all_head_size) ...

[View in documentation](modular_evolla.py_docs.md)

### `key_protein`

Occurrences: 4

Context: ...protein_encoder_dim is not None:             self.key_protein = nn.Linear(protein_encoder_dim, self.all_head_si...

[View in documentation](modular_evolla.py_docs.md)

### `key_structure`

Occurrences: 4

Context: ...ructure_encoder_dim is not None:             self.key_structure = nn.Linear(structure_encoder_dim, self.all_head_...

[View in documentation](modular_evolla.py_docs.md)

### `key_value_states`

Occurrences: 2

Context: ...):         """         query_states: text         key_value_states: protein         query_states: [bs, query_seq_len...

[View in documentation](modular_evolla.py_docs.md)

### `kv_attn_mask`

Occurrences: 8

Context: ...     query_attn_mask: [bs, query_seq_len]         kv_attn_mask: [bs, kv_seq_len]         """          # Concaten...

[View in documentation](modular_evolla.py_docs.md)

### `kv_input`

Occurrences: 2

Context: ...elf.heads          q = self.to_q(latents)         kv_input = torch.cat((x, latents), dim=-2)         k, v = ...

[View in documentation](modular_evolla.py_docs.md)

### `kv_seq_len`

Occurrences: 2

Context: ...uery_seq_len, dim]         key_value_states: [bs, kv_seq_len, dim]         query_attn_mask: [bs, query_seq_len...

[View in documentation](modular_evolla.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...lOutputWithPoolingAndCrossAttentions(             last_hidden_state=sequence_output,             hidden_states=encode...

[View in documentation](modular_evolla.py_docs.md)

### `latent_mask`

Occurrences: 2

Context: ... _ = mask.shape  # bs, max_protein_length         latent_mask = torch.ones(bs, self.num_latents).to(mask.device...

[View in documentation](modular_evolla.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...nit__(self, config, position_embedding_type=None, layer_idx=None, is_cross_attention=False):         nn.Modul...

[View in documentation](modular_evolla.py_docs.md)

### `layer_name`

Occurrences: 2

Context: ...utputRecorder(EvollaSaProtSelfAttention, index=1, layer_name="attention")],         "cross_attentions": [     ...

[View in documentation](modular_evolla.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ... self.vocab_size = config.vocab_size         self.lm_head = nn.Linear(config.hidden_size, self.vocab_size, ...

[View in documentation](modular_evolla.py_docs.md)

### `lm_outputs`

Occurrences: 2

Context: ...s, vocab_size=self.vocab_size, **kwargs)          lm_outputs = CausalLMOutputWithPast(             loss=loss, ...

[View in documentation](modular_evolla.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modular_evolla.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.voc...

[View in documentation](modular_evolla.py_docs.md)

### `mask_exp`

Occurrences: 2

Context: ...ate a tensor of ones with shape (nh, skd)         mask_exp = mask[:, None, None, :]         ones_exp = ones[...

[View in documentation](modular_evolla.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...    mask = mask_exp * ones_exp          sim = sim.masked_fill((1 - mask).bool(), -1e4)         attn = sim.softm...

[View in documentation](modular_evolla.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modular_evolla.py_docs.md)

### `max_protein_length`

Occurrences: 3

Context: ...         2, dim=-1         )  # each: batch_size, max_protein_length+num_latents, dim_head*num_heads          q = q.vi...

[View in documentation](modular_evolla.py_docs.md)

### `messages_list`

Occurrences: 1

Context: ...nputs = processor(proteins=[protein_information], messages_list=[message], return_tensors="pt", padding="longest"...

[View in documentation](modular_evolla.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...oFormer](https://huggingface.co/docs/transformers/model_doc/roformer). Query and keys are transformed by rota...

[View in documentation](modular_evolla.py_docs.md)

### `modeling_esm`

Occurrences: 1

Context: ...ort OutputRecorder, check_model_inputs from ..esm.modeling_esm import (     EsmAttention,     EsmEmbeddings,    ...

[View in documentation](modular_evolla.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...mSelfAttention,     EsmSelfOutput, ) from ..llama.modeling_llama import (     LlamaAttention,     LlamaDecoderLaye...

[View in documentation](modular_evolla.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_outputs import (     BaseModelOutputWithPast,     BaseMod...

[View in documentation](modular_evolla.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ausalLMOutputWithPast,     ModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modular_evolla.py_docs.md)

### `msa_batch_mask`

Occurrences: 9

Context: ...=None,         structure_batch_mask=None,         msa_batch_mask=None,         past_key_values=None,     ):       ...

[View in documentation](modular_evolla.py_docs.md)

### `msa_encoder_dim`

Occurrences: 4

Context: ...ucture_encoder_dim: Optional[int] = None,         msa_encoder_dim: Optional[int] = None,     ):         super().__i...

[View in documentation](modular_evolla.py_docs.md)

### `msa_feat_dim`

Occurrences: 1

Context: ... Should be of shape `(batch_size, msa_seq_length, msa_feat_dim)` and type `torch.FloatTensor`. Dummy input for n...

[View in documentation](modular_evolla.py_docs.md)

### `msa_feats`

Occurrences: 4

Context: ...eats: Optional[torch.FloatTensor] = None,         msa_feats: Optional[torch.FloatTensor] = None,         stru...

[View in documentation](modular_evolla.py_docs.md)

### `msa_key_value_states`

Occurrences: 6

Context: ...ates,         structure_key_value_states,         msa_key_value_states,         query_attn_mask,         protein_kv_attn...

[View in documentation](modular_evolla.py_docs.md)

### `msa_kv_attn_mask`

Occurrences: 9

Context: ...ttn_mask,         structure_kv_attn_mask,         msa_kv_attn_mask,     ):         """         query_states: text   ...

[View in documentation](modular_evolla.py_docs.md)

### `msa_kv_seq_len`

Occurrences: 3

Context: ...    if msa_kv_states is not None:             bs, msa_kv_seq_len, dim = msa_kv_states.shape             if msa_kv_...

[View in documentation](modular_evolla.py_docs.md)

### `msa_kv_states`

Occurrences: 10

Context: ...n_kv_states,         structure_kv_states,         msa_kv_states,         query_attn_mask,         protein_kv_attn...

[View in documentation](modular_evolla.py_docs.md)

### `msa_seq_length`

Occurrences: 1

Context: ...-based features. Should be of shape `(batch_size, msa_seq_length, msa_feat_dim)` and type `torch.FloatTensor`. Dum...

[View in documentation](modular_evolla.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modular_evolla.py_docs.md)

### `new_key_layer_shape`

Occurrences: 2

Context: ...w_query_layer_shape).permute(0, 2, 1, 3)          new_key_layer_shape = key_layer.size()[:-1] + (             self.num_...

[View in documentation](modular_evolla.py_docs.md)

### `new_query_layer_shape`

Occurrences: 2

Context: ...ue_layer = torch.cat(value_layer, dim=1)          new_query_layer_shape = query_layer.size()[:-1] + (             self.nu...

[View in documentation](modular_evolla.py_docs.md)

### `new_value_layer_shape`

Occurrences: 2

Context: ...new_key_layer_shape).permute(0, 2, 1, 3)          new_value_layer_shape = value_layer.size()[:-1] + (             self.nu...

[View in documentation](modular_evolla.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...SequenceAlignerCrossAttention",     ]      @torch.no_grad()     def _init_weights(self, module):         st...

[View in documentation](modular_evolla.py_docs.md)

### `norm_latents`

Occurrences: 2

Context: ... self.norm_media = nn.LayerNorm(dim)         self.norm_latents = nn.LayerNorm(dim)          self.to_q = nn.Linea...

[View in documentation](modular_evolla.py_docs.md)

### `norm_media`

Occurrences: 2

Context: ...       inner_dim = dim_head * heads          self.norm_media = nn.LayerNorm(dim)         self.norm_latents = n...

[View in documentation](modular_evolla.py_docs.md)

### `num_attention_heads`

Occurrences: 14

Context: ... = config          if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modular_evolla.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...ch_size, max_protein_length+num_latents, dim_head*num_heads          q = q.view(q.size(0), q.size(1), h, -1)....

[View in documentation](modular_evolla.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...ayer_idx)         if (layer_idx + 1) % max(config.num_hidden_layers // config.aligner_num_add_layers, 1) == 0:       ...

[View in documentation](modular_evolla.py_docs.md)

### `num_latents`

Occurrences: 6

Context: ...        )  # each: batch_size, max_protein_length+num_latents, dim_head*num_heads          q = q.view(q.size(0)...

[View in documentation](modular_evolla.py_docs.md)

### `ones_exp`

Occurrences: 2

Context: ...        mask_exp = mask[:, None, None, :]         ones_exp = ones[None, :, :, None]         mask = mask_exp ...

[View in documentation](modular_evolla.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...opout(attention_probs_dropout_prob)          self.out_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modular_evolla.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modular_evolla.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modular_evolla.py_docs.md)

### `past_key_values`

Occurrences: 17

Context: ...h_mask=None,         msa_batch_mask=None,         past_key_values=None,     ):         if protein_kv_states is not ...

[View in documentation](modular_evolla.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_evolla.py_docs.md)

### `position_embedding_type`

Occurrences: 5

Context: ...EsmSelfAttention):     def __init__(self, config, position_embedding_type=None, layer_idx=None, is_cross_attention=False): ...

[View in documentation](modular_evolla.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_evolla.py_docs.md)

### `position_ids`

Occurrences: 12

Context: ...    super().__init__(config)         # remove the position_ids in EsmEmbeddings         self.position_ids = None...

[View in documentation](modular_evolla.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.post_attention_layernorm(hidden_states)         hidden_states = self.mlp(h...

[View in documentation](modular_evolla.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...EvollaRotaryEmbedding(config=config)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modular_evolla.py_docs.md)

### `protein_attention_mask`

Occurrences: 8

Context: ...t_ids: Optional[torch.LongTensor] = None,         protein_attention_mask: Optional[torch.Tensor] = None,         structure...

[View in documentation](modular_evolla.py_docs.md)

### `protein_batch_mask`

Occurrences: 12

Context: ...mask=None,         msa_kv_attn_mask=None,         protein_batch_mask=None,         structure_batch_mask=None,         ...

[View in documentation](modular_evolla.py_docs.md)

### `protein_embeds`

Occurrences: 2

Context: ...input_ids, attention_mask=attention_mask)         protein_embeds = protein_output.last_hidden_state         sequen...

[View in documentation](modular_evolla.py_docs.md)

### `protein_encoder`

Occurrences: 2

Context: ...onfig.hidden_size, self.padding_idx)         self.protein_encoder = EvollaProteinEncoder(config=config)         sel...

[View in documentation](modular_evolla.py_docs.md)

### `protein_encoder_config`

Occurrences: 2

Context: ...er().__init__()         protein_repr_dim = config.protein_encoder_config.hidden_size         self.num_latents = config.res...

[View in documentation](modular_evolla.py_docs.md)

### `protein_encoder_dim`

Occurrences: 5

Context: ...f __init__(         self,         config,         protein_encoder_dim: Optional[int] = None,         structure_encoder_...

[View in documentation](modular_evolla.py_docs.md)

### `protein_feats`

Occurrences: 3

Context: ...sition_ids = cache_position.unsqueeze(0)          protein_feats = None         protein_batch_mask = None         ...

[View in documentation](modular_evolla.py_docs.md)

### `protein_information`

Occurrences: 2

Context: ...pretrained("westlake/Evolla-10B-hf")          >>> protein_information = {             "aa_seq": "your amino acid sequen...

[View in documentation](modular_evolla.py_docs.md)

### `protein_input_ids`

Occurrences: 10

Context: ...ition: Optional[torch.LongTensor] = None,         protein_input_ids: Optional[torch.LongTensor] = None,         prote...

[View in documentation](modular_evolla.py_docs.md)

### `protein_key_value_states`

Occurrences: 6

Context: ...tion(         self,         query_states,         protein_key_value_states,         structure_key_value_states,         msa_...

[View in documentation](modular_evolla.py_docs.md)

### `protein_kv_attn_mask`

Occurrences: 9

Context: ...ey_value_states,         query_attn_mask,         protein_kv_attn_mask,         structure_kv_attn_mask,         msa_kv_a...

[View in documentation](modular_evolla.py_docs.md)

### `protein_kv_seq_len`

Occurrences: 3

Context: ...if protein_kv_states is not None:             bs, protein_kv_seq_len, dim = protein_kv_states.shape             if pro...

[View in documentation](modular_evolla.py_docs.md)

### `protein_kv_states`

Occurrences: 10

Context: ...ward(         self,         query_states,         protein_kv_states,         structure_kv_states,         msa_kv_stat...

[View in documentation](modular_evolla.py_docs.md)

### `protein_output`

Occurrences: 3

Context: ...ntion_mask: torch.FloatTensor, **kwargs):         protein_output = self.model(input_ids=input_ids, attention_mask=...

[View in documentation](modular_evolla.py_docs.md)

### `protein_outputs`

Occurrences: 2

Context: ...d protein_attention_mask is not None:             protein_outputs = self.protein_encoder(                 input_ids...

[View in documentation](modular_evolla.py_docs.md)

### `protein_projector`

Occurrences: 2

Context: ...m = nn.LayerNorm(config.hidden_size)         self.protein_projector = nn.Linear(protein_repr_dim, config.hidden_size)...

[View in documentation](modular_evolla.py_docs.md)

### `protein_repr_dim`

Occurrences: 5

Context: ...EvollaConfig):         super().__init__()         protein_repr_dim = config.protein_encoder_config.hidden_size      ...

[View in documentation](modular_evolla.py_docs.md)

### `protein_seq_length`

Occurrences: 4

Context: ...re-aware tokens. Should be of shape `(batch_size, protein_seq_length)` and type `torch.LongTensor`.         protein_at...

[View in documentation](modular_evolla.py_docs.md)

### `query_attn_mask`

Occurrences: 12

Context: ...lue_states,         msa_key_value_states,         query_attn_mask,         protein_kv_attn_mask,         structure_...

[View in documentation](modular_evolla.py_docs.md)

### `query_layer`

Occurrences: 9

Context: ...tn_mask = torch.cat(kv_attn_mask, dim=1)          query_layer = self.attention_norm(query_states)          # Wa...

[View in documentation](modular_evolla.py_docs.md)

### `query_seq_len`

Occurrences: 3

Context: ..._value_states: protein         query_states: [bs, query_seq_len, dim]         key_value_states: [bs, kv_seq_len, ...

[View in documentation](modular_evolla.py_docs.md)

### `query_states`

Occurrences: 14

Context: ...)      def cross_attention(         self,         query_states,         protein_key_value_states,         struct...

[View in documentation](modular_evolla.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ..."      inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, dim: int):         super...

[View in documentation](modular_evolla.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...(torch.randn(self.num_latents, protein_repr_dim), requires_grad=True)         self.layers = nn.ModuleList([])    ...

[View in documentation](modular_evolla.py_docs.md)

### `resampler_depth`

Occurrences: 1

Context: ...= nn.ModuleList([])         for _ in range(config.resampler_depth):             self.layers.append(                ...

[View in documentation](modular_evolla.py_docs.md)

### `resampler_dim_head`

Occurrences: 1

Context: ...            dim=protein_repr_dim, dim_head=config.resampler_dim_head, heads=config.resampler_heads                    ...

[View in documentation](modular_evolla.py_docs.md)

### `resampler_ff_mult`

Occurrences: 1

Context: ...ollaFeedForward(dim=protein_repr_dim, mult=config.resampler_ff_mult),                     ]                 )        ...

[View in documentation](modular_evolla.py_docs.md)

### `resampler_heads`

Occurrences: 1

Context: ... dim_head=config.resampler_dim_head, heads=config.resampler_heads                         ),                       ...

[View in documentation](modular_evolla.py_docs.md)

### `resampler_num_latents`

Occurrences: 1

Context: ...fig.hidden_size         self.num_latents = config.resampler_num_latents         self.latents = nn.Parameter(torch.randn(s...

[View in documentation](modular_evolla.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...s=[protein_information], messages_list=[message], return_tensors="pt", padding="longest")         >>> outputs = mo...

[View in documentation](modular_evolla.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...rm = EvollaRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.gradient_checkpointing = getattr(co...

[View in documentation](modular_evolla.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...ig, "gradient_checkpointing", False)         self.rotary_emb = EvollaRotaryEmbedding(config=config)         se...

[View in documentation](modular_evolla.py_docs.md)

### `rotary_embeddings`

Occurrences: 2

Context: ...config.attention_probs_dropout_prob          self.rotary_embeddings = None         self.position_embedding_type = pos...

[View in documentation](modular_evolla.py_docs.md)

### `rotate_half_esm`

Occurrences: 2

Context: ...Embeddings         self.position_ids = None   def rotate_half_esm(x):     x1, x2 = x.chunk(2, dim=-1)     return to...

[View in documentation](modular_evolla.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ... # Self Attention         hidden_states, _ = self.self_attn(             hidden_states=hidden_states,        ...

[View in documentation](modular_evolla.py_docs.md)

### `seq_dimension`

Occurrences: 4

Context: ...d = None      def _update_cos_sin_tables(self, x, seq_dimension=2):         seq_len = x.shape[seq_dimension]     ...

[View in documentation](modular_evolla.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...cos_sin_tables(self, x, seq_dimension=2):         seq_len = x.shape[seq_dimension]          # Reset the tab...

[View in documentation](modular_evolla.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...nput_shape = input_ids.size()         batch_size, seq_length = input_shape          device = input_ids.device ...

[View in documentation](modular_evolla.py_docs.md)

### `sequence_compressor_output`

Occurrences: 3

Context: ...EvollaProteinEncoderModelOutput(ModelOutput):     sequence_compressor_output: Optional[torch.FloatTensor] = None     last_hidd...

[View in documentation](modular_evolla.py_docs.md)

### `sequence_compressor_resampler`

Occurrences: 2

Context: ...onfig=config.protein_encoder_config)         self.sequence_compressor_resampler = EvollaSequenceCompressorResampler(config=config...

[View in documentation](modular_evolla.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ... attention_mask=attention_mask, **kwargs)         sequence_output = encoder_outputs[0]          return BaseModelOut...

[View in documentation](modular_evolla.py_docs.md)

### `sequence_repr`

Occurrences: 2

Context: ...embeds = protein_output.last_hidden_state         sequence_repr = self.sequence_compressor_resampler(protein_embe...

[View in documentation](modular_evolla.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modular_evolla.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        >>> print(processor.batch_decode(outputs, skip_special_tokens=True))         ```"""         outputs: BaseModelO...

[View in documentation](modular_evolla.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_evolla.py_docs.md)

### `structure_batch_mask`

Occurrences: 9

Context: ...sk=None,         protein_batch_mask=None,         structure_batch_mask=None,         msa_batch_mask=None,         past_k...

[View in documentation](modular_evolla.py_docs.md)

### `structure_encoder_dim`

Occurrences: 4

Context: ...rotein_encoder_dim: Optional[int] = None,         structure_encoder_dim: Optional[int] = None,         msa_encoder_dim: O...

[View in documentation](modular_evolla.py_docs.md)

### `structure_feat_dim`

Occurrences: 1

Context: ...d be of shape `(batch_size, structure_seq_length, structure_feat_dim)` and type `torch.FloatTensor`. Dummy input for n...

[View in documentation](modular_evolla.py_docs.md)

### `structure_feats`

Occurrences: 4

Context: ...tion_mask: Optional[torch.Tensor] = None,         structure_feats: Optional[torch.FloatTensor] = None,         msa_...

[View in documentation](modular_evolla.py_docs.md)

### `structure_key_value_states`

Occurrences: 6

Context: ...states,         protein_key_value_states,         structure_key_value_states,         msa_key_value_states,         query_attn...

[View in documentation](modular_evolla.py_docs.md)

### `structure_kv_attn_mask`

Occurrences: 9

Context: ..._attn_mask,         protein_kv_attn_mask,         structure_kv_attn_mask,         msa_kv_attn_mask,     ):         """    ...

[View in documentation](modular_evolla.py_docs.md)

### `structure_kv_seq_len`

Occurrences: 3

Context: ... structure_kv_states is not None:             bs, structure_kv_seq_len, dim = structure_kv_states.shape             if s...

[View in documentation](modular_evolla.py_docs.md)

### `structure_kv_states`

Occurrences: 10

Context: ... query_states,         protein_kv_states,         structure_kv_states,         msa_kv_states,         query_attn_mask, ...

[View in documentation](modular_evolla.py_docs.md)

### `structure_seq_length`

Occurrences: 1

Context: ...-based features. Should be of shape `(batch_size, structure_seq_length, structure_feat_dim)` and type `torch.FloatTensor...

[View in documentation](modular_evolla.py_docs.md)

### `to_kv`

Occurrences: 2

Context: ...n.Linear(dim, inner_dim, bias=False)         self.to_kv = nn.Linear(dim, inner_dim * 2, bias=False)      ...

[View in documentation](modular_evolla.py_docs.md)

### `to_out`

Occurrences: 2

Context: ...near(dim, inner_dim * 2, bias=False)         self.to_out = nn.Linear(inner_dim, dim, bias=False)      def ...

[View in documentation](modular_evolla.py_docs.md)

### `to_q`

Occurrences: 2

Context: ...lf.norm_latents = nn.LayerNorm(dim)          self.to_q = nn.Linear(dim, inner_dim, bias=False)         s...

[View in documentation](modular_evolla.py_docs.md)

### `torch`

Occurrences: 98

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modular_evolla.py_docs.md)

### `transformed_feature`

Occurrences: 2

Context: ...         latents = ff(latents) + latents          transformed_feature = self.protein_projector(latents)          return...

[View in documentation](modular_evolla.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ose in     [RoFormer](https://huggingface.co/docs/transformers/model_doc/roformer). Query and keys are transform...

[View in documentation](modular_evolla.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...h.arange(x.shape[seq_dimension], device=x.device).type_as(self.inv_freq)             freqs = torch.outer(t,...

[View in documentation](modular_evolla.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License.  from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_evolla.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_evolla.py_docs.md)

### `value_layer`

Occurrences: 9

Context: ... key_layer = torch.cat(key_layer, dim=1)          value_layer = [value_layer_protein, value_layer_structure, va...

[View in documentation](modular_evolla.py_docs.md)

### `value_layer_msa`

Occurrences: 3

Context: ...value_states)  # [bs, keylength, dim]             value_layer_msa = self.value_msa(msa_key_value_states)  # [bs, ke...

[View in documentation](modular_evolla.py_docs.md)

### `value_layer_protein`

Occurrences: 3

Context: ...value_states)  # [bs, keylength, dim]             value_layer_protein = self.value_protein(protein_key_value_states)  #...

[View in documentation](modular_evolla.py_docs.md)

### `value_layer_structure`

Occurrences: 3

Context: ...value_states)  # [bs, keylength, dim]             value_layer_structure = self.value_structure(structure_key_value_states...

[View in documentation](modular_evolla.py_docs.md)

### `value_msa`

Occurrences: 4

Context: ...encoder_dim, self.all_head_size)             self.value_msa = nn.Linear(msa_encoder_dim, self.all_head_size) ...

[View in documentation](modular_evolla.py_docs.md)

### `value_protein`

Occurrences: 4

Context: ...encoder_dim, self.all_head_size)             self.value_protein = nn.Linear(protein_encoder_dim, self.all_head_si...

[View in documentation](modular_evolla.py_docs.md)

### `value_structure`

Occurrences: 4

Context: ...encoder_dim, self.all_head_size)             self.value_structure = nn.Linear(structure_encoder_dim, self.all_head_...

[View in documentation](modular_evolla.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size         self.embed_tokens = n...

[View in documentation](modular_evolla.py_docs.md)

### `word_embeddings`

Occurrences: 2

Context: ..._embeddings(self):         return self.embeddings.word_embeddings      def set_input_embeddings(self, value):      ...

[View in documentation](modular_evolla.py_docs.md)

