# Keywords: modeling_deepseek_vl.py

**File**: `src/transformers/models/deepseek_vl/modeling_deepseek_vl.py`
**Keywords extracted**: 101

---

## Keyword Index

### `AutoModel`

Occurrences: 3

Context: ...to_docstring, can_return_tuple from ..auto import AutoModel from .configuration_deepseek_vl import DeepseekVL...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `Cache`

Occurrences: 9

Context: ...import torch.nn as nn  from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `DeepseekVLAligner`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class DeepseekVLAligner(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `DeepseekVLBaseModelOutputWithPast`

Occurrences: 2

Context: ...to speed up sequential decoding).     """ ) class DeepseekVLBaseModelOutputWithPast(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `DeepseekVLCausalLMOutputWithPast`

Occurrences: 2

Context: ...odel (or autoregressive) outputs.     """ ) class DeepseekVLCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `DeepseekVLConfig`

Occurrences: 3

Context: ... AutoModel from .configuration_deepseek_vl import DeepseekVLConfig   @dataclass @auto_docstring(     custom_intro=""...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `DeepseekVLForConditionalGeneration`

Occurrences: 2

Context: ...l_values is not None else None,         )   class DeepseekVLForConditionalGeneration(DeepseekVLPreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `DeepseekVLModel`

Occurrences: 3

Context: ...buffer_assignment = False   @auto_docstring class DeepseekVLModel(DeepseekVLPreTrainedModel):     def __init__(self...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `DeepseekVLPreTrainedModel`

Occurrences: 4

Context: ...near2(x)         return x   @auto_docstring class DeepseekVLPreTrainedModel(PreTrainedModel):     config: DeepseekVLConfig   ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `FloatTensor`

Occurrences: 22

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import ModelOutput from ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...nt_checkpointing = True     _no_split_modules = ["LlamaDecoderLayer"]     _skip_keys_device_placement = ["past_key_va...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...t GenerationMixin from ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `Optional`

Occurrences: 29

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ... import ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto imp...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...pe[0] * image_features.shape[1]             raise ValueError(                 f"Image features and image token...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...one   class DeepseekVLAligner(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto import AutoModel fr...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: DeepseekVLConfig     base_model_prefix = "model"     input_modalities = ["image", "text"...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...nion  import torch import torch.nn as nn  from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...skip_keys_device_placement = ["past_key_values", "causal_mask"]     _supports_flash_attn = True     _supports_s...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `configuration_deepseek_vl`

Occurrences: 1

Context: ...n_return_tuple from ..auto import AutoModel from .configuration_deepseek_vl import DeepseekVLConfig   @dataclass @auto_docstr...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...eepseekVLConfig   @dataclass @auto_docstring(     custom_intro="""     Base class for DeepseekVL model's outputs...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions under the License.  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `deepseek_vl`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/deepseek_vl/modular_deepseek_vl.py. #               Do NOT ed...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}     output_modalities = "text"     _can_...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `forward`

Occurrences: 3

Context: ... = nn.Linear(out_features, out_features)      def forward(self, vision_encodings: torch.Tensor) -> torch.Te...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `from`

Occurrences: 13

Context: ...#           This file was automatically generated from src/transformers/models/deepseek_vl/modular_deeps...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...g = config          self.vision_model = AutoModel.from_config(config.vision_config)         self.aligner = Deep...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...nguage_model.set_input_embeddings(value)      def get_image_features(self, pixel_values):         image_embeds = self....

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...nal processing.         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...idden_state)         return image_embeds      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...m_config(config=config.text_config)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `hidden_states`

Occurrences: 8

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `image_attention_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             image_attention_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `image_embeds`

Occurrences: 7

Context: ...f get_image_features(self, pixel_values):         image_embeds = self.vision_model(pixel_values)         image_e...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `image_features`

Occurrences: 10

Context: ...rch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTensor     ):         """         Obt...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...      input) to speed up sequential decoding.     image_hidden_states (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `in_features`

Occurrences: 2

Context: ....__init__()         self.config = config          in_features = config.vision_config.hidden_size         out_fe...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...beds      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...pseekVLConfig     base_model_prefix = "model"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `inputs_embeds`

Occurrences: 27

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...ttention blocks and optionally if         `config.is_encoder_decoder=True` in the cross-attention blocks) that can be ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `language_model`

Occurrences: 7

Context: ...aligner = DeepseekVLAligner(config)          self.language_model = AutoModel.from_config(config=config.text_config...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...aseModelOutputWithPast(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `lm_output`

Occurrences: 5

Context: ...er(image_attention_mask, image_features)          lm_output = self.language_model(             inputs_embeds=...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `logits_to_keep`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(image_attention_mask, image_features)          lm...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...# Overwritten -- extra custom processing          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import ModelOutput from ...modeling_utils import ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...om ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `modular_deepseek_vl`

Occurrences: 2

Context: ...enerated from src/transformers/models/deepseek_vl/modular_deepseek_vl.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...k].numel() != image_features.numel():             n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `num_images`

Occurrences: 2

Context: ...the output of the image embeddings, `(batch_size, num_images,         sequence_length, hidden_size)`.         ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `out_features`

Occurrences: 4

Context: ...atures = config.vision_config.hidden_size         out_features = config.text_config.hidden_size          self.li...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...: "model.language_model.embed_tokens.weight"}     output_modalities = "text"     _can_compile_fullgraph = True      d...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `past_key_values`

Occurrences: 21

Context: ...tput of the last layer of the model.          If `past_key_values` is used only the last hidden-state of the sequen...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `pixel_values`

Occurrences: 12

Context: ...beddings(value)      def get_image_features(self, pixel_values):         image_embeds = self.vision_model(pixel_...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `post_init`

Occurrences: 2

Context: ... weights and apply final processing.         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         pixel_v...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `special_image_mask`

Occurrences: 9

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["LlamaDecoderLaye...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `text_config`

Occurrences: 5

Context: ..._config.hidden_size         out_features = config.text_config.hidden_size          self.linear1 = nn.Linear(in_...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `torch`

Occurrences: 41

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn  from ...cache_utils import...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ...cache_utils import Cache from ...g...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License.  from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...elf.config = config          in_features = config.vision_config.hidden_size         out_features = config.text_co...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `vision_encodings`

Occurrences: 2

Context: ...ut_features, out_features)      def forward(self, vision_encodings: torch.Tensor) -> torch.Tensor:         x = self....

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...onfig)         self.config = config          self.vision_model = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_deepseek_vl.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_deepseek_vl.py_docs.md)

