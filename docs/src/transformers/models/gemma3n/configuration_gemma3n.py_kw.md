# Keywords: configuration_gemma3n.py

**File**: `src/transformers/models/gemma3n/configuration_gemma3n.py`
**Keywords extracted**: 143

---

## Keyword Index

### `AltUp`

Occurrences: 4

Context: ...           The index of the prediction from which AltUp will compute additional predictions or correct   ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ... the text backbone.         vision_config (`Union[AutoConfig, dict]`,  *optional*):             Custom vision ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `Gemma3nAudioConfig`

Occurrences: 12

Context: ...ity_pattern = activation_sparsity_pattern   class Gemma3nAudioConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_gemma3n.py_docs.md)

### `Gemma3nConfig`

Occurrences: 4

Context: ...p("label2id", None)         return output   class Gemma3nConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_gemma3n.py_docs.md)

### `Gemma3nForConditionalGeneration`

Occurrences: 4

Context: ...when converting `input_ids` to embeddings in the `Gemma3nForConditionalGeneration` model.         vocab_offset (`int`, *optional*, ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `Gemma3nTextConfig`

Occurrences: 15

Context: ...t   logger = logging.get_logger(__name__)   class Gemma3nTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_gemma3n.py_docs.md)

### `Gemma3nTextModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`Gemma3nTextModel`]. It is used to instantiate an     Gemma3nTextMo...

[View in documentation](configuration_gemma3n.py_docs.md)

### `Gemma3nVisionConfig`

Occurrences: 12

Context: ..._conv_stride_size = sscp_conv_stride_size   class Gemma3nVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_gemma3n.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_gemma3n.py_docs.md)

### `ImageNetInfo`

Occurrences: 2

Context: ...if is_timm_available():     from timm.data import ImageNetInfo, infer_imagenet_subset   logger = logging.get_log...

[View in documentation](configuration_gemma3n.py_docs.md)

### `MatFormer`

Occurrences: 1

Context: ...            Dimension of the MLP representations. MatFormer configurations may wish to provide a sequence of ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `MobileNet`

Occurrences: 1

Context: ...nfig, Gemma3nTextConfig      >>> # Initializing a MobileNet vision config, which is loaded from TIMM     >>> ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...tional, Union  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_gemma3n.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `Sequence`

Occurrences: 9

Context: ...ns under the License. from collections.abc import Sequence from typing import Any, Optional, Union  from ......

[View in documentation](configuration_gemma3n.py_docs.md)

### `TIMM`

Occurrences: 1

Context: ...g a MobileNet vision config, which is loaded from TIMM     >>> vision_config = Gemma3nVisionConfig()    ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `TimmWrapper`

Occurrences: 7

Context: ... to store the configuration for a timm backbone [`TimmWrapper`]. It is used to     instantiate an timm model mo...

[View in documentation](configuration_gemma3n.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...te_size)) != num_hidden_layers:             raise ValueError(                 "intermediate_size must have an ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...dden_states"], ["hidden_states"]),     }      def __init__(         self,         vocab_size: int = 262_400,...

[View in documentation](configuration_gemma3n.py_docs.md)

### `activation_sparsity_pattern`

Occurrences: 8

Context: ... in the Learned Augmented Residual Layer.         activation_sparsity_pattern (Sequence[float], *optional*):             The sp...

[View in documentation](configuration_gemma3n.py_docs.md)

### `altup_active_idx`

Occurrences: 5

Context: ... applying tanh softcapping on the logits.         altup_active_idx (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_gemma3n.py_docs.md)

### `altup_coef_clip`

Occurrences: 4

Context: ...compute additional predictions or correct         altup_coef_clip (`float`, *optional*, defaults to 120.0):        ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `altup_correct_scale`

Occurrences: 4

Context: ...diction or correction coefficient weight.         altup_correct_scale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `altup_num_inputs`

Occurrences: 4

Context: ...rrected prediction at `altup_active_idx`.         altup_num_inputs (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_gemma3n.py_docs.md)

### `as_dict`

Occurrences: 1

Context: ...el_descriptions = dataset_info.label_descriptions(as_dict=True)                 label_names = [label_descri...

[View in documentation](configuration_gemma3n.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_gemma3n.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_gemma3n.py_docs.md)

### `audio_config`

Occurrences: 13

Context: ...            Custom vision config or dict.         audio_config (`Union[AutoConfig, dict]`,  *optional*):        ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `audio_soft_tokens_per_image`

Occurrences: 4

Context: ...             Custom audio config or dict.         audio_soft_tokens_per_image (`int`, *optional*, defaults to 188):            ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `audio_token_id`

Occurrences: 4

Context: ...dio token index to wrap the audio prompt.         audio_token_id (`int`, *optional*, defaults to 262273):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_gemma3n.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_gemma3n.py_docs.md)

### `boa_token_id`

Occurrences: 4

Context: ...e token index to encode the image prompt.         boa_token_id (`int`, *optional*, defaults to 256000):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `boi_token_id`

Occurrences: 4

Context: ...     The number of soft tokens per image.         boi_token_id (`int`, *optional*, defaults to 255999):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...o 1):             End of stream token id.         bos_token_id (`int`, *optional*, defaults to 2):             B...

