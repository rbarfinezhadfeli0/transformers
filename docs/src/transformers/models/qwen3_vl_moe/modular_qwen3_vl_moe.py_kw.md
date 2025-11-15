# Keywords: modular_qwen3_vl_moe.py

**File**: `src/transformers/models/qwen3_vl_moe/modular_qwen3_vl_moe.py`
**Keywords extracted**: 173

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...configur...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, Qwen3VLMoeForConditionalGeneration          >>> ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...alLMOutputWithPast):     aux_loss: Optional[torch.FloatTensor] = None   class Qwen3VLMoeModel(Qwen3VLModel):   ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Image`

Occurrences: 1

Context: ...le:         ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...f forward(         self,         input_ids: torch.LongTensor = None,         attention_mask: Optional[torch.Te...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...yTorch Qwen3-VL-MOE model."""  from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 8

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Qwen3-VL-MOE model."""  from typing import Option...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLConfig`

Occurrences: 2

Context: ..., ) from ..qwen3_vl.configuration_qwen3_vl import Qwen3VLConfig, Qwen3VLVisionConfig from ..qwen3_vl.modeling_qwe...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeCausalLMOutputWithPast`

Occurrences: 2

Context: ...LMoeTextModel(Qwen3VLTextModel):     pass   class Qwen3VLMoeCausalLMOutputWithPast(Qwen3VLCausalLMOutputWithPast):     aux_loss: Opt...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeConfig`

Occurrences: 7

Context: ...ormers import Qwen3VLMoeForConditionalGeneration, Qwen3VLMoeConfig      >>> # Initializing a Qwen3VLMoe style config...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeForConditionalGeneration`

Occurrences: 8

Context: ....      ```python     >>> from transformers import Qwen3VLMoeForConditionalGeneration, Qwen3VLMoeConfig      >>> # Initializing a Qwen3...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Qwen3VLMoeModel`]. It is used to instantiate a     Qwen3-VL-MOE m...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoePreTrainedModel`

Occurrences: 2

Context: ...oderLayer(Qwen3MoeDecoderLayer):     pass   class Qwen3VLMoePreTrainedModel(Qwen3MoePreTrainedModel):     config: Qwen3VLMoeC...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextAttention`

Occurrences: 1

Context: ...router_indices)         return routed_out   class Qwen3VLMoeTextAttention(Qwen3VLTextAttention):     pass   class Qwen3VLMo...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextConfig`

Occurrences: 4

Context: ...)   logger = logging.get_logger(__name__)   class Qwen3VLMoeTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextDecoderLayer`

Occurrences: 2

Context: ...Attention(Qwen3VLTextAttention):     pass   class Qwen3VLMoeTextDecoderLayer(Qwen3MoeDecoderLayer):     pass   class Qwen3VLMo...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextExperts`

Occurrences: 3

Context: ...MoeTextRMSNorm(Qwen3MoeRMSNorm):     pass   class Qwen3VLMoeTextExperts(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Qwen3VLMoeTextModel`]. It is used to instantiate a     Qwen3-VL-MOE m...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextRMSNorm`

Occurrences: 1

Context: ...fig, "text_config": Qwen3VLMoeTextConfig}   class Qwen3VLMoeTextRMSNorm(Qwen3MoeRMSNorm):     pass   class Qwen3VLMoeText...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextSparseMoeBlock`

Occurrences: 1

Context: ...tes.sum(dim=0)         return next_states   class Qwen3VLMoeTextSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeVisionConfig`

Occurrences: 3

Context: ...embeddings=tie_word_embeddings, **kwargs)   class Qwen3VLMoeVisionConfig(Qwen3VLVisionConfig):     pass   class Qwen3VLMoe...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeVisionModel`

Occurrences: 2

Context: ...mal_(module.down_proj, mean=0.0, std=std)   class Qwen3VLMoeVisionModel(Qwen3VLVisionModel):     pass   class Qwen3VLMoeT...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `RopeParameters`

Occurrences: 3

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, logging from ..qwen3_moe.modeling_qwen3_moe impo...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, logging ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...3VLMoeVisionBlock"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `act_fn`

Occurrences: 3

