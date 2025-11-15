# Keywords: modeling_cohere2_vision.py

**File**: `src/transformers/models/cohere2_vision/modeling_cohere2_vision.py`
**Keywords extracted**: 121

---

## Keyword Index

### `AutoModel`

Occurrences: 3

Context: ...eric import check_model_inputs from ..auto import AutoModel from .configuration_cohere2_vision import Cohere2...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, Cohere2VisionForConditionalGeneration         >>...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 2

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `Cache`

Occurrences: 8

Context: ... from torch import nn  from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `Cohere2VisionCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class Cohere2VisionCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `Cohere2VisionConfig`

Occurrences: 5

Context: ...toModel from .configuration_cohere2_vision import Cohere2VisionConfig   class Cohere2VisionMultiModalProjector(nn.Modul...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `Cohere2VisionForConditionalGeneration`

Occurrences: 4

Context: ...on backbone and a language model.     """ ) class Cohere2VisionForConditionalGeneration(Cohere2VisionPreTrainedModel, GenerationMixin):  ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `Cohere2VisionModel`

Occurrences: 3

Context: ...without a language modeling head.     """ ) class Cohere2VisionModel(Cohere2VisionPreTrainedModel):     _checkpoint_co...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `Cohere2VisionModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class Cohere2VisionModelOutputWithPast(BaseModelOutputWithPast):     r"""     past_key_v...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `Cohere2VisionMultiModalProjector`

Occurrences: 2

Context: ...cohere2_vision import Cohere2VisionConfig   class Cohere2VisionMultiModalProjector(nn.Module):     def __init__(self, config: Cohere...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `Cohere2VisionPreTrainedModel`

Occurrences: 4

Context: ...torch.FloatTensor] = None   @auto_docstring class Cohere2VisionPreTrainedModel(PreTrainedModel):     config: Cohere2VisionConfig...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `CohereLabs`

Occurrences: 2

Context: ...   >>> processor = AutoProcessor.from_pretrained("CohereLabs/command-a-vision-07-2025", use_fast=True)        ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `DecoderLayer`

Occurrences: 1

Context: ..._can_record_outputs = {         "hidden_states": "DecoderLayer",         "attentions": "Attention",     }     ba...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...xin from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...uential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `torch.FloatTensor` of s...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ..._placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `Optional`

Occurrences: 26

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...thPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import chec...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...el() != image_features.numel():             raise ValueError(                 f"Image features and image token...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...ere2VisionMultiModalProjector(nn.Module):     def __init__(self, config: Cohere2VisionConfig):         super...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...template(         ...     messages, padding=True, add_generation_prompt=True, tokenize=True, return_dict=True, return_ten...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `alignment_intermediate_size`

Occurrences: 1

Context: ...le_factor         self.intermediate_size = config.alignment_intermediate_size         self.linear_1 = nn.Linear(             co...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ... },         ... ]          >>> inputs = processor.apply_chat_template(         ...     messages, padding=True, add_gene...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...er",         "attentions": "Attention",     }     base_model_prefix = "model"   @auto_docstring(     custom_intro="""...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...shuffle(self, image_features):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape  ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...Union  import torch from torch import nn  from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...args, auto_docstring from ...utils.generic import check_model_inputs from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...n hidden_states   @dataclass @auto_docstring(     custom_intro="""     Base class for Cohere2Vision outputs, wit...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ations under the License. from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...issions and # limitations under the License. from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...pretrained("CohereLabs/command-a-vision-07-2025", device_map="auto")          >>> messages = [         ...    ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ns = model.generate(**inputs, max_new_tokens=300, do_sample=True, temperature=0.3)         >>> processor.toke...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `downsample_factor`

Occurrences: 7

Context: ...nit__()         self.config = config         self.downsample_factor = config.downsample_factor         self.intermedi...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...    and are of shape `(num_patches, image_length, embed_dim)`).         """          image_features = self.vi...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...s_keys = {"lm_head.weight": "model.language_model.embed_tokens.weight"}      def __init__(self, config: Cohere2V...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         n...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `feature_dim`

Occurrences: 1

Context: ...ures):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape         height = width = i...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `forward`

Occurrences: 4

Context: ..., 2, 1, 3)         return image_features      def forward(self, image_features):         image_features = s...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `from`

Occurrences: 18

Context: ...#           This file was automatically generated from src/transformers/models/cohere2_vision/modular_co...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...t__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)          self.multi_modal_p...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...port torch          >>> processor = AutoProcessor.from_pretrained("CohereLabs/command-a-vision-07-2025", use_fast=T...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `gen_tokens`