[View in documentation](configuration_gemma3n.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Sequence from typing import Any, Optional,...

[View in documentation](configuration_gemma3n.py_docs.md)

### `conf_attention_chunk_size`

Occurrences: 4

Context: ...tabilize extremely large gradient values.         conf_attention_chunk_size (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `conf_attention_context_left`

Occurrences: 4

Context: ...f the             Universal Speech Model.         conf_attention_context_left (`int`, *optional*, defaults to 13):             ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `conf_attention_context_right`

Occurrences: 4

Context: ...f the             Universal Speech Model.         conf_attention_context_right (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_gemma3n.py_docs.md)

### `conf_attention_logit_cap`

Occurrences: 4

Context: ...f the             Universal Speech Model.         conf_attention_logit_cap (`float`, *optional*, defaults to 50.0):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `conf_conv_kernel_size`

Occurrences: 4

Context: ...f the             Universal Speech Model.         conf_conv_kernel_size (`int`, *optional*, defaults to 5):             C...

[View in documentation](configuration_gemma3n.py_docs.md)

### `conf_num_attention_heads`

Occurrences: 4

Context: ...f the             Universal Speech Model.         conf_num_attention_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_gemma3n.py_docs.md)

### `conf_num_hidden_layers`

Occurrences: 4

Context: ...f the             Universal Speech Model.         conf_num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `conf_reduction_factor`

Occurrences: 4

Context: ...f the             Universal Speech Model.         conf_reduction_factor (`int`, *optional*, defaults to 4):             R...

[View in documentation](configuration_gemma3n.py_docs.md)

### `conf_residual_weight`

Occurrences: 4

Context: ...f the             Universal Speech Model.         conf_residual_weight (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `config_dict`

Occurrences: 9

Context: ...*kwargs)      @classmethod     def from_dict(cls, config_dict: dict[str, Any], **kwargs):         label_names =...

[View in documentation](configuration_gemma3n.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... from typing import Any, Optional, Union  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_gemma3n.py_docs.md)

### `correct_output_scale`

Occurrences: 1

Context: ...to `True`):             If True, apply the `AltUp.correct_output_scale` to the corrected prediction at `altup_active_idx...

[View in documentation](configuration_gemma3n.py_docs.md)

### `dataset_info`

Occurrences: 3

Context: ...)             if imagenet_subset:                 dataset_info = ImageNetInfo(imagenet_subset)                 s...

[View in documentation](configuration_gemma3n.py_docs.md)

### `do_pooling`

Occurrences: 6

Context: ...zer for initializing all weight matrices.         do_pooling (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_gemma3n.py_docs.md)

### `eoa_token_id`

Occurrences: 4

Context: ...dio token index to wrap the audio prompt.         eoa_token_id (`int`, *optional*, defaults to 262272):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `eoi_token_id`

Occurrences: 4

Context: ...age token index to wrap the image prompt.         eoi_token_id (`int`, *optional*, defaults to 262144):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...ults to 0):             Padding token id.         eos_token_id (`int`, *optional*, defaults to 1):             E...

[View in documentation](configuration_gemma3n.py_docs.md)

### `final_logit_softcapping`

Occurrences: 4

Context: ...             be a "full_attention" layer.         final_logit_softcapping (`float`, *optional*, defaults to 30.0):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...er().__init__(**kwargs)      @classmethod     def from_dict(cls, config_dict: dict[str, Any], **kwargs):     ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `full_attention`

Occurrences: 5

Context: ...yer as either "sliding_attention" or             "full_attention". If not provided, `layer_types` will de inferred...

[View in documentation](configuration_gemma3n.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_gemma3n.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 4

Context: ...n (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](configuration_gemma3n.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...NetInfo, infer_imagenet_subset   logger = logging.get_logger(__name__)   class Gemma3nTextConfig(PreTrainedCon...

[View in documentation](configuration_gemma3n.py_docs.md)

### `gradient_clipping`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         gradient_clipping (`float`, *optional*, defaults to 10000000000.0):...

[View in documentation](configuration_gemma3n.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...d, will default to `num_attention_heads`.         head_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `hidden_activation`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_activation (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_gemma3n.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...ngs that augment the standard embeddings.         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `hidden_size_per_layer_input`

Occurrences: 4

Context: ... Dimension of the hidden representations.         hidden_size_per_layer_input (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...age token index to wrap the image prompt.         image_token_id (`int`, *optional*, defaults to 262145):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `imagenet_subset`

Occurrences: 3

Context: ...     requires_backends(cls, ["timm"])             imagenet_subset = infer_imagenet_subset(config_dict)             ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `infer_imagenet_subset`

Occurrences: 2

Context: ...ilable():     from timm.data import ImageNetInfo, infer_imagenet_subset   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_gemma3n.py_docs.md)

### `initializer_range`

Occurrences: 14

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `input_feat_size`

Occurrences: 4

Context: ...mma3nMultimodalEmbedder.embedding` table.         input_feat_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_gemma3n.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_gemma3n.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`Gemma3nTextModel`]        ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `intermediate_size`

