# Keywords: modeling_bark.py

**File**: `src/transformers/models/bark/modeling_bark.py`
**Keywords extracted**: 330

---

## Keyword Index

### `AlternatingCodebooksLogitsProcessor`

Occurrences: 2

Context: ...in from ...generation.logits_process import (     AlternatingCodebooksLogitsProcessor,     BarkEosPrioritizerLogitsProcessor,     Suppr...

[View in documentation](modeling_bark.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...ator_available,     logging, ) from ..auto import AutoModel from .configuration_bark import (     BarkCoarseC...

[View in documentation](modeling_bark.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, BarkModel          >>> processor = AutoProcessor...

[View in documentation](modeling_bark.py_docs.md)

### `AutoRegressive`

Occurrences: 1

Context: ... choice of leaving optional bias             # in AutoRegressive models (corresponding to the "Text" and the "Coar...

[View in documentation](modeling_bark.py_docs.md)

### `Bark`

Occurrences: 23

Context: ...dule):     # adapted from GPTNeoSelfAttention and Bark code     # BarkSelfAttention can have two attenti...

[View in documentation](modeling_bark.py_docs.md)

### `BarkBlock`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class BarkBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_bark.py_docs.md)

### `BarkCausalModel`

Occurrences: 4

Context: ...ce(self)   # GPT2-like autoregressive model class BarkCausalModel(BarkPreTrainedModel, GenerationMixin):     config...

[View in documentation](modeling_bark.py_docs.md)

### `BarkCoarseConfig`

Occurrences: 2

Context: ...t AutoModel from .configuration_bark import (     BarkCoarseConfig,     BarkConfig,     BarkFineConfig,     BarkSema...

[View in documentation](modeling_bark.py_docs.md)

### `BarkCoarseGenerationConfig`

Occurrences: 6

Context: ... from .generation_configuration_bark import (     BarkCoarseGenerationConfig,     BarkFineGenerationConfig,     BarkSemanticGe...

[View in documentation](modeling_bark.py_docs.md)

### `BarkCoarseModel`

Occurrences: 5

Context: ...   language modeling head on top.     """ ) class BarkCoarseModel(BarkCausalModel):     base_model_prefix = "coarse...

[View in documentation](modeling_bark.py_docs.md)

### `BarkConfig`

Occurrences: 3

Context: ...iguration_bark import (     BarkCoarseConfig,     BarkConfig,     BarkFineConfig,     BarkSemanticConfig,     ...

[View in documentation](modeling_bark.py_docs.md)

### `BarkEosPrioritizerLogitsProcessor`

Occurrences: 2

Context: ...rt (     AlternatingCodebooksLogitsProcessor,     BarkEosPrioritizerLogitsProcessor,     SuppressTokensLogitsProcessor, ) from ...mod...

[View in documentation](modeling_bark.py_docs.md)

### `BarkFineConfig`

Occurrences: 2

Context: ...mport (     BarkCoarseConfig,     BarkConfig,     BarkFineConfig,     BarkSemanticConfig,     BarkSubModelConfig, ...

[View in documentation](modeling_bark.py_docs.md)

### `BarkFineGenerationConfig`

Occurrences: 4

Context: ...bark import (     BarkCoarseGenerationConfig,     BarkFineGenerationConfig,     BarkSemanticGenerationConfig, )   if is_flas...

[View in documentation](modeling_bark.py_docs.md)

### `BarkFineModel`

Occurrences: 4

Context: ...ing heads, one for each codebook.     """ ) class BarkFineModel(BarkPreTrainedModel):     base_model_prefix = "fi...

[View in documentation](modeling_bark.py_docs.md)

### `BarkMLP`

Occurrences: 2

Context: ..._attention_2": BarkSelfFlashAttention2, }   class BarkMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bark.py_docs.md)

### `BarkModel`

Occurrences: 5

Context: ...ing to specific predefined voice.     """ ) class BarkModel(BarkPreTrainedModel, GenerationMixin):     config...

[View in documentation](modeling_bark.py_docs.md)

### `BarkPreTrainedModel`

Occurrences: 5

Context: ...hidden_states,) + outputs   @auto_docstring class BarkPreTrainedModel(PreTrainedModel):     config: BarkConfig     supp...

[View in documentation](modeling_bark.py_docs.md)

### `BarkProcessor`

Occurrences: 1

Context: ...d a voice preset, you can pass `voice_preset` to `BarkProcessor.__call__(...)`         >>> voice_preset = "v2/en_...

[View in documentation](modeling_bark.py_docs.md)

### `BarkSelfAttention`

Occurrences: 5

Context: ...d   logger = logging.get_logger(__name__)   class BarkSelfAttention(nn.Module):     # adapted from GPTNeoSelfAttentio...

[View in documentation](modeling_bark.py_docs.md)

### `BarkSelfFlashAttention2`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class BarkSelfFlashAttention2(BarkSelfAttention):     """     Bark flash attent...

[View in documentation](modeling_bark.py_docs.md)

### `BarkSemanticConfig`

Occurrences: 2

Context: ...seConfig,     BarkConfig,     BarkFineConfig,     BarkSemanticConfig,     BarkSubModelConfig, ) from .generation_confi...

[View in documentation](modeling_bark.py_docs.md)

### `BarkSemanticGenerationConfig`

Occurrences: 9

Context: ...nerationConfig,     BarkFineGenerationConfig,     BarkSemanticGenerationConfig, )   if is_flash_attn_available():     from ...in...

[View in documentation](modeling_bark.py_docs.md)

### `BarkSemanticModel`

Occurrences: 6

Context: ... a language modeling head on top.     """ ) class BarkSemanticModel(BarkCausalModel):     base_model_prefix = "semant...

[View in documentation](modeling_bark.py_docs.md)

### `BarkSubModelConfig`

Occurrences: 2

Context: ...,     BarkFineConfig,     BarkSemanticConfig,     BarkSubModelConfig, ) from .generation_configuration_bark import (  ...

[View in documentation](modeling_bark.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...mport functional as F  from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_bark.py_docs.md)

### `CausalLMOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import CausalLMOutputWithPast, MaskedLMOutput from ...modeling_utils import Pre...

[View in documentation](modeling_bark.py_docs.md)

### `CoarseModel`

Occurrences: 1

Context: ...ttention_mask" is set, it should not be passed to CoarseModel and FineModel             "attention_mask": kwarg...

[View in documentation](modeling_bark.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...unctional as F  from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_bark.py_docs.md)

### `EncodecModel`

Occurrences: 1

Context: ...ng predicted all the codebook channels from the [`EncodecModel`], Bark uses it to decode the output audio       ...

[View in documentation](modeling_bark.py_docs.md)

### `FineModel`

Occurrences: 1

Context: ...s set, it should not be passed to CoarseModel and FineModel             "attention_mask": kwargs.pop("attenti...

[View in documentation](modeling_bark.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...hPast]:         r"""         input_embeds (`torch.FloatTensor` of shape `(batch_size, input_sequence_length, hi...

[View in documentation](modeling_bark.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...e use `accelerator_id` instead.",                 FutureWarning,             )             accelerator_id = gpu_i...

[View in documentation](modeling_bark.py_docs.md)

### `GPTNeoSelfAttention`

Occurrences: 2

Context: ... BarkSelfAttention(nn.Module):     # adapted from GPTNeoSelfAttention and Bark code     # BarkSelfAttention can have tw...

[View in documentation](modeling_bark.py_docs.md)

### `GenerationConfig`

Occurrences: 3

Context: ...e provided")          # since we don't really use GenerationConfig through the fine model (autoencoder)         # an...

[View in documentation](modeling_bark.py_docs.md)

### `GenerationMixin`

Occurrences: 4

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...generation.logits_process import (     Al...

[View in documentation](modeling_bark.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import CausalLMOutputWit...

[View in documentation](modeling_bark.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2023 The Suno AI Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_bark.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...offload_with_hook         else:             raise ImportError("`enable_model_cpu_offload` requires `accelerate`...

[View in documentation](modeling_bark.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...oarse" modules)             self.layernorm_1 = nn.LayerNorm(config.hidden_size, bias=config.bias)            ...

[View in documentation](modeling_bark.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...ch.Tensor] = None,         labels: Optional[torch.LongTensor] = None,         input_embeds: Optional[torch.Ten...

[View in documentation](modeling_bark.py_docs.md)

### `ModuleList`

Occurrences: 6

Context: ...Dropout(config.dropout)          self.layers = nn.ModuleList([BarkBlock(config, is_causal=True, layer_idx=i) f...

[View in documentation](modeling_bark.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...         if labels is not None:             raise NotImplementedError(                 "Training is not implemented yet...

[View in documentation](modeling_bark.py_docs.md)

### `Optional`

Occurrences: 50

Context: ..."  import math import warnings from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_bark.py_docs.md)

### `PreTrained`

Occurrences: 1

Context: ...until nested generation config is compatible with PreTrained Model         # todo: dict         semantic_gener...

[View in documentation](modeling_bark.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ast, MaskedLMOutput from ...modeling_utils import PreTrainedModel, get_parameter_device from ...utils import (     ...

[View in documentation](modeling_bark.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch BARK model."""  import math import warnings from ...

[View in documentation](modeling_bark.py_docs.md)

### `RoCm`

Occurrences: 1

Context: ... TODO: Should be removed once Flash Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 genera...

[View in documentation](modeling_bark.py_docs.md)

### `SelfAttention`

Occurrences: 1

Context: ..., attention_mask=None):         # unlike GPTNeo's SelfAttention, divide by the square root of the dimension of th...

[View in documentation](modeling_bark.py_docs.md)

### `SuppressTokensLogitsProcessor`

Occurrences: 2

Context: ...essor,     BarkEosPrioritizerLogitsProcessor,     SuppressTokensLogitsProcessor, ) from ...modeling_attn_mask_utils import _prepa...

[View in documentation](modeling_bark.py_docs.md)

### `ValueError`

Occurrences: 15

Context: ...n_size % config.num_heads != 0:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_bark.py_docs.md)

### `__init__`

Occurrences: 14

Context: ..., i.e full attention or causal attention      def __init__(self, config, is_causal=False, layer_idx=None):  ...

[View in documentation](modeling_bark.py_docs.md)

### `_attn`

Occurrences: 2

Context: ...attn_head_size,))          return tensor      def _attn(self, query, key, value, attention_mask=None):   ...

[View in documentation](modeling_bark.py_docs.md)

### `_flash_attention_forward`

Occurrences: 2

Context: ...    from ...modeling_flash_attention_utils import _flash_attention_forward   logger = logging.get_logger(__name__)   class B...

[View in documentation](modeling_bark.py_docs.md)

### `_merge_heads`

Occurrences: 4

Context: ...(batch, head, seq_length, head_features)      def _merge_heads(self, tensor, num_heads, attn_head_size):        ...

[View in documentation](modeling_bark.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 3

Context: ...cessor, ) from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_flash_attention_utils import fla...

[View in documentation](modeling_bark.py_docs.md)

### `_resize_token_embeddings`

Occurrences: 2

Context: ...   self.lm_heads = new_output_embeddings      def _resize_token_embeddings(self, new_num_tokens, pad_to_multiple_of=None, me...

[View in documentation](modeling_bark.py_docs.md)

### `_split_heads`

Occurrences: 9

Context: ...dels.gpt_neo.modeling_gpt_neo.GPTNeoSelfAttention._split_heads     def _split_heads(self, tensor, num_heads, att...

[View in documentation](modeling_bark.py_docs.md)

### `accelerate`

Occurrences: 3

Context: ...r"""         Offloads all sub-models to CPU using accelerate, reducing memory usage with a low impact on perfo...

[View in documentation](modeling_bark.py_docs.md)

### `accelerator_id`

Occurrences: 5

Context: ...    def enable_cpu_offload(         self,         accelerator_id: Optional[int] = 0,         **kwargs,     ):     ...

[View in documentation](modeling_bark.py_docs.md)

### `all_hidden_states`

Occurrences: 14

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_bark.py_docs.md)

### `all_self_attentions`

Occurrences: 10

Context: ... input_shape + (hidden_states.size(-1),)          all_self_attentions = () if output_attentions else None         all_h...

[View in documentation](modeling_bark.py_docs.md)

### `att_proj`

Occurrences: 3

Context: ...ctions for all heads, but in a batch         self.att_proj = nn.Linear(config.hidden_size, 3 * config.hidden...

[View in documentation](modeling_bark.py_docs.md)

### `attention_mask`

Occurrences: 40

Context: ...rn tensor      def _attn(self, query, key, value, attention_mask=None):         # unlike GPTNeo's SelfAttention, d...

[View in documentation](modeling_bark.py_docs.md)

### `attn_dropout`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.attn_dropout = nn.Dropout(config.dropout)         self.resid_d...

[View in documentation](modeling_bark.py_docs.md)

### `attn_head_size`

Occurrences: 18

Context: ...ads     def _split_heads(self, tensor, num_heads, attn_head_size):         """         Splits hidden_size dim into...

[View in documentation](modeling_bark.py_docs.md)

### `attn_output`

Occurrences: 20

Context: ...atch, num_heads, seq_len, attn_head_size)         attn_output = torch.matmul(attn_weights, value)          retu...

[View in documentation](modeling_bark.py_docs.md)

### `attn_outputs`

Occurrences: 3

Context: ...states = self.layernorm_1(hidden_states)          attn_outputs = self.attn(             intermediary_hidden_stat...

[View in documentation](modeling_bark.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...of the dimension of the query and the key         attn_weights = torch.matmul(query, key.transpose(-1, -2)) * (1...

[View in documentation](modeling_bark.py_docs.md)

### `audio_arr`

Occurrences: 3

Context: ...mple, l) in zip(emb, output_lengths)]             audio_arr = [self.codec_model.decoder(sample).squeeze() for...

[View in documentation](modeling_bark.py_docs.md)

### `audio_array`

Occurrences: 3

Context: ...my life", voice_preset=voice_preset)          >>> audio_array = model.generate(**inputs, semantic_max_new_token...

[View in documentation](modeling_bark.py_docs.md)

### `audio_waveform`

Occurrences: 2

Context: ...urns:             By default:                 - **audio_waveform** (`torch.Tensor` of shape (batch_size, seq_len))...

[View in documentation](modeling_bark.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ..., get_parameter_device from ...utils import (     auto_docstring,     is_accelerate_available,     is_torch_accele...

[View in documentation](modeling_bark.py_docs.md)

### `bark_model`

Occurrences: 1

Context: ...e same         device).         """         # for bark_model, device must be verified on its sub-models       ...

[View in documentation](modeling_bark.py_docs.md)

### `base_model_prefix`

Occurrences: 3

Context: ..." ) class BarkSemanticModel(BarkCausalModel):     base_model_prefix = "semantic"     config: BarkSemanticConfig      ...

[View in documentation](modeling_bark.py_docs.md)

### `base_semantic_idx`

Occurrences: 2

Context: ...   codebook_size=codebook_size,         )         base_semantic_idx = x_semantic_history.shape[1]          semantic_o...

[View in documentation](modeling_bark.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...         audio = nn.utils.rnn.pad_sequence(audio, batch_first=True, padding_value=0)             return audio, ...

[View in documentation](modeling_bark.py_docs.md)

### `batch_size`

Occurrences: 43

Context: ...on requires the input to have the shape         # batch_size x seq_length x head_dim x hidden_dim - (batch, se...

[View in documentation](modeling_bark.py_docs.md)

### `block_size`

Occurrences: 8

Context: ...idx = layer_idx         if is_causal:             block_size = config.block_size             bias = torch.tril...

[View in documentation](modeling_bark.py_docs.md)

### `cache_position`

Occurrences: 15

Context: ...e=False,         output_attentions=False,         cache_position=None,     ):         # calculate query, key, valu...

[View in documentation](modeling_bark.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ... nn from torch.nn import functional as F  from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_bark.py_docs.md)

### `can_generate`

Occurrences: 2

Context: ...       self.post_init()      @classmethod     def can_generate(cls) -> bool:         # Bark has a unique model s...

[View in documentation](modeling_bark.py_docs.md)

### `coarse_acoustics`

Occurrences: 4

Context: ...eModel(BarkCausalModel):     base_model_prefix = "coarse_acoustics"     config: BarkCoarseConfig      def preprocess...

[View in documentation](modeling_bark.py_docs.md)

### `coarse_acoustics_config`

Occurrences: 2

Context: ...   self.coarse_acoustics = BarkCoarseModel(config.coarse_acoustics_config)         self.fine_acoustics = BarkFineModel(conf...

[View in documentation](modeling_bark.py_docs.md)

### `coarse_codebooks`

Occurrences: 1

Context: ... coarse_output             # (batch_size, seq_len*coarse_codebooks) -> (batch_size, seq_len)             output_leng...

[View in documentation](modeling_bark.py_docs.md)

### `coarse_generation_config`

Occurrences: 28

Context: ...nal[BarkSemanticGenerationConfig] = None,         coarse_generation_config: Optional[BarkCoarseGenerationConfig] = None,    ...

[View in documentation](modeling_bark.py_docs.md)

### `coarse_infer_token`

Occurrences: 1

Context: ...          torch.tensor([[coarse_generation_config.coarse_infer_token]] * batch_size, device=self.device),             ...

[View in documentation](modeling_bark.py_docs.md)

### `coarse_output`

Occurrences: 19

Context: ...e_history              del output_coarse          coarse_output = x_coarse[:, len_coarse_history:]          if re...

[View in documentation](modeling_bark.py_docs.md)

### `coarse_prompt`

Occurrences: 2

Context: ...        # clone to avoid modifying history_prompt.coarse_prompt             x_coarse_history = history_prompt["co...

[View in documentation](modeling_bark.py_docs.md)

### `coarse_rate_hz`

Occurrences: 1

Context: ...se_ratio = (             coarse_generation_config.coarse_rate_hz             / semantic_generation_config.semantic...

[View in documentation](modeling_bark.py_docs.md)

### `coarse_semantic_pad_token`

Occurrences: 4

Context: ...emantic_pad_token (eos_tok and pad_tok here) with coarse_semantic_pad_token i.e the pad_token         # used in the next mode...

[View in documentation](modeling_bark.py_docs.md)

### `codebook_idx`

Occurrences: 7

Context: ...    config: BarkFineConfig     main_input_name = "codebook_idx"      def __init__(self, config):         # non-c...

[View in documentation](modeling_bark.py_docs.md)

### `codebook_preds`

Occurrences: 6

Context: ...rt_fill_idx:, :codebook_size]                     codebook_preds = torch.argmax(relevant_logits, -1)              ...

[View in documentation](modeling_bark.py_docs.md)

### `codebook_size`

Occurrences: 24

Context: ...         semantic_generation_config: int,         codebook_size: int,         history_prompt: Optional[dict[str, ...

[View in documentation](modeling_bark.py_docs.md)

### `codec_config`

Occurrences: 1

Context: ...  self.codec_model = AutoModel.from_config(config.codec_config)          self.config = config          self.post...

[View in documentation](modeling_bark.py_docs.md)

### `codec_decode`

Occurrences: 2

Context: ...ly.         self.codec_model_hook = hook      def codec_decode(self, fine_output, output_lengths=None):         ...

[View in documentation](modeling_bark.py_docs.md)

### `codec_model`

Occurrences: 10

Context: ...Model(config.fine_acoustics_config)          self.codec_model = AutoModel.from_config(config.codec_config)     ...

[View in documentation](modeling_bark.py_docs.md)

### `codec_model_hook`

Occurrences: 3

Context: ...'ll offload the last model manually.         self.codec_model_hook = hook      def codec_decode(self, fine_output, o...

[View in documentation](modeling_bark.py_docs.md)

### `configuration_bark`

Occurrences: 1

Context: ...    logging, ) from ..auto import AutoModel from .configuration_bark import (     BarkCoarseConfig,     BarkConfig,   ...

[View in documentation](modeling_bark.py_docs.md)

### `cpu_offload_with_hook`

Occurrences: 4

Context: ...e_available():             from accelerate import cpu_offload_with_hook         else:             raise ImportError("`ena...

[View in documentation](modeling_bark.py_docs.md)

### `cpu_offloaded_model`

Occurrences: 2

Context: ...s_layer, device)          hook = None         for cpu_offloaded_model in [             self.semantic,             self....

[View in documentation](modeling_bark.py_docs.md)

### `current_accelerator`

Occurrences: 1

Context: ...le():             device_type = torch.accelerator.current_accelerator().type         device = torch.device(f"{device_ty...

[View in documentation](modeling_bark.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...self_attentions,         )   @auto_docstring(     custom_intro="""     Bark semantic (or text) model. It shares ...

[View in documentation](modeling_bark.py_docs.md)

### `device`

Occurrences: 46

Context: ...supports_flash_attn = True      @property     def device(self) -> torch.device:         """         `torch...

[View in documentation](modeling_bark.py_docs.md)

### `device_type`

Occurrences: 4

Context: ...   )             accelerator_id = gpu_id          device_type = "cuda"         if is_torch_accelerator_availabl...

[View in documentation](modeling_bark.py_docs.md)

### `early_stopping_logits_processor`

Occurrences: 2

Context: ...p", semantic_generation_config.min_eos_p)         early_stopping_logits_processor = BarkEosPrioritizerLogitsProcessor(             ...

[View in documentation](modeling_bark.py_docs.md)

### `embed_dim`

Occurrences: 7

Context: ...ropout = nn.Dropout(config.dropout)          self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_bark.py_docs.md)

### `empty_cache`

Occurrences: 1

Context: ...lf.to("cpu")             torch_accelerator_module.empty_cache()  # otherwise we don't see the memory savings (b...

[View in documentation](modeling_bark.py_docs.md)

### `enable_cpu_offload`

Occurrences: 1

Context: ...device(module._hf_hook.execution_device)      def enable_cpu_offload(         self,         accelerator_id: Optional[i...

[View in documentation](modeling_bark.py_docs.md)

### `enable_model_cpu_offload`

Occurrences: 1

Context: ...ook         else:             raise ImportError("`enable_model_cpu_offload` requires `accelerate`.")          gpu_id = kwarg...

[View in documentation](modeling_bark.py_docs.md)

### `eos_tok`

Occurrences: 1

Context: ...window_len          # replace semantic_pad_token (eos_tok and pad_tok here) with coarse_semantic_pad_token ...

[View in documentation](modeling_bark.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ... = BarkEosPrioritizerLogitsProcessor(             eos_token_id=semantic_generation_config.eos_token_id, min_eos_...

[View in documentation](modeling_bark.py_docs.md)

### `execution_device`

Occurrences: 6

Context: ...k")                 and hasattr(module._hf_hook, "execution_device")                 and module._hf_hook.execution_d...

[View in documentation](modeling_bark.py_docs.md)

### `fine_acoustics`

Occurrences: 5

Context: ...el(BarkPreTrainedModel):     base_model_prefix = "fine_acoustics"     config: BarkFineConfig     main_input_name =...

[View in documentation](modeling_bark.py_docs.md)

### `fine_acoustics_config`

Occurrences: 2

Context: ...       self.fine_acoustics = BarkFineModel(config.fine_acoustics_config)          self.codec_model = AutoModel.from_confi...

[View in documentation](modeling_bark.py_docs.md)

### `fine_acoustics_hook`

Occurrences: 3

Context: ...del, device, prev_module_hook=hook)          self.fine_acoustics_hook = hook          _, hook = cpu_offload_with_hook(s...

[View in documentation](modeling_bark.py_docs.md)

### `fine_generation_config`

Occurrences: 13

Context: ...ional[BarkCoarseGenerationConfig] = None,         fine_generation_config: BarkFineGenerationConfig = None,         codeboo...

[View in documentation](modeling_bark.py_docs.md)

### `fine_history`

Occurrences: 1

Context: ...:], fine_input], dim=1)              # len of the fine_history that has been added to fine_input             n_h...

[View in documentation](modeling_bark.py_docs.md)

### `fine_input`

Occurrences: 19

Context: ...oks          # pad the last 6th codebooks         fine_input = F.pad(             coarse_output,             (...

[View in documentation](modeling_bark.py_docs.md)

### `fine_output`

Occurrences: 4

Context: ...dec_model_hook = hook      def codec_decode(self, fine_output, output_lengths=None):         """Turn quantized ...

[View in documentation](modeling_bark.py_docs.md)

### `fine_prompt`

Occurrences: 1

Context: ...history = torch.repeat_interleave(history_prompt["fine_prompt"].T[None], batch_size, dim=0)             # trans...

[View in documentation](modeling_bark.py_docs.md)

### `flash_attention`

Occurrences: 1

Context: ..._flash_attn_available():     from ...integrations.flash_attention import get_target_dtype     from ...modeling_flas...

[View in documentation](modeling_bark.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...sh Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 generates top-left aligned causal mask, while...

[View in documentation](modeling_bark.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers ...

[View in documentation](modeling_bark.py_docs.md)

### `forward`

Occurrences: 14

Context: ...        return attn_output, attn_weights      def forward(         self,         hidden_states,         att...

[View in documentation](modeling_bark.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...ics_config)          self.codec_model = AutoModel.from_config(config.codec_config)          self.config = confi...

[View in documentation](modeling_bark.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... BarkModel          >>> processor = AutoProcessor.from_pretrained("suno/bark-small")         >>> model = BarkModel....

[View in documentation](modeling_bark.py_docs.md)

### `from_seq_length`

Occurrences: 2

Context: ...] -> [bsz, 1, 1, to_seq_length]                 # from_seq_length is 1 to easily broadcast                 attentio...

[View in documentation](modeling_bark.py_docs.md)

### `functional`

Occurrences: 3

Context: ...t torch from torch import nn from torch.nn import functional as F  from ...cache_utils import Cache, DynamicCa...

[View in documentation](modeling_bark.py_docs.md)

### `generate`

Occurrences: 25

Context: ...semantic"     config: BarkSemanticConfig      def generate(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_bark.py_docs.md)

### `generation_config`

Occurrences: 13

Context: ...or, early_stopping_logits_processor],             generation_config=semantic_generation_config,             **kwargs,...

[View in documentation](modeling_bark.py_docs.md)

### `generation_configuration_bark`

Occurrences: 1

Context: ...rkSemanticConfig,     BarkSubModelConfig, ) from .generation_configuration_bark import (     BarkCoarseGenerationConfig,     Bark...

[View in documentation](modeling_bark.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...scussion_r2219126400         return None      def get_input_embeddings(self):         return self.input_embeds_layer    ...

[View in documentation](modeling_bark.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mport _flash_attention_forward   logger = logging.get_logger(__name__)   class BarkSelfAttention(nn.Module):  ...

[View in documentation](modeling_bark.py_docs.md)

### `get_output_embeddings`

Occurrences: 5

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         # NOTE: get_output_embeddings() mu...

[View in documentation](modeling_bark.py_docs.md)

### `get_parameter_device`

Occurrences: 4

Context: ...ut from ...modeling_utils import PreTrainedModel, get_parameter_device from ...utils import (     auto_docstring,     is...

[View in documentation](modeling_bark.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...lf.config)          past_length = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_bark.py_docs.md)

### `get_target_dtype`

Occurrences: 2

Context: ...:     from ...integrations.flash_attention import get_target_dtype     from ...modeling_flash_attention_utils import...

[View in documentation](modeling_bark.py_docs.md)

### `gpt_neo`

Occurrences: 1

Context: ...as", bias)      # Copied from transformers.models.gpt_neo.modeling_gpt_neo.GPTNeoSelfAttention._split_heads...

[View in documentation](modeling_bark.py_docs.md)

### `gpu_id`

Occurrences: 6

Context: ...dditional keyword arguments:                     `gpu_id`: accelerator id on which the sub-models will be ...

[View in documentation](modeling_bark.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...onfig.output_vocab_size, bias=False)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_bark.py_docs.md)

### `having`

Occurrences: 2

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128. For more  ...

[View in documentation](modeling_bark.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...   self.num_heads = config.num_heads         self.head_dim = self.embed_dim // self.num_heads         self.c...

[View in documentation](modeling_bark.py_docs.md)

### `head_features`

Occurrences: 2

Context: ....permute(0, 2, 1, 3)  # (batch, head, seq_length, head_features)      def _merge_heads(self, tensor, num_heads, a...

[View in documentation](modeling_bark.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...pe         # batch_size x seq_length x head_dim x hidden_dim - (batch, seq_length, head, head_features)       ...

[View in documentation](modeling_bark.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...(config.dropout)          self.embed_dim = config.hidden_size         self.num_heads = config.num_heads        ...

[View in documentation](modeling_bark.py_docs.md)

### `hidden_states`

Occurrences: 42

Context: ...n_weights      def forward(         self,         hidden_states,         attention_mask=None,         past_key_va...

[View in documentation](modeling_bark.py_docs.md)

### `history_prompt`

Occurrences: 26

Context: ...nal[BarkSemanticGenerationConfig] = None,         history_prompt: Optional[dict[str, torch.Tensor]] = None,       ...

[View in documentation](modeling_bark.py_docs.md)

### `in_proj`

Occurrences: 2

Context: ... config):         super().__init__()         self.in_proj = nn.Linear(config.hidden_size, 4 * config.hidden...

[View in documentation](modeling_bark.py_docs.md)

### `infer_array`

Occurrences: 2

Context: ...mantic_history[None], batch_size, dim=0)          infer_array = torch.tensor(             [[semantic_generation...

[View in documentation](modeling_bark.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...on that has a mean of zero and std equals `config.initializer_range`.                  Setting `mean_resizing` to `Tr...

[View in documentation](modeling_bark.py_docs.md)

### `input`

Occurrences: 16

Context: ...ttention and deal with padding tokens in case the input contains any of them.     """      def __init__(s...

[View in documentation](modeling_bark.py_docs.md)

### `input_buffer`

Occurrences: 5

Context: ...fill_idx = start_fill_idx - start_idx             input_buffer = fine_input[:, start_idx : start_idx + max_fine_...

[View in documentation](modeling_bark.py_docs.md)

### `input_coarse`

Occurrences: 11

Context: ...))              # pad from right side             input_coarse = semantic_output[:, np.max([0, semantic_idx - ma...

[View in documentation](modeling_bark.py_docs.md)

### `input_coarse_len`

Occurrences: 2

Context: ...             **kwargs,             )              input_coarse_len = input_coarse.shape[1]              x_coarse = t...

[View in documentation](modeling_bark.py_docs.md)

### `input_embeddings`

Occurrences: 1

Context: ...      if input_ids is not None:             # the input_embeddings are the sum of the j previous codebooks embedding...

[View in documentation](modeling_bark.py_docs.md)

### `input_embeds`

Occurrences: 42

Context: ...  input_ids,         attention_mask=None,         input_embeds=None,         past_key_values=None,         posit...

[View in documentation](modeling_bark.py_docs.md)

### `input_embeds_layer`

Occurrences: 11

Context: ... as an autoregressive GPT-like model         self.input_embeds_layer = nn.Embedding(config.input_vocab_size, config.hi...

[View in documentation](modeling_bark.py_docs.md)

### `input_embeds_layers`

Occurrences: 5

Context: ...lf._tied_weights_keys[f"lm_heads.{i}.weight"] = f"input_embeds_layers.{i + 1}.weight"          # initialize a modified ...

[View in documentation](modeling_bark.py_docs.md)

### `input_ids`

Occurrences: 38

Context: ...pare_inputs_for_generation(         self,         input_ids,         attention_mask=None,         input_embed...

[View in documentation](modeling_bark.py_docs.md)

### `input_sequence_length`

Occurrences: 2

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, input_sequence_length, hidden_size)`, *optional*):             Optional...

[View in documentation](modeling_bark.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...ecify either input_ids or input_embeds")          input_shape = input_embeds.size()[:-1]         batch_size = i...

[View in documentation](modeling_bark.py_docs.md)

### `input_vocab_size`

Occurrences: 2

Context: ...    self.input_embeds_layer = nn.Embedding(config.input_vocab_size, config.hidden_size)         self.position_embeds...

[View in documentation](modeling_bark.py_docs.md)

### `inputs_embeds`

Occurrences: 2

Context: ...       attention_mask=attention_mask,             inputs_embeds=input_embeds,             past_key_values=past_ke...

[View in documentation](modeling_bark.py_docs.md)

### `intermediary_hidden_states`

Occurrences: 7

Context: ...alse,         cache_position=None,     ):         intermediary_hidden_states = self.layernorm_1(hidden_states)          attn_o...

[View in documentation](modeling_bark.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...ce from ...utils import (     auto_docstring,     is_accelerate_available,     is_torch_accelerator_available,     logging,...

[View in documentation](modeling_bark.py_docs.md)

### `is_causal`

Occurrences: 13

Context: ... causal attention      def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__(...

[View in documentation](modeling_bark.py_docs.md)

### `is_flash_attn_available`

Occurrences: 2

Context: ...n_utils import flash_attn_supports_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_bark.py_docs.md)

### `is_torch_accelerator_available`

Occurrences: 2

Context: ... auto_docstring,     is_accelerate_available,     is_torch_accelerator_available,     logging, ) from ..auto import AutoModel from...

[View in documentation](modeling_bark.py_docs.md)

### `k_seqlen`

Occurrences: 1

Context: ...eware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) produces a wr...

[View in documentation](modeling_bark.py_docs.md)

### `key_length`

Occurrences: 4

Context: ...     if self.is_causal:             query_length, key_length = query.size(-2), key.size(-2)              # fil...

[View in documentation](modeling_bark.py_docs.md)

### `kwargs_coarse`

Occurrences: 7

Context: ... kwargs.pop("min_eos_p", None),         }         kwargs_coarse = {}         kwargs_fine = {}         for key, va...

[View in documentation](modeling_bark.py_docs.md)

### `kwargs_fine`

Occurrences: 7

Context: ...ne),         }         kwargs_coarse = {}         kwargs_fine = {}         for key, value in kwargs.items():   ...

[View in documentation](modeling_bark.py_docs.md)

### `kwargs_semantic`

Occurrences: 7

Context: ...generation_config.fine_acoustics_config)          kwargs_semantic = {             # if "attention_mask" is set, it ...

[View in documentation](modeling_bark.py_docs.md)

### `layer_idx`

Occurrences: 10

Context: ...      def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__()          # regu...

[View in documentation](modeling_bark.py_docs.md)

### `layernorm_final`

Occurrences: 4

Context: ...for i in range(config.num_layers)])          self.layernorm_final = nn.LayerNorm(config.hidden_size, bias=config.bi...

[View in documentation](modeling_bark.py_docs.md)

### `len_coarse_history`

Occurrences: 3

Context: ...w_len))          total_generated_len = 0          len_coarse_history = x_coarse.shape[1]          for _ in range(n_win...

[View in documentation](modeling_bark.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...nfig.hidden_size, bias=config.bias)          self.lm_head = nn.Linear(config.hidden_size, config.output_voc...

[View in documentation](modeling_bark.py_docs.md)

### `lm_heads`

Occurrences: 5

Context: ...des_given):             self._tied_weights_keys[f"lm_heads.{i}.weight"] = f"input_embeds_layers.{i + 1}.weig...

[View in documentation](modeling_bark.py_docs.md)

### `logits_process`

Occurrences: 1

Context: ...eration import GenerationMixin from ...generation.logits_process import (     AlternatingCodebooksLogitsProcessor,...

[View in documentation](modeling_bark.py_docs.md)

### `logits_processor`

Occurrences: 2

Context: ...           input_embeds=input_embeds,             logits_processor=[suppress_tokens_logits_processor, early_stopping...

[View in documentation](modeling_bark.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...= "fine_acoustics"     config: BarkFineConfig     main_input_name = "codebook_idx"      def __init__(self, config):...

[View in documentation](modeling_bark.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ... with inf             attn_weights = attn_weights.masked_fill(                 self.bias[:, :, key_length - que...

[View in documentation](modeling_bark.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ... # used in the next model         semantic_output.masked_fill_(             semantic_output == semantic_generati...

[View in documentation](modeling_bark.py_docs.md)

### `math`

Occurrences: 2

Context: ...er the License. """PyTorch BARK model."""  import math import warnings from typing import Optional, Unio...

[View in documentation](modeling_bark.py_docs.md)

### `max_coarse_history`

Occurrences: 9

Context: ...  def preprocess_histories(         self,         max_coarse_history: int,         semantic_to_coarse_ratio: int,     ...

[View in documentation](modeling_bark.py_docs.md)

### `max_coarse_input_length`

Occurrences: 4

Context: ..._generation_config` has to be provided")          max_coarse_input_length = coarse_generation_config.max_coarse_input_lengt...

[View in documentation](modeling_bark.py_docs.md)

### `max_fine_history_length`

Occurrences: 9

Context: ...re", fine_generation_config.temperature)          max_fine_history_length = fine_generation_config.max_fine_history_length ...

[View in documentation](modeling_bark.py_docs.md)

### `max_fine_input_length`

Occurrences: 10

Context: ...generation_config.max_fine_history_length         max_fine_input_length = fine_generation_config.max_fine_input_length   ...

[View in documentation](modeling_bark.py_docs.md)

### `max_generated_len`

Occurrences: 3

Context: ...eration_config.n_coarse_codebooks).int()          max_generated_len = torch.max(output_lengths).item()          batch...

[View in documentation](modeling_bark.py_docs.md)

### `max_input_semantic_length`

Occurrences: 10

Context: ... up to                 semantic_generation_config.max_input_semantic_length tokens. Note that the output audios will be as   ...

[View in documentation](modeling_bark.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...sor=[alternatingLogitsProcessor],                 max_new_tokens=min(sliding_window_len, max_generated_len - total...

[View in documentation](modeling_bark.py_docs.md)

### `max_semantic_history`

Occurrences: 4

Context: ...     # dedicated to second codebook.              max_semantic_history = int(np.floor(max_coarse_history / semantic_to_c...

[View in documentation](modeling_bark.py_docs.md)

### `mean_resizing`

Occurrences: 6

Context: ...gs(self, new_num_tokens, pad_to_multiple_of=None, mean_resizing=True):         old_embeddings_list = self.get_inp...

[View in documentation](modeling_bark.py_docs.md)

### `min_eos_p`

Occurrences: 7

Context: ...ns_to_suppress, device=input_ids.device)          min_eos_p = kwargs.get("min_eos_p", semantic_generation_con...

[View in documentation](modeling_bark.py_docs.md)

### `model_embeds`

Occurrences: 7

Context: ...beddings Module of the model.         """         model_embeds = self._resize_token_embeddings(new_num_tokens, p...

[View in documentation](modeling_bark.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ... uses `input_embeds` not `inputS_embeds`          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_bark.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...sor,     SuppressTokensLogitsProcessor, ) from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_bark.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 2

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_flash_attention_utils import flash_attn_supports_top_left_mask, is_flas...

[View in documentation](modeling_bark.py_docs.md)

### `modeling_gpt_neo`

Occurrences: 1

Context: ...s)      # Copied from transformers.models.gpt_neo.modeling_gpt_neo.GPTNeoSelfAttention._split_heads     def _split_h...

[View in documentation](modeling_bark.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ts_top_left_mask, is_flash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_bark.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import CausalLMOutputWithPast, MaskedLMOutput fro...

[View in documentation](modeling_bark.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...rt CausalLMOutputWithPast, MaskedLMOutput from ...modeling_utils import PreTrainedModel, get_parameter_device from...

[View in documentation](modeling_bark.py_docs.md)

### `n_coarse`

Occurrences: 4

Context: ... else:             x_fine_history = None          n_coarse = coarse_generation_config.n_coarse_codebooks    ...

[View in documentation](modeling_bark.py_docs.md)

### `n_coarse_codebooks`

Occurrences: 8

Context: ...ic_rate_hz             * coarse_generation_config.n_coarse_codebooks         )         max_semantic_history = int(np.f...

[View in documentation](modeling_bark.py_docs.md)

### `n_coarse_hist_provided`

Occurrences: 2

Context: ...o)),                 ]             )              n_coarse_hist_provided = int(round(n_semantic_hist_provided * semantic_t...

[View in documentation](modeling_bark.py_docs.md)

### `n_codes_given`

Occurrences: 3

Context: ... in range(self.config.n_codes_total - self.config.n_codes_given):             self._tied_weights_keys[f"lm_heads....

[View in documentation](modeling_bark.py_docs.md)

### `n_codes_total`

Occurrences: 6

Context: ...l. It is a non-causal GPT-like model with `config.n_codes_total` embedding layers and     language modeling heads...

[View in documentation](modeling_bark.py_docs.md)

### `n_embd`

Occurrences: 4

Context: ...er(input_ids)  # token embeddings of shape (b, t, n_embd)         elif input_embeds is not None:          ...

[View in documentation](modeling_bark.py_docs.md)

### `n_fine_codebooks`

Occurrences: 4

Context: ...            # transpose to get to shape (seq_len, n_fine_codebooks)         else:             x_fine_history = None ...

[View in documentation](modeling_bark.py_docs.md)

### `n_history`

Occurrences: 6

Context: ...ory that has been added to fine_input             n_history = x_fine_history[:, -max_fine_history_length:, :]...

[View in documentation](modeling_bark.py_docs.md)

### `n_inner`

Occurrences: 6

Context: ...t_idx + max_fine_input_length, :]             for n_inner in range(n_coarse, fine_generation_config.n_fine_...

[View in documentation](modeling_bark.py_docs.md)

### `n_loops`

Occurrences: 7

Context: ...      # So if we needed to pad because too short, n_loops is always 1 (because n_remove_from_end > 0)      ...

[View in documentation](modeling_bark.py_docs.md)

### `n_outer`

Occurrences: 3

Context: ...       n_loops = max(0, n_loops) + 1          for n_outer in range(n_loops):             start_idx = min([n...

[View in documentation](modeling_bark.py_docs.md)

### `n_remove_from_end`

Occurrences: 7

Context: ...         else:             n_history = 0          n_remove_from_end = 0         # need to pad if too short (since non...

[View in documentation](modeling_bark.py_docs.md)

### `n_semantic_hist_provided`

Occurrences: 3

Context: ...           # trim histories correctly             n_semantic_hist_provided = min(                 [                     max_...

[View in documentation](modeling_bark.py_docs.md)

### `n_window_steps`

Occurrences: 2

Context: ...k([x_semantic_history, semantic_output])          n_window_steps = int(np.ceil(max_generated_len / sliding_window_...

[View in documentation](modeling_bark.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ..._embeds_layer      def set_input_embeddings(self, new_embeddings):         self.input_embeds_layer = new_embedding...

[View in documentation](modeling_bark.py_docs.md)

### `new_embeddings_list`

Occurrences: 3

Context: ...ddings_list = self.get_input_embeddings()         new_embeddings_list = nn.ModuleList(             [                 se...

[View in documentation](modeling_bark.py_docs.md)

### `new_lm_head_list`

Occurrences: 2

Context: ...d_list = self.get_output_embeddings()             new_lm_head_list = nn.ModuleList(                 [self._get_resiz...

[View in documentation](modeling_bark.py_docs.md)

### `new_num_tokens`

Occurrences: 9

Context: ...mbeddings      def _resize_token_embeddings(self, new_num_tokens, pad_to_multiple_of=None, mean_resizing=True):   ...

[View in documentation](modeling_bark.py_docs.md)

### `new_output_embeddings`

Occurrences: 2

Context: ...elf.lm_heads      def set_output_embeddings(self, new_output_embeddings):         # one lm_head for each codebook        ...

[View in documentation](modeling_bark.py_docs.md)

### `new_shape`

Occurrences: 5

Context: ... attn_head_size and num_heads         """         new_shape = tensor.size()[:-1] + (num_heads, attn_head_size...

[View in documentation](modeling_bark.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ntions=all_self_attentions,         )      @torch.no_grad()     def generate(         self,         coarse_...

[View in documentation](modeling_bark.py_docs.md)

### `num_attn_heads`

Occurrences: 2

Context: ...        """         Merges attn_head_size dim and num_attn_heads dim into hidden_size         """          # re-as...

[View in documentation](modeling_bark.py_docs.md)

### `num_heads`

Occurrences: 32

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_heads         self.head_dim = self.e...

[View in documentation](modeling_bark.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...s_causal=True, layer_idx=i) for i in range(config.num_layers)])          self.layernorm_final = nn.LayerNorm(c...

[View in documentation](modeling_bark.py_docs.md)

### `num_samples`

Occurrences: 1

Context: ...        codebook_preds = torch.multinomial(probs, num_samples=1).view(batch_size, -1)                 codebook_...

[View in documentation](modeling_bark.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...rnings from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_bark.py_docs.md)

### `old_embeddings`

Occurrences: 2

Context: ...   [                 self._get_resized_embeddings(old_embeddings, new_num_tokens, pad_to_multiple_of, mean_resizin...

[View in documentation](modeling_bark.py_docs.md)

### `old_embeddings_list`

Occurrences: 2

Context: ...to_multiple_of=None, mean_resizing=True):         old_embeddings_list = self.get_input_embeddings()         new_embeddi...

[View in documentation](modeling_bark.py_docs.md)

### `old_lm_head`

Occurrences: 2

Context: ...eList(                 [self._get_resized_lm_head(old_lm_head, new_num_tokens) for old_lm_head in old_lm_head_l...

[View in documentation](modeling_bark.py_docs.md)

### `old_lm_head_list`

Occurrences: 2

Context: ... not self.config.tie_word_embeddings:             old_lm_head_list = self.get_output_embeddings()             new_lm...

[View in documentation](modeling_bark.py_docs.md)

### `out_proj`

Occurrences: 5

Context: ...ig.bias)         # output projection         self.out_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_bark.py_docs.md)

### `output_attentions`

Occurrences: 23

Context: ...key_values=None,         use_cache=False,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_bark.py_docs.md)

### `output_attn`

Occurrences: 1

Context: ...      )          attn_output = attn_outputs[0]  # output_attn: output, present_key_values, (attn_weights)      ...

[View in documentation](modeling_bark.py_docs.md)

### `output_coarse`

Occurrences: 3

Context: ...        codebook_size,             )              output_coarse = super().generate(                 input_coarse,...

[View in documentation](modeling_bark.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_bark.py_docs.md)

### `output_lengths`

Occurrences: 18

Context: ...rse_history / semantic_to_coarse_ratio))          output_lengths = (semantic_output != coarse_generation_config.co...

[View in documentation](modeling_bark.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...erationMixin):     config: BarkSubModelConfig     output_modalities = "audio"      def __init__(self, config):       ...

[View in documentation](modeling_bark.py_docs.md)

### `output_shape`

Occurrences: 4

Context: ...self.drop(input_embeds + position_embeds)         output_shape = input_shape + (hidden_states.size(-1),)        ...

[View in documentation](modeling_bark.py_docs.md)

### `output_vocab_size`

Occurrences: 5

Context: ...lf.lm_head = nn.Linear(config.hidden_size, config.output_vocab_size, bias=False)         self.gradient_checkpointing ...

[View in documentation](modeling_bark.py_docs.md)

### `pad_sequence`

Occurrences: 1

Context: ...sample in audio]             audio = nn.utils.rnn.pad_sequence(audio, batch_first=True, padding_value=0)        ...

[View in documentation](modeling_bark.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 6

Context: ...ef _resize_token_embeddings(self, new_num_tokens, pad_to_multiple_of=None, mean_resizing=True):         old_embeddings...

[View in documentation](modeling_bark.py_docs.md)

### `pad_tok`

Occurrences: 1

Context: ...        # replace semantic_pad_token (eos_tok and pad_tok here) with coarse_semantic_pad_token i.e the pad_...

[View in documentation](modeling_bark.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ..._tok here) with coarse_semantic_pad_token i.e the pad_token         # used in the next model         semantic...

[View in documentation](modeling_bark.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ...n.utils.rnn.pad_sequence(audio, batch_first=True, padding_value=0)             return audio, output_lengths      ...

[View in documentation](modeling_bark.py_docs.md)

### `past_key_values`

Occurrences: 27

Context: ...dden_states,         attention_mask=None,         past_key_values=None,         use_cache=False,         output_att...

[View in documentation](modeling_bark.py_docs.md)

### `past_length`

Occurrences: 3

Context: ...alues = DynamicCache(config=self.config)          past_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_bark.py_docs.md)

### `position_embeds`

Occurrences: 4

Context: ...ds.unsqueeze(0)  # shape (1, seq_length)          position_embeds = self.position_embeds_layer(position_ids)  # pos...

[View in documentation](modeling_bark.py_docs.md)

### `position_embeds_layer`

Occurrences: 4

Context: ...nput_vocab_size, config.hidden_size)         self.position_embeds_layer = nn.Embedding(config.block_size, config.hidden_s...

[View in documentation](modeling_bark.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...mbeds=None,         past_key_values=None,         position_ids=None,         use_cache=None,         cache_posit...

[View in documentation](modeling_bark.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_output_embeddings(self):         #...

[View in documentation](modeling_bark.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...self.input_embeds_layer = new_embeddings      def prepare_inputs_for_generation(         self,         input_ids,         attenti...

[View in documentation](modeling_bark.py_docs.md)

### `preprocess_histories`

Occurrences: 2

Context: ..._acoustics"     config: BarkCoarseConfig      def preprocess_histories(         self,         max_coarse_history: int,  ...

[View in documentation](modeling_bark.py_docs.md)

### `present_key_values`

Occurrences: 1

Context: ..._output = attn_outputs[0]  # output_attn: output, present_key_values, (attn_weights)         outputs = attn_outputs[1:...

[View in documentation](modeling_bark.py_docs.md)

### `prev_module_hook`

Occurrences: 2

Context: ...pu_offload_with_hook(cpu_offloaded_model, device, prev_module_hook=hook)          self.fine_acoustics_hook = hook   ...

[View in documentation](modeling_bark.py_docs.md)

### `q_seqlen`

Occurrences: 2

Context: ...         # Beware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) p...

[View in documentation](modeling_bark.py_docs.md)

### `query_len`

Occurrences: 2

Context: ...  cache_position=None,     ):         batch_size, query_len, _ = hidden_states.size()          # calculate qu...

[View in documentation](modeling_bark.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...ead_dim))          if self.is_causal:             query_length, key_length = query.size(-2), key.size(-2)       ...

[View in documentation](modeling_bark.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...ew(1, 1, block_size, block_size)             self.register_buffer("bias", bias)      # Copied from transformers.mod...

[View in documentation](modeling_bark.py_docs.md)

### `rel_start_fill_idx`

Occurrences: 6

Context: ...ax_fine_history_length]             )             rel_start_fill_idx = start_fill_idx - start_idx             input_bu...

[View in documentation](modeling_bark.py_docs.md)

### `relevant_logits`

Occurrences: 4

Context: ...s None or temperature == 1.0:                     relevant_logits = logits[:, rel_start_fill_idx:, :codebook_size] ...

[View in documentation](modeling_bark.py_docs.md)

### `repeat_interleave`

Occurrences: 4

Context: ...to(self.device)          semantic_history = torch.repeat_interleave(semantic_history[None], batch_size, dim=0)       ...

[View in documentation](modeling_bark.py_docs.md)

### `resid_dropout`

Occurrences: 3

Context: ...dropout = nn.Dropout(config.dropout)         self.resid_dropout = nn.Dropout(config.dropout)          self.embed_...

[View in documentation](modeling_bark.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...      return self.get_input_embeddings()      def resize_token_embeddings(         self,         new_num_tokens: Optional[i...

[View in documentation](modeling_bark.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_bark.py_docs.md)

### `return_output_lengths`

Occurrences: 11

Context: ...Optional[dict[str, torch.Tensor]] = None,         return_output_lengths: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](modeling_bark.py_docs.md)

### `right`

Occurrences: 2

Context: ... causal mask, while what is needed here is bottom-right alignment, that was made default for flash_attn>=...

[View in documentation](modeling_bark.py_docs.md)

### `semantic_config`

Occurrences: 2

Context: ...         self.semantic = BarkSemanticModel(config.semantic_config)         self.coarse_acoustics = BarkCoarseModel(...

[View in documentation](modeling_bark.py_docs.md)

### `semantic_generation_config`

Occurrences: 41

Context: ...   self,         input_ids: torch.Tensor,         semantic_generation_config: Optional[BarkSemanticGenerationConfig] = None,  ...

[View in documentation](modeling_bark.py_docs.md)

### `semantic_history`

Occurrences: 8

Context: ...       if history_prompt is not None:             semantic_history = history_prompt["semantic_prompt"][-max_input_se...

[View in documentation](modeling_bark.py_docs.md)

### `semantic_idx`

Occurrences: 2

Context: ...      for _ in range(n_window_steps):             semantic_idx = base_semantic_idx + int(round(total_generated_l...

[View in documentation](modeling_bark.py_docs.md)

### `semantic_infer_token`

Occurrences: 1

Context: ....tensor(             [[semantic_generation_config.semantic_infer_token]] * batch_size, dtype=torch.int         ).to(self...

[View in documentation](modeling_bark.py_docs.md)

### `semantic_max_new_tokens`

Occurrences: 1

Context: ...       >>> audio_array = model.generate(**inputs, semantic_max_new_tokens=100)         >>> audio_array = audio_array.cpu()....

[View in documentation](modeling_bark.py_docs.md)

### `semantic_output`

Occurrences: 15

Context: ... that's why we keep the first 257 tokens)         semantic_output = super().generate(             torch.ones((batch...

[View in documentation](modeling_bark.py_docs.md)

### `semantic_pad_token`

Occurrences: 6

Context: ...                 value=semantic_generation_config.semantic_pad_token,                 mode="constant",             )  ...

[View in documentation](modeling_bark.py_docs.md)

### `semantic_prompt`

Occurrences: 2

Context: ...e:             semantic_history = history_prompt["semantic_prompt"][-max_input_semantic_length:]             semant...

[View in documentation](modeling_bark.py_docs.md)

### `semantic_rate_hz`

Occurrences: 1

Context: ..._rate_hz             / semantic_generation_config.semantic_rate_hz             * coarse_generation_config.n_coarse_c...

[View in documentation](modeling_bark.py_docs.md)

### `semantic_to_coarse_ratio`

Occurrences: 11

Context: ...   self,         max_coarse_history: int,         semantic_to_coarse_ratio: int,         batch_size: int,         semantic_g...

[View in documentation](modeling_bark.py_docs.md)

### `semantic_vocab_size`

Occurrences: 4

Context: ...ist(             range(semantic_generation_config.semantic_vocab_size, semantic_generation_config.semantic_pad_token)  ...

[View in documentation](modeling_bark.py_docs.md)

### `seq_len`

Occurrences: 25

Context: ...outputs side by side         # (batch, num_heads, seq_len, attn_head_size) -> (batch, seq_len, num_heads*at...

[View in documentation](modeling_bark.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ...eturn tensor.permute(0, 2, 1, 3)  # (batch, head, seq_length, head_features)      def _merge_heads(self, tenso...

[View in documentation](modeling_bark.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             NOT IMPLEMENTED YET. ...

[View in documentation](modeling_bark.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...:         return self.input_embeds_layer      def set_input_embeddings(self, new_embeddings):         self.input_embeds_...

[View in documentation](modeling_bark.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...ch codebook         return self.lm_heads      def set_output_embeddings(self, new_output_embeddings):         # one lm_he...

[View in documentation](modeling_bark.py_docs.md)

### `sliding_window_len`

Occurrences: 4

Context: ...arse_generation_config.max_coarse_history         sliding_window_len = coarse_generation_config.sliding_window_len    ...

[View in documentation](modeling_bark.py_docs.md)

### `start_fill_idx`

Occurrences: 4

Context: ...t.shape[1] - max_fine_input_length])              start_fill_idx = min(                 [n_history + n_outer * max...

[View in documentation](modeling_bark.py_docs.md)

### `start_idx`

Occurrences: 4

Context: ...       for n_outer in range(n_loops):             start_idx = min([n_outer * max_fine_history_length, fine_in...

[View in documentation](modeling_bark.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: BarkConfig     supports_gradient_checkpointing = False     _supports_flash_attn = True      @pro...

[View in documentation](modeling_bark.py_docs.md)

### `suppress_tokens_logits_processor`

Occurrences: 2

Context: ...elf.config.output_vocab_size))         )          suppress_tokens_logits_processor = SuppressTokensLogitsProcessor(tokens_to_suppres...

[View in documentation](modeling_bark.py_docs.md)

### `target_dtype`

Occurrences: 3

Context: ...idx, {"cache_position": cache_position})          target_dtype = get_target_dtype(query, self)  # if the query i...

[View in documentation](modeling_bark.py_docs.md)

### `text_encoding_offset`

Occurrences: 1

Context: ...nput_ids = input_ids + semantic_generation_config.text_encoding_offset          if attention_mask is not None:          ...

[View in documentation](modeling_bark.py_docs.md)

### `text_pad_token`

Occurrences: 1

Context: ...ttention_mask).bool(), semantic_generation_config.text_pad_token)          if history_prompt is not None:         ...

[View in documentation](modeling_bark.py_docs.md)

### `tgt_len`

Occurrences: 2

Context: ...ttention_mask(attention_mask, input_embeds.dtype, tgt_len=1)          hidden_states = self.drop(input_embed...

[View in documentation](modeling_bark.py_docs.md)

### `tie_weights`

Occurrences: 2

Context: ...s embeddings afterwards if the model class has a `tie_weights()` method.          Arguments:             new_nu...

[View in documentation](modeling_bark.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...tput_embeddings() is not None and not self.config.tie_word_embeddings:             old_lm_head_list = self.get_output_e...

[View in documentation](modeling_bark.py_docs.md)

### `to_seq_length`

Occurrences: 4

Context: ...mask.view(batch_size, -1)                 # [bsz, to_seq_length] -> [bsz, 1, 1, to_seq_length]                 # ...

[View in documentation](modeling_bark.py_docs.md)

### `tokens_to_suppress`

Occurrences: 3

Context: ...         ],             dim=1,         )          tokens_to_suppress = list(             range(semantic_generation_con...

[View in documentation](modeling_bark.py_docs.md)

### `torch`

Occurrences: 107

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import functio...

[View in documentation](modeling_bark.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...umpy as np import torch from torch import nn from torch.nn import functional as F  from ...cache_utils impor...

[View in documentation](modeling_bark.py_docs.md)

### `torch_accelerator_module`

Occurrences: 2

Context: ...evice(f"{device_type}:{accelerator_id}")          torch_accelerator_module = getattr(torch, device_type)         if self.dev...

[View in documentation](modeling_bark.py_docs.md)

### `total_generated_len`

Occurrences: 4

Context: ...max_generated_len / sliding_window_len))          total_generated_len = 0          len_coarse_history = x_coarse.shape[...

[View in documentation](modeling_bark.py_docs.md)

### `transformers`

Occurrences: 4

Context: ....register_buffer("bias", bias)      # Copied from transformers.models.gpt_neo.modeling_gpt_neo.GPTNeoSelfAttenti...

[View in documentation](modeling_bark.py_docs.md)

### `transformers.models.gpt_neo.modeling_gpt_neo.GPTNeoSelfAttention._split_heads`

Occurrences: 1

Context: ....register_buffer("bias", bias)      # Copied from transformers.models.gpt_neo.modeling_gpt_neo.GPTNeoSelfAttention._split_heads     def _split_heads(self, tensor, num_heads, att...

[View in documentation](modeling_bark.py_docs.md)

### `typing`

Occurrences: 1

Context: ... BARK model."""  import math import warnings from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_bark.py_docs.md)

### `use_cache`

Occurrences: 21

Context: ..._mask=None,         past_key_values=None,         use_cache=False,         output_attentions=False,         c...

[View in documentation](modeling_bark.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          loss = None         if labels is not Non...

[View in documentation](modeling_bark.py_docs.md)

### `use_top_left_mask`

Occurrences: 1

Context: ...lf.dropout if self.training else 0.0,             use_top_left_mask=self._flash_attn_uses_top_left_mask,             ...

[View in documentation](modeling_bark.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ... matrix of the model if `new_num_tokens != config.vocab_size`.          Takes care of tying weights embeddings...

[View in documentation](modeling_bark.py_docs.md)

### `voice_preset`

Occurrences: 4

Context: ...       >>> # To add a voice preset, you can pass `voice_preset` to `BarkProcessor.__call__(...)`         >>> voi...

[View in documentation](modeling_bark.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_bark.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...se. """PyTorch BARK model."""  import math import warnings from typing import Optional, Union  import numpy ...

[View in documentation](modeling_bark.py_docs.md)

### `x_coarse`

Occurrences: 7

Context: ...ntic_output.shape[0]          x_semantic_history, x_coarse = self.preprocess_histories(             history_...

[View in documentation](modeling_bark.py_docs.md)

### `x_coarse_history`

Occurrences: 19

Context: ...rocessed semantic speaker prompt.             - **x_coarse_history** (`torch.FloatTensor`) -- Processed coarse speak...

[View in documentation](modeling_bark.py_docs.md)

### `x_fine_history`

Occurrences: 5

Context: ...       if history_prompt is not None:             x_fine_history = torch.repeat_interleave(history_prompt["fine_pr...

[View in documentation](modeling_bark.py_docs.md)

### `x_semantic_history`

Occurrences: 11

Context: ...      `tuple(torch.FloatTensor)`:             - **x_semantic_history** (`torch.FloatTensor` -- Processed semantic spea...

[View in documentation](modeling_bark.py_docs.md)