Context: ...self.expert_dim, self.hidden_size)))         self.act_fn = ACT2FN[config.hidden_act]      def forward(    ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ... messages,             tokenize=True,             add_generation_prompt=True,             return_dict=True,             r...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...tion for inference         >>> inputs = processor.apply_chat_template(             messages,             tokenize=True,...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...nd output word embeddings should be tied.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `aux_loss`

Occurrences: 6

Context: ...utputWithPast(Qwen3VLCausalLMOutputWithPast):     aux_loss: Optional[torch.FloatTensor] = None   class Qwen3...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ... ```"""      model_type = "qwen3_vl_moe_text"     base_config_key = "text_config"     keys_to_ignore_at_inference =...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...sor parallel plan for base model `Qwen3VLMoe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s, generated_ids)         ]         >>> processor.batch_decode(generated_ids_trimmed, skip_special_tokens=True, ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ... Args:             hidden_states (torch.Tensor): (batch_size * token_num, hidden_size)             routing_wei...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...d_thw: Optional[torch.LongTensor] = None,         cache_position: Optional[torch.LongTensor] = None,         logit...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...(generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "A woman in a plaid shirt sits ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `current_state`

Occurrences: 2

Context: ...where(expert_mask[expert_idx[0]])                 current_state = hidden_states[token_idx]                 gate_u...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 5

Context: ...ut ratio for the attention probabilities.         decoder_sparse_step (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...d("Qwen/Qwen3-VL-30B-A3B-Instruct", dtype="auto", device_map="auto")         >>> processor = AutoProcessor.fro...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `down_proj`

Occurrences: 5

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `expert_dim`

Occurrences: 3

Context: ...elf.hidden_size = config.hidden_size         self.expert_dim = self.intermediate_size         self.gate_up_pro...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...       # are hit this time around                 expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `expert_idx`

Occurrences: 5

Context: ...k.sum(dim=(-1, -2)), 0).nonzero()             for expert_idx in expert_hit[:]:                 with torch.no_g...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `expert_mask`

Occurrences: 5

Context: ...            with torch.no_grad():                 expert_mask = torch.nn.functional.one_hot(router_indices, num...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `forward`

Occurrences: 3

Context: ... self.act_fn = ACT2FN[config.hidden_act]      def forward(         self, hidden_states: torch.Tensor, routi...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...   >>> model = Qwen3VLMoeForConditionalGeneration.from_pretrained("Qwen/Qwen3-VL-30B-A3B-Instruct", dtype="auto", d...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `gate_up`

Occurrences: 4

Context: ..._state = hidden_states[token_idx]                 gate_up = current_state @ self.gate_up_proj[expert_idx]  ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `gate_up_proj`

Occurrences: 4

Context: ....expert_dim = self.intermediate_size         self.gate_up_proj = nn.Parameter(torch.zeros(self.num_experts, self...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `gated_output`

Occurrences: 2

Context: ...te, up = gate_up.chunk(2, dim=-1)                 gated_output = up * self.act_fn(gate)                 out = ga...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...model.device)          >>> # Generate         >>> generated_ids = model.generate(**inputs, max_new_tokens=128)   ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `generated_ids_trimmed`

Occurrences: 2

Context: ...enerate(**inputs, max_new_tokens=128)         >>> generated_ids_trimmed = [             out_ids[len(in_ids) :] for in_ids...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...del,     Qwen3VLVisionModel, )   logger = logging.get_logger(__name__)   class Qwen3VLMoeTextConfig(PreTrained...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...      else:             std = getattr(self.config.get_text_config(), "initializer_range", 0.02)         if isinstan...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         head_dim (`int`, *optional*):             The dimension of...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...t is not specified, will default to `32`.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ...ds` passed when calling [`Qwen2MoeModel`]         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `hidden_states`

Occurrences: 29

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...=rope_theta)         rope_config_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `image_grid_thw`

Occurrences: 4

Context: ...deos: Optional[torch.FloatTensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         video...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...ect or dictionary of the vision backbone.         image_token_id (`int`, *optional*, defaults to 151655):         ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `in_ids`

Occurrences: 2

Context: ...generated_ids_trimmed = [             out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs.input_ids, ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...dx, expert_idx, None]                 next_states.index_add_(0, token_idx, weighted_output.to(hidden_states.dt...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 4

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Qwen2MoeModel`]         hi...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 5632):           ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...efaults to 16):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...moe_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parall...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ...Qwen3MoePreTrainedModel,     Qwen3MoeRMSNorm,     load_balancing_loss_func, ) from ..qwen3_vl.configuration_qwen3_vl import ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=128)         >>> generated_ids_trimmed = [       ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 128000):         ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `mlp_only_layers`

Occurrences: 6

Context: ...0):             Number of routed experts.         mlp_only_layers (`List[int]`, *optional*, defaults to `[]`):     ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "qwen3_vl_moe_text"     base_config_key = "text...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 5

Context: ...          The frequency of the MoE layer.         moe_intermediate_size (`int`, *optional*, defaults to 1408):           ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `mrope_interleaved`

Occurrences: 1

Context: ...g_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          # MoE arguments         self.decoder_...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          # MoE arguments ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `next_states`

Occurrences: 12

Context: ...idden_size)         if self.training:             next_states = torch.zeros_like(hidden_states, dtype=hidden_st...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...vice=hidden_states.device)             with torch.no_grad():                 expert_mask = torch.nn.functio...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 3

Context: ...perts(config)          # since all the models use norm_topk_prob, we don't need to have a extra check for it      ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...ask = torch.nn.functional.one_hot(router_indices, num_classes=self.num_experts)                 expert_mask = e...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `num_experts`