Occurrences: 12

Context: ...epresentations for per-layer emebeddings.         intermediate_size (`int` or `Sequence[int]`, *optional*, defaults t...

[View in documentation](configuration_gemma3n.py_docs.md)

### `intsize_len`

Occurrences: 2

Context: ...  if isinstance(intermediate_size, Sequence) and (intsize_len := len(intermediate_size)) != num_hidden_layers: ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `is_custom_model`

Occurrences: 3

Context: ...el_names = config_dict.get("label_names")         is_custom_model = "num_labels" in kwargs or "id2label" in kwargs ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, d...

[View in documentation](configuration_gemma3n.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import is_timm_available, logging, requires_backends   if is_timm_availabl...

[View in documentation](configuration_gemma3n.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_gemma3n.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 2):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_gemma3n.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ... ```     """      model_type = "gemma3n_text"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = { ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `label_descriptions`

Occurrences: 3

Context: ...sets = dataset_info.label_names()                 label_descriptions = dataset_info.label_descriptions(as_dict=True)  ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `label_names`

Occurrences: 11

Context: ..., config_dict: dict[str, Any], **kwargs):         label_names = config_dict.get("label_names")         is_custo...

[View in documentation](configuration_gemma3n.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...alse`):             Whether to do pooling for the last_hidden_state in `TimmWrapper` or not.         architecture (`s...

[View in documentation](configuration_gemma3n.py_docs.md)

### `laurel_rank`

Occurrences: 4

Context: ...ttern size (see `layer_types` parameter).         laurel_rank (int, *optional*, defaults to 64):             Th...

[View in documentation](configuration_gemma3n.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_gemma3n.py_docs.md)

### `layer_types`

Occurrences: 11

Context: ...ng window used by local attention layers.         layer_types (`Optional`, *optional*):             A sequence ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `len_asp`

Occurrences: 2

Context: ...m_hidden_layers - num_sparse_layers)          if (len_asp := len(activation_sparsity_pattern)) != num_hidde...

[View in documentation](configuration_gemma3n.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...`"gelu"`             activation function.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `model_args`

Occurrences: 4

Context: ...144,         rms_norm_eps: float = 1e-06,         model_args: Optional[dict] = None,         **kwargs,     ): ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...configuration = model.config     ```     """      model_type = "gemma3n_text"     keys_to_ignore_at_inference ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_gemma3n.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...hidden layers in the Transformer decoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_gemma3n.py_docs.md)

### `num_classes`

Occurrences: 7

Context: ...el2id"] = None          # timm config stores the `num_classes` attribute in both the root of config and in the ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `num_hidden_layers`

Occurrences: 15

Context: ...uch cases,             `len(intermediate_size) == num_hidden_layers`.         num_hidden_layers (`int`, *optional*, d...

[View in documentation](configuration_gemma3n.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_gemma3n.py_docs.md)

### `num_kv_shared_layers`

Occurrences: 5

Context: ... should be make given the input sequence.         num_kv_shared_layers (`int`, *optional*, defaults to 15):             ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `num_labels`

Occurrences: 6

Context: ...ict.get("label_names")         is_custom_model = "num_labels" in kwargs or "id2label" in kwargs          # if ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `num_labels_in_dict`

Occurrences: 2

Context: ...n_kwargs = kwargs.pop("num_labels", None)         num_labels_in_dict = config_dict.pop("num_classes", None)          #...

[View in documentation](configuration_gemma3n.py_docs.md)

### `num_labels_in_kwargs`

Occurrences: 2

Context: ...      # and to avoid duplicate attributes         num_labels_in_kwargs = kwargs.pop("num_labels", None)         num_labe...

[View in documentation](configuration_gemma3n.py_docs.md)

### `num_sparse_layers`

Occurrences: 3

Context: ... activation_sparsity_pattern is None:             num_sparse_layers = 10 if num_hidden_layers > 10 else 0            ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_gemma3n.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         pad_token_id (`int`, *optional*, defaults to 0):             P...

[View in documentation](configuration_gemma3n.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...gemma3n_text"     keys_to_ignore_at_inference = ["past_key_values"]     base_model_tp_plan = {         "layers.*.se...

[View in documentation](configuration_gemma3n.py_docs.md)

### `pretrained_cfg`

Occurrences: 5

Context: ... attribute in both the root of config and in the "pretrained_cfg" dict.         # We are removing these attributes...

[View in documentation](configuration_gemma3n.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_gemma3n.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ... from ...utils import is_timm_available, logging, requires_backends   if is_timm_available():     from timm.data impo...

[View in documentation](configuration_gemma3n.py_docs.md)

### `rms_norm_eps`

Occurrences: 12

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import is_...

[View in documentation](configuration_gemma3n.py_docs.md)

### `rope_local_base_freq`

Occurrences: 3

Context: ...eta = kwargs.get("rope_theta", 1000000.0)         rope_local_base_freq = kwargs.get("rope_local_base_freq", 100000.0)   ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...            Beginning of stream token id.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_gemma3n.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...f.layer_types = layer_types         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_gemma3n.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...es"]     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_gemma3n.py_docs.md)

### `sliding_attention`

Occurrences: 4

Context: ...ning the attention type for that layer as either "sliding_attention" or             "full_attention". If not provided...

[View in documentation](configuration_gemma3n.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         sliding_window (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `sscp_conv_channel_size`

Occurrences: 4

Context: ...f the             Universal Speech Model.         sscp_conv_channel_size (`tuple(int, int)`, *optional*, defaults to `(128...

[View in documentation](configuration_gemma3n.py_docs.md)

### `sscp_conv_group_norm_eps`

Occurrences: 4

Context: ...") section of the Universal Speech Model.         sscp_conv_group_norm_eps (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `sscp_conv_kernel_size`

Occurrences: 4

Context: ...") section of the Universal Speech Model.         sscp_conv_kernel_size (`tuple(tuple(int, int), tuple(int, int))`, *opti...

[View in documentation](configuration_gemma3n.py_docs.md)

### `sscp_conv_stride_size`

Occurrences: 4

Context: ...  corresponds to the frequency dimension.         sscp_conv_stride_size (`tuple(tuple(int, int), tuple(int, int))`, *opti...

[View in documentation](configuration_gemma3n.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import is_timm_available, logging, ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...config     ```"""      model_type = "gemma3n"     sub_configs = {         "text_config": Gemma3nTextConfig,    ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         text_config (`Union[Gemma3nTextConfig, dict]`, *optional*):  ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `timm.data`

Occurrences: 1

Context: ...uires_backends   if is_timm_available():     from timm.data import ImageNetInfo, infer_imagenet_subset   logg...

[View in documentation](configuration_gemma3n.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...super().from_dict(config_dict, **kwargs)      def to_dict(self) -> dict[str, Any]:         output = super()...

[View in documentation](configuration_gemma3n.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...   This file was automatically generated from src/transformers/models/gemma3n/modular_gemma3n.py. #             ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 3

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_gemma3n.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. from collections.abc import Sequence from typing import Any, Optional, Union  from ...configuratio...

[View in documentation](configuration_gemma3n.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_gemma3n.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_gemma3n.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...  The config object of the text backbone.         vision_config (`Union[AutoConfig, dict]`,  *optional*):        ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `vision_soft_tokens_per_image`

Occurrences: 4

Context: ...The number of soft tokens per audio clip.         vision_soft_tokens_per_image (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `vocab_offset`

Occurrences: 8

Context: ... `Gemma3nForConditionalGeneration` model.         vocab_offset (`int`, *optional*, defaults to 262272):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 262400):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `vocab_size_per_layer_input`

Occurrences: 4

Context: ... passed when calling [`Gemma3nTextModel`]         vocab_size_per_layer_input (`int`, *optional*, defaults to 262144):         ...

[View in documentation](configuration_gemma3n.py_docs.md)

### `which`

Occurrences: 2

Context: ... 0):             The index of the prediction from which AltUp will compute additional predictions or corr...

[View in documentation](configuration_gemma3n.py_docs.md)

