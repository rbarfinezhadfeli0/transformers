# Keywords: modeling_aya_vision.py

**File**: `src/transformers/models/aya_vision/modeling_aya_vision.py`
**Keywords extracted**: 130

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generati...

[View in documentation](modeling_aya_vision.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...eric import check_model_inputs from ..auto import AutoModel from .configuration_aya_vision import AyaVisionCo...

[View in documentation](modeling_aya_vision.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, AyaVisionForConditionalGeneration         >>> im...

[View in documentation](modeling_aya_vision.py_docs.md)

### `AyaVision`

Occurrences: 3

Context: ...ocstring(     custom_intro="""     Base class for AyaVision causal language model (or autoregressive) outputs...

[View in documentation](modeling_aya_vision.py_docs.md)

### `AyaVisionCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class AyaVisionCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_aya_vision.py_docs.md)

### `AyaVisionConfig`

Occurrences: 5

Context: ...t AutoModel from .configuration_aya_vision import AyaVisionConfig   class AyaVisionMultiModalProjector(nn.Module): ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `AyaVisionForConditionalGeneration`

Occurrences: 4

Context: ...on backbone and a language model.     """ ) class AyaVisionForConditionalGeneration(AyaVisionPreTrainedModel, GenerationMixin):     _...

[View in documentation](modeling_aya_vision.py_docs.md)

### `AyaVisionModel`

Occurrences: 3

Context: ...without a language modeling head.     """ ) class AyaVisionModel(AyaVisionPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_aya_vision.py_docs.md)

### `AyaVisionModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class AyaVisionModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_aya_vision.py_docs.md)

### `AyaVisionMultiModalProjector`

Occurrences: 2

Context: ...uration_aya_vision import AyaVisionConfig   class AyaVisionMultiModalProjector(nn.Module):     def __init__(self, config: AyaVis...

[View in documentation](modeling_aya_vision.py_docs.md)

### `AyaVisionPreTrainedModel`

Occurrences: 4

Context: ...    return image_features   @auto_docstring class AyaVisionPreTrainedModel(PreTrainedModel):     config: AyaVisionConfig    ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_aya_vision.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_aya_vision.py_docs.md)

### `DecoderLayer`

Occurrences: 1

Context: ..._can_record_outputs = {         "hidden_states": "DecoderLayer",         "attentions": "Attention",     }   @dat...

[View in documentation](modeling_aya_vision.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...tWithPast(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_aya_vision.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_aya_vision.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...hidden_size         )         self.layernorm = nn.LayerNorm(             config.vision_config.hidden_size * (...

[View in documentation](modeling_aya_vision.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_aya_vision.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_aya_vision.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_aya_vision.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...thPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_aya_vision.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_aya_vision.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_aya_vision.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_aya_vision.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...egy not in ["default", "full"]:             raise ValueError(f"Unexpected select feature strategy: {self.confi...

[View in documentation](modeling_aya_vision.py_docs.md)

### `__init__`

Occurrences: 6

Context: ... AyaVisionMultiModalProjector(nn.Module):     def __init__(self, config: AyaVisionConfig):         super()._...

[View in documentation](modeling_aya_vision.py_docs.md)

### `adapter_layer_norm_eps`

Occurrences: 1

Context: ..._size * (config.downsample_factor**2), eps=config.adapter_layer_norm_eps         )          self.linear_1 = nn.Linear(    ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...template(         ...     messages, padding=True, add_generation_prompt=True, tokenize=True, return_dict=True, return_ten...

[View in documentation](modeling_aya_vision.py_docs.md)

### `alignment_intermediate_size`

Occurrences: 4

Context: ...le_factor = config.downsample_factor         self.alignment_intermediate_size = getattr(             config, "alignment_interme...

[View in documentation](modeling_aya_vision.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...  }         ... ]          >>> inputs = processor.apply_chat_template(         ...     messages, padding=True, add_gene...

[View in documentation](modeling_aya_vision.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_aya_vision.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import ch...

[View in documentation](modeling_aya_vision.py_docs.md)

### `aya_vision`

Occurrences: 1

Context: ...omatically generated from src/transformers/models/aya_vision/modular_aya_vision.py. #               Do NOT edi...

[View in documentation](modeling_aya_vision.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...shuffle(self, image_features):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape  ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_aya_vision.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_aya_vision.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_aya_vision.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import check_model_inputs from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_aya_vision.py_docs.md)

### `configuration_aya_vision`

Occurrences: 1

Context: ...k_model_inputs from ..auto import AutoModel from .configuration_aya_vision import AyaVisionConfig   class AyaVisionMultiModa...

[View in documentation](modeling_aya_vision.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...tention",     }   @dataclass @auto_docstring(     custom_intro="""     Base class for AyaVision causal language ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions under the License.  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_aya_vision.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...tion.from_pretrained("CohereForAI/aya-vision-8b", device_map=torch_device)          >>> messages = [         ....

[View in documentation](modeling_aya_vision.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ns = model.generate(**inputs, max_new_tokens=300, do_sample=True, temperature=0.3)         >>> processor.toke...

[View in documentation](modeling_aya_vision.py_docs.md)

### `downsample_factor`

Occurrences: 8

Context: ...nit__()         self.config = config         self.downsample_factor = config.downsample_factor         self.alignment...

[View in documentation](modeling_aya_vision.py_docs.md)

### `each`

Occurrences: 3

Context: ... scores of the language modeling head (scores for each vocabulary token before SoftMax).     past_key_va...

[View in documentation](modeling_aya_vision.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...ature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature_layer = ( ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: AyaVisio...

[View in documentation](modeling_aya_vision.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_aya_vision.py_docs.md)

### `feature_dim`

Occurrences: 1

Context: ...ures):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape         height = width = i...

[View in documentation](modeling_aya_vision.py_docs.md)

### `forward`

Occurrences: 4

Context: ...nfig.text_config.hidden_size, bias=True)      def forward(self, image_features):         image_features = s...

[View in documentation](modeling_aya_vision.py_docs.md)

### `from`

Occurrences: 20

Context: ...#           This file was automatically generated from src/transformers/models/aya_vision/modular_aya_vi...

[View in documentation](modeling_aya_vision.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)          self.multi_modal_p...

[View in documentation](modeling_aya_vision.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... = "cuda:0"         >>> processor = AutoProcessor.from_pretrained("CohereForAI/aya-vision-8b", use_fast=True)      ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `gen_tokens`

Occurrences: 2

Context: ...evice         ... ).to(model.device)          >>> gen_tokens = model.generate(**inputs, max_new_tokens=300, do...

[View in documentation](modeling_aya_vision.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_aya_vision.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_aya_vision.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...ig.text_config)         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_aya_vision.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...e_feature)         return image_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_aya_vision.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ..."alignment_intermediate_size", config.text_config.hidden_size         )         self.layernorm = nn.LayerNorm( ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `hidden_states`

Occurrences: 16

Context: ...features = self.layernorm(image_features)         hidden_states = self.linear_1(image_features)          # Split ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `hs_pool`

Occurrences: 4

Context: ...ed_image_feature[:, 1:]         else:             hs_pool = [image_outputs.hidden_states[layer_idx] for lay...

[View in documentation](modeling_aya_vision.py_docs.md)

### `image_features`

Occurrences: 35

Context: ...ig.hidden_size, bias=True)      def forward(self, image_features):         image_features = self.pixel_shuffle(ima...

[View in documentation](modeling_aya_vision.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_aya_vision.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...or`): Image feature tensor of shape `(num_images, image_length, embed_dim)`).         """         vision_feature...

[View in documentation](modeling_aya_vision.py_docs.md)

### `image_outputs`

Occurrences: 3

Context: ...es=True) will save all the hidden states.         image_outputs = self.vision_tower(pixel_values, output_hidden_s...

[View in documentation](modeling_aya_vision.py_docs.md)

### `image_sizes`

Occurrences: 3

Context: ...ts_to_keep: Union[int, torch.Tensor] = 0,         image_sizes: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_aya_vision.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...ures      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_aya_vision.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...PreTrainedModel):     config: AyaVisionConfig     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_aya_vision.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_aya_vision.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_aya_vision.py_docs.md)

### `language_model`

Occurrences: 12

Context: ...AyaVisionMultiModalProjector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ... return AyaVisionModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modeling_aya_vision.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...           hs_pool = [image_outputs.hidden_states[layer_idx] for layer_idx in vision_feature_layer]          ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...multi_modal_projector",         r"^language_model.lm_head": "lm_head",     }     _tied_weights_keys = {"lm_...

[View in documentation](modeling_aya_vision.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         image_size...

[View in documentation](modeling_aya_vision.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_aya_vision.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modeling_aya_vision.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...        >>> gen_tokens = model.generate(**inputs, max_new_tokens=300, do_sample=True, temperature=0.3)         >>>...

[View in documentation](modeling_aya_vision.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_aya_vision.py_docs.md)

### `modular_aya_vision`

Occurrences: 2

Context: ...generated from src/transformers/models/aya_vision/modular_aya_vision.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_aya_vision.py_docs.md)

### `multi_modal_projector`

Occurrences: 6

Context: ...l.from_config(config.vision_config)          self.multi_modal_projector = AyaVisionMultiModalProjector(config)         se...

[View in documentation](modeling_aya_vision.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_aya_vision.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_aya_vision.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_aya_vision.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...e}         # this is not memory efficient at all (output_hidden_states=True) will save all the hidden states.         im...

[View in documentation](modeling_aya_vision.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...ointing = True     _skip_keys_device_placement = "past_key_values"      _supports_flash_attn = True     _supports_s...

[View in documentation](modeling_aya_vision.py_docs.md)

### `pixel_shuffle`

Occurrences: 2

Context: ...f, image_features):         image_features = self.pixel_shuffle(image_features)         image_features = self.lay...

[View in documentation](modeling_aya_vision.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...    def get_image_features(         self,         pixel_values: torch.FloatTensor,         vision_feature_layer:...

[View in documentation](modeling_aya_vision.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_aya_vision.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...odel.from_config(config.text_config)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_aya_vision.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_aya_vision.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_aya_vision.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...=True, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", device=torch_device   ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ion_prompt=True, tokenize=True, return_dict=True, return_tensors="pt", device=torch_device         ... ).to(model....

[View in documentation](modeling_aya_vision.py_docs.md)

### `selected_image_feature`

Occurrences: 5

Context: ...sinstance(vision_feature_layer, int):             selected_image_feature = image_outputs.hidden_states[vision_feature_laye...

[View in documentation](modeling_aya_vision.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ..., image_features):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape         heigh...

[View in documentation](modeling_aya_vision.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_aya_vision.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_aya_vision.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...decode(gen_tokens[0][inputs.input_ids.shape[1]:], skip_special_tokens=True)         ```"""         vision_feature_layer...

[View in documentation](modeling_aya_vision.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_aya_vision.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _skip_keys_device_placement = "past_ke...

[View in documentation](modeling_aya_vision.py_docs.md)

### `text_config`

Occurrences: 6

Context: ...    config, "alignment_intermediate_size", config.text_config.hidden_size         )         self.layernorm = nn...

[View in documentation](modeling_aya_vision.py_docs.md)

### `torch`

Occurrences: 41

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...lGeneration         >>> import torch          >>> torch_device = "cuda:0"         >>> processor = AutoProcessor....

[View in documentation](modeling_aya_vision.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/aya_vision/modular_aya_vision.py. #       ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License.  from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_aya_vision.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_aya_vision.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...ssor.from_pretrained("CohereForAI/aya-vision-8b", use_fast=True)         >>> model = AyaVisionForConditional...

[View in documentation](modeling_aya_vision.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...self.layernorm = nn.LayerNorm(             config.vision_config.hidden_size * (config.downsample_factor**2), eps=...

[View in documentation](modeling_aya_vision.py_docs.md)

### `vision_feature_layer`

Occurrences: 26

Context: ...         pixel_values: torch.FloatTensor,         vision_feature_layer: Optional[Union[int, list[int]]] = None,         ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 27

Context: ...: Optional[Union[int, list[int]]] = None,         vision_feature_select_strategy: Optional[str] = None,         **kwargs,     ):  ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `vision_tower`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_aya_vision.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_aya_vision.py_docs.md)