Occurrences: 2

Context: ..."pt",         ... ).to(model.device)          >>> gen_tokens = model.generate(**inputs, max_new_tokens=300, do...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...elf):         return self.language_model      def get_image_features(self, pixel_values: torch.FloatTensor):         "...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...ig.text_config)         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...  self.model.set_input_embeddings(value)      def get_output_embeddings(self) -> nn.Module:         return self.lm_head  ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...e_feature)         return image_features      def get_placeholder_mask(         self, input_ids: torch.LongTensor, input...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...r_1 = nn.Linear(             config.vision_config.hidden_size * (config.downsample_factor**2), self.intermediat...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `hidden_states`

Occurrences: 14

Context: ...ures = self.pixel_shuffle(image_features)         hidden_states = self.linear_1(image_features)          # Split ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `image_features`

Occurrences: 35

Context: ...den_size, bias=True)      def pixel_shuffle(self, image_features):  # B, S, D         batch_size, seq_length, feat...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `image_length`

Occurrences: 1

Context: ...tches             and are of shape `(num_patches, image_length, embed_dim)`).         """          image_feature...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `image_sizes`

Occurrences: 3

Context: ...ts_to_keep: Union[int, torch.Tensor] = 0,         image_sizes: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...dings()(                 torch.tensor(self.config.image_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...ures      def get_placeholder_mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTens...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...rainedModel):     config: Cohere2VisionConfig     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ..._mask(         self, input_ids: torch.LongTensor, inputs_embeds: torch.FloatTensor, image_features: torch.FloatTe...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...le_factor = config.downsample_factor         self.intermediate_size = config.alignment_intermediate_size         self...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `language_model`

Occurrences: 9

Context: ...re2VisionMultiModalProjector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...)         selected_image_feature = image_features.last_hidden_state         image_features = self.multi_modal_project...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...onversion_mapping = {}     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         image_size...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          outp...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...        >>> gen_tokens = model.generate(**inputs, max_new_tokens=300, do_sample=True, temperature=0.3)         >>>...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `multi_modal_projector`

Occurrences: 4

Context: ...l.from_config(config.vision_config)          self.multi_modal_projector = Cohere2VisionMultiModalProjector(config)       ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `n_image_features`

Occurrences: 2

Context: ...s(inputs_embeds).to(inputs_embeds.device)         n_image_features = image_features.shape[0] * image_features.shape[...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `num_images`

Occurrences: 2

Context: ...      A `torch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hi...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...lues (`torch.FloatTensor]` of shape `(batch_size, num_patches, channels, height, width)`)                The te...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ... image_features = self.vision_tower(pixel_values, output_hidden_states=True)         selected_image_feature = image_feat...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...utWithPast(BaseModelOutputWithPast):     r"""     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `pixel_shuffle`

Occurrences: 2

Context: ...nfig.text_config.hidden_size, bias=True)      def pixel_shuffle(self, image_features):  # B, S, D         batch_s...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ....language_model      def get_image_features(self, pixel_values: torch.FloatTensor):         """         Obtains ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...odel.from_config(config.text_config)         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...=True, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt",         ... ).to(model...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ion_prompt=True, tokenize=True, return_dict=True, return_tensors="pt",         ... ).to(model.device)          >>>...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `selected_image_feature`

Occurrences: 2

Context: ...(pixel_values, output_hidden_states=True)         selected_image_feature = image_features.last_hidden_state         image_...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ..., image_features):  # B, S, D         batch_size, seq_length, feature_dim = image_features.shape         heigh...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ch.FloatTensor` of size `(batch_size, num_images, sequence_length, hidden_size)`.         image_hidden_states of th...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...decode(gen_tokens[0][inputs.input_ids.shape[1]:], skip_special_tokens=True)         ```"""         outputs = self.model...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `special_image_mask`

Occurrences: 11

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True     _skip_keys_device_placement = "past_ke...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...2 = nn.Linear(self.intermediate_size // 2, config.text_config.hidden_size, bias=True)      def pixel_shuffle(se...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `torch`

Occurrences: 40

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/cohere2_vision/modular_cohere2_vision.py. ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...pretrained("CohereLabs/command-a-vision-07-2025", use_fast=True)         >>> model = Cohere2VisionForConditi...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...    self.linear_1 = nn.Linear(             config.vision_config.hidden_size * (config.downsample_factor**2), self...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `vision_tower`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.vision_tower = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_cohere2_vision.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_cohere2_vision.py_docs.md)