Occurrences: 18

Context: ...:             Number of selected experts.         num_experts (`int`, *optional*, defaults to 60):             ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 6

Context: ...  Intermediate size of the routed expert.         num_experts_per_tok (`int`, *optional*, defaults to 4):             N...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):             The temporal, heig...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...         The list contains layer index, from 0 to num_layers-1 if we have num_layers layers             If `ml...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `num_tokens`

Occurrences: 1

Context: ...= hidden_states.reshape(-1, self.hidden_size)  # (num_tokens, hidden_size)         if self.training:          ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `num_videos`

Occurrences: 1

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):             The temporal, heig...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...                expert_mask = torch.nn.functional.one_hot(router_indices, num_classes=self.num_experts)    ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...        >>> generated_ids_trimmed = [             out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs....

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `output_router_logits`

Occurrences: 1

Context: ...)          aux_loss = None         if kwargs.get("output_router_logits", False):             aux_loss = load_balancing_l...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `past_key_values`

Occurrences: 6

Context: ..."text_config"     keys_to_ignore_at_inference = ["past_key_values"]     # Default tensor parallel plan for base mod...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...abels: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Tensor] = None,         pixel_val...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `pixel_values_videos`

Occurrences: 3

Context: ...el_values: Optional[torch.Tensor] = None,         pixel_values_videos: Optional[torch.FloatTensor] = None,         imag...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `position_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `requests`

Occurrences: 1

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...          add_generation_prompt=True,             return_dict=True,             return_tensors="pt"         )  ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...t=True,             return_dict=True,             return_tensors="pt"         )         >>> inputs = inputs.to(mod...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `rope_deltas`

Occurrences: 2

Context: ...t_key_values=outputs.past_key_values,             rope_deltas=outputs.rope_deltas,         )   __all__ = [     ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ..._step` is used to determine the sparsity.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...size // num_attention_heads         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `routed_out`

Occurrences: 2

Context: ...reshape(batch_size, -1, self.hidden_size)         routed_out = self.experts(hidden_states, router_weights, rou...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 1

Context: ...:                 loss += self.config.text_config.router_aux_loss_coef * aux_loss.to(                     loss.device   ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `router_indices`

Occurrences: 6

Context: ...tes: torch.Tensor, routing_weights: torch.Tensor, router_indices: torch.Tensor     ) -> torch.Tensor:         """ ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `router_logits`

Occurrences: 5

Context: ...dden_states.reshape(-1, self.hidden_size)         router_logits = self.gate(hidden_states)         routing_weight...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `router_weights`

Occurrences: 2

Context: ...= routing_weights.to(router_logits.dtype)         router_weights = torch.zeros_like(router_logits).scatter_(1, rou...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `routing_weights`

Occurrences: 13

Context: ...rward(         self, hidden_states: torch.Tensor, routing_weights: torch.Tensor, router_indices: torch.Tensor     )...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...Moe`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...>>> processor.batch_decode(generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...g     ```"""      model_type = "qwen3_vl_moe"     sub_configs = {"vision_config": Qwen3VLMoeVisionConfig, "text...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...type = "qwen3_vl_moe_text"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 5

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ...     with torch.no_grad():                     _, token_idx = torch.where(expert_mask[expert_idx[0]])        ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `token_num`

Occurrences: 3

Context: ...      hidden_states (torch.Tensor): (batch_size * token_num, hidden_size)             routing_weights (torch....

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `top_k`

Occurrences: 4

Context: ..._indices (torch.Tensor): (batch_size * token_num, top_k)         Returns:             torch.Tensor       ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `torch`

Occurrences: 42

Context: ...l."""  from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...num_attention_heads`.      ```python     >>> from transformers import Qwen3VLMoeForConditionalGeneration, Qwen3V...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License. """PyTorch Qwen3-VL-MOE model."""  from typing import Optional, Union  import torch import torch...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `video_grid_thw`

Occurrences: 4

Context: ...d_thw: Optional[torch.LongTensor] = None,         video_grid_thw: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `video_token_id`

Occurrences: 1

Context: ...e token index to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 151656):         ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...bject or dictionary of the text backbone.         vision_config (`Union[PreTrainedConfig, dict]`,  *optional*, de...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `vision_end_token_id`

Occurrences: 1

Context: ...t token index to encode the image prompt.         vision_end_token_id (`int`, *optional*, defaults to 151653):         ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `vision_start_token_id`

Occurrences: 1

Context: ...o token index to encode the image prompt.         vision_start_token_id (`int`, *optional*, defaults to 151652):         ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 151936):         ...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `weighted_output`

Occurrences: 2

Context: ...tput @ self.down_proj[expert_idx]                 weighted_output = out[0] * routing_weights[token_idx, expert_idx,...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...if self.training:             next_states = torch.zeros_like(hidden_states, dtype=hidden_states.dtype, device=...

[View in documentation](modular_qwen3_vl_moe.py_docs.md)

