# Keywords: modular_instructblipvideo.py

**File**: `src/transformers/models/instructblipvideo/modular_instructblipvideo.py`
**Keywords extracted**: 144

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class I...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...k from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...fig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...models.auto.modeling_auto import MODEL_FO...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `FloatTensor`

Occurrences: 15

Context: ...orward(         self,         pixel_values: torch.FloatTensor,         qformer_input_ids: torch.FloatTensor,   ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InputContainer`

Occurrences: 1

Context: ...       ...         container (`av.container.input.InputContainer`): PyAV container.         ...         indices (`...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipForConditionalGeneration`

Occurrences: 2

Context: ...s.instructblip.modeling_instructblip import (     InstructBlipForConditionalGeneration,     InstructBlipForConditionalGenerationModelOut...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipForConditionalGenerationModelOutput`

Occurrences: 2

Context: ...t (     InstructBlipForConditionalGeneration,     InstructBlipForConditionalGenerationModelOutput,     InstructBlipModel,     InstructBlipPreTraine...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipModel`

Occurrences: 2

Context: ...tructBlipForConditionalGenerationModelOutput,     InstructBlipModel,     InstructBlipPreTrainedModel,     InstructBli...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipPreTrainedModel`

Occurrences: 2

Context: ...GenerationModelOutput,     InstructBlipModel,     InstructBlipPreTrainedModel,     InstructBlipQFormerModel,     InstructBlipVi...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVideoConfig`

Occurrences: 8

Context: ...nfig(InstructBlipQFormerConfig):     pass   class InstructBlipVideoConfig(PreTrainedConfig):     r"""     [`InstructBlipVid...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVideoForConditionalGeneration`

Occurrences: 8

Context: ...ation class to store the configuration of a     [`InstructBlipVideoForConditionalGeneration`]. It is used to instantiate a Instructblipvideo ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVideoForConditionalGenerationModelOutput`

Occurrences: 5

Context: ...Model(InstructBlipQFormerModel):     pass   class InstructBlipVideoForConditionalGenerationModelOutput(InstructBlipForConditionalGenerationModelOutput):...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVideoModel`

Occurrences: 2

Context: ...nditionalGenerationModelOutput):     pass   class InstructBlipVideoModel(InstructBlipModel):     def forward(         self...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVideoPreTrainedModel`

Occurrences: 2

Context: ...= 0.02         super().__init__(**kwargs)   class InstructBlipVideoPreTrainedModel(InstructBlipPreTrainedModel):     input_modalitie...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVideoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import InstructBlipVideoProcessor, InstructBlipVideoForConditionalGeneration       ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVideoQFormerConfig`

Occurrences: 10

Context: ...onfig(InstructBlipVisionConfig):     pass   class InstructBlipVideoQFormerConfig(InstructBlipQFormerConfig):     pass   class Inst...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVideoQFormerModel`

Occurrences: 2

Context: ...ionModel):     input_modalities = "video"   class InstructBlipVideoQFormerModel(InstructBlipQFormerModel):     pass   class Instr...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVideoVisionConfig`

Occurrences: 10

Context: ...g   logger = logging.get_logger(__name__)   class InstructBlipVideoVisionConfig(InstructBlipVisionConfig):     pass   class Instr...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVideoVisionModel`

Occurrences: 2

Context: ...     input_modalities = ["video", "text"]   class InstructBlipVideoVisionModel(InstructBlipVisionModel):     input_modalities = ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVisionConfig`

Occurrences: 2

Context: ...tblip import (     InstructBlipQFormerConfig,     InstructBlipVisionConfig, ) from transformers.models.instructblip.modeling...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `InstructBlipVisionModel`

Occurrences: 2

Context: ...reTrainedModel,     InstructBlipQFormerModel,     InstructBlipVisionModel,     TransformersKwargs, )  from ...configuration...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `LongTensor`

Occurrences: 25

Context: ...r,         qformer_attention_mask: Optional[torch.LongTensor] = None,         input_ids: Optional[torch.FloatT...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `MODEL_FOR_CAUSAL_LM_MAPPING_NAMES`

Occurrences: 2

Context: ...onKwargs from ...models.auto.modeling_auto import MODEL_FOR_CAUSAL_LM_MAPPING_NAMES from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...imitations under the License.  from typing import Optional, Union  import torch  from transformers.models.in...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...mersKwargs, )  from ...configuration_utils import PreTrainedConfig from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...lipQFormerModel,     InstructBlipVisionModel,     TransformersKwargs, )  from ...configuration_utils import PreTrained...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..._LM_MAPPING_NAMES from ...processing_utils import Unpack from ...utils import logging from ..auto import C...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...g": InstructBlipVideoVisionConfig,     }      def __init__(         self,         vision_config=None,       ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `attention_mask`

Occurrences: 22

Context: ..._ids: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ... ```"""      model_type = "instructblipvideo"     attribute_map = {         "video_token_id": "video_token_index"...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...     ... )         >>> generated_text = processor.batch_decode(outputs, skip_special_tokens=True)[0].strip()    ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...batch it back (video has frames=4 always)         batch_size, frames, channel, height, width = pixel_values.sh...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ..._tokens = video_tokens + [self.config.text_config.bos_token_id]                 input_ids = torch.tensor([start_...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `configuration_instructblip`

Occurrences: 1

Context: ...port torch  from transformers.models.instructblip.configuration_instructblip import (     InstructBlipQFormerConfig,     Instr...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ipVisionModel,     TransformersKwargs, )  from ...configuration_utils import PreTrainedConfig from ...modeling_flash_at...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `decoder_attention_mask`

Occurrences: 6

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `decoder_input_ids`

Occurrences: 6

Context: ..._mask: Optional[torch.LongTensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...m_pretrained("Salesforce/instructblip-vicuna-7b", device_map="auto")         >>> processor = InstructBlipVideo...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...nerate(         ...     **inputs,         ...     do_sample=False,         ...     num_beams=5,         ...  ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `eating_spaghetti`

Occurrences: 1

Context: ... ...       repo_id="nielsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset"         ... )         >...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `encoder_attention_mask`

Occurrences: 2

Context: ...  encoder_hidden_states=image_embeds,             encoder_attention_mask=image_attention_mask,             output_attentio...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `encoder_hidden_size`

Occurrences: 1

Context: ...x = video_token_index         self.qformer_config.encoder_hidden_size = self.vision_config.hidden_size         self.use...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ...           query_embeds=query_tokens,             encoder_hidden_states=image_embeds,             encoder_attention_mask=...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `end_index`

Occurrences: 2

Context: ... ...     start_index = indices[0]         ...     end_index = indices[-1]         ...     for i, frame in enu...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         l...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `file_path`

Occurrences: 2

Context: ..."Salesforce/instructblip-vicuna-7b")          >>> file_path = hf_hub_download(         ...       repo_id="nie...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `forward`

Occurrences: 6

Context: ...nstructBlipVideoModel(InstructBlipModel):     def forward(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...model = InstructBlipVideoForConditionalGeneration.from_pretrained("Salesforce/instructblip-vicuna-7b", device_map="...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `generate`

Occurrences: 4

Context: ...t").to(model.device)          >>> outputs = model.generate(         ...     **inputs,         ...     do_sam...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `generate_kwargs`

Occurrences: 2

Context: ...interpolate_pos_encoding: bool = False,         **generate_kwargs,     ) -> torch.LongTensor:         r"""         ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...    length_penalty=1.0,         ... )         >>> generated_text = processor.batch_decode(outputs, skip_special_to...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `get_image_features`

Occurrences: 1

Context: ..._inputs      # Model supports only videos     def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `get_input_embeddings`

Occurrences: 5

Context: ...:             inputs_embeds = self.language_model.get_input_embeddings()(input_ids)             special_image_mask = inp...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class InstructBlipVideoVisionConfig(I...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...ional[bool] = False,     ):         pass      def get_placeholder_mask(self, input_ids: torch.LongTensor, inputs_embeds:...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `get_video_features`

Occurrences: 3

Context: ...on(InstructBlipForConditionalGeneration):     def get_video_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `hf_device_map`

Occurrences: 1

Context: ...m_captions.         """         if hasattr(self, "hf_device_map"):             # preprocess for `accelerate`     ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...ort torch         >>> from huggingface_hub import hf_hub_download         >>> import av         >>> import numpy as...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...r_config.encoder_hidden_size = self.vision_config.hidden_size         self.use_decoder_only_language_model = se...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...eration         >>> import torch         >>> from huggingface_hub import hf_hub_download         >>> import av     ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `image_attention_mask`

Occurrences: 4

Context: ... the image embeddings for cross-attention         image_attention_mask = torch.ones(image_embeds.size()[:-1], dtype=torc...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `image_embeds`

Occurrences: 12

Context: ...oding=interpolate_pos_encoding,         )         image_embeds = vision_outputs[0]          # step 2: forward th...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The tensors corre...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...in MODEL_FOR_CAUSAL_LM_MAPPING_NAMES         self.initializer_factor = 1.0         self.initializer_range = 0.02      ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...       self.initializer_factor = 1.0         self.initializer_range = 0.02         super().__init__(**kwargs)   class...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ..._mask: Optional[torch.LongTensor] = None,         input_ids: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...PreTrainedModel(InstructBlipPreTrainedModel):     input_modalities = ["video", "text"]   class InstructBlipVideoVisi...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `inputs_embeds`

Occurrences: 46

Context: ..._mask: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 14

Context: ...      return_dict: Optional[bool] = None,         interpolate_pos_encoding: bool = False,         use_cache: Optional[bool] ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...n_mask}         if not self.language_model.config.is_encoder_decoder:             inputs["input_ids"] = input_ids     ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `language_model`

Occurrences: 7

Context: ..._embeds is None:             inputs_embeds = self.language_model.get_input_embeddings()(input_ids)             spe...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `language_model_inputs`

Occurrences: 19

Context: ...ioned on the query outputs and the prompt         language_model_inputs = self.language_projection(query_output)         ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `language_model_outputs`

Occurrences: 2

Context: ...       qformer_outputs=query_outputs,             language_model_outputs=outputs,         )   class InstructBlipVideoForCo...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `language_projection`

Occurrences: 2

Context: ...d the prompt         language_model_inputs = self.language_projection(query_output)          # unbatch inputs back, eac...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `length_penalty`

Occurrences: 1

Context: ...  ...     repetition_penalty=1.5,         ...     length_penalty=1.0,         ... )         >>> generated_text = p...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...f labels is not None:                 loss = self.loss_function(                     logits=logits, labels=labels...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `masked_scatter`

Occurrences: 3

Context: ...beds.dtype)         inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, language_model_inputs)       ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...lse,         ...     num_beams=5,         ...     max_length=256,         ...     repetition_penalty=1.5,     ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `model_type`

Occurrences: 3

Context: ..._config, text_config=text_config)     ```"""      model_type = "instructblipvideo"     attribute_map = {      ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...s import FlashAttentionKwargs from ...models.auto.modeling_auto import MODEL_FOR_CAUSAL_LM_MAPPING_NAMES from ......

[View in documentation](modular_instructblipvideo.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...models.auto.m...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `modeling_instructblip`

Occurrences: 1

Context: ...onConfig, ) from transformers.models.instructblip.modeling_instructblip import (     InstructBlipForConditionalGeneration...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...uage_model_outputs=outputs,         )      @torch.no_grad()     def generate(         self,         pixel_v...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...         ...     do_sample=False,         ...     num_beams=5,         ...     max_length=256,         ...   ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `num_captions`

Occurrences: 1

Context: ... (list): A list of strings of length batch_size * num_captions.         """         if hasattr(self, "hf_device_...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The t...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `num_frames`

Occurrences: 2

Context: ...np.ndarray): np array of decoded frames of shape (num_frames, height, width, 3).         ...     '''         ....

[View in documentation](modular_instructblipvideo.py_docs.md)

### `num_query_tokens`

Occurrences: 9

Context: ...d to initialize any [`PreTrainedConfig`].         num_query_tokens (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...download         >>> import av         >>> import numpy as np          >>> def read_video_pyav(container,...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `ones_like`

Occurrences: 5

Context: ... None:             qformer_attention_mask = torch.ones_like(qformer_input_ids)          qformer_input_ids = q...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...ts_embeds: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ...lipModel):     def forward(         self,         pixel_values: torch.FloatTensor,         qformer_input_ids: to...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... import MODEL_FOR_CAUSAL_LM_MAPPING_NAMES from ...processing_utils import Unpack from ...utils import logging from ....

[View in documentation](modular_instructblipvideo.py_docs.md)

### `qformer_attention_mask`

Occurrences: 25

Context: ...    qformer_input_ids: torch.FloatTensor,         qformer_attention_mask: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `qformer_config`

Occurrences: 15

Context: ...ialize [`InstructBlipVideoVisionConfig`].         qformer_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `qformer_input_ids`

Occurrences: 19

Context: ...         pixel_values: torch.FloatTensor,         qformer_input_ids: torch.FloatTensor,         qformer_attention_mas...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `qformer_outputs`

Occurrences: 2

Context: ...       vision_outputs=vision_outputs,             qformer_outputs=query_outputs,             language_model_outputs...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `query_attention_mask`

Occurrences: 4

Context: ...ens.expand(image_embeds.shape[0], -1, -1)         query_attention_mask = torch.ones(query_tokens.size()[:-1], dtype=torc...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `query_embeds`

Occurrences: 2

Context: ...ttention_mask=qformer_attention_mask,             query_embeds=query_tokens,             encoder_hidden_states=i...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `query_output`

Occurrences: 4

Context: ...       return_dict=return_dict,         )         query_output = query_outputs[0][:, : query_tokens.size(1), :] ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `query_outputs`

Occurrences: 12

Context: ...ion_mask, qformer_attention_mask], dim=1)         query_outputs = self.qformer(             input_ids=qformer_inp...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `query_tokens`

Occurrences: 10

Context: ...ed the instruction prompt to the Q-Former         query_tokens = self.query_tokens.expand(image_embeds.shape[0],...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `read_video_pyav`

Occurrences: 2

Context: ...v         >>> import numpy as np          >>> def read_video_pyav(container, indices):         ...     '''         ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `repeat_interleave`

Occurrences: 4

Context: ...s)          qformer_input_ids = qformer_input_ids.repeat_interleave(frames, dim=0)         qformer_attention_mask = q...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ...,         ...     max_length=256,         ...     repetition_penalty=1.5,         ...     length_penalty=1.0,         ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...>> file_path = hf_hub_download(         ...       repo_id="nielsr/video-demo", filename="eating_spaghetti.m...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...lsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset"         ... )         >>> container = a...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `return_dict`

Occurrences: 32

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         interpolate_pos_e...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... >>> inputs = processor(text=prompt, images=clip, return_tensors="pt").to(model.device)          >>> outputs = mod...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...put_ids (`torch.LongTensor` of shape (batch_size, sequence_length)):             The sequence used as a prompt to b...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ... generated_text = processor.batch_decode(outputs, skip_special_tokens=True)[0].strip()         >>> print(generated_text...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `special_image_mask`

Occurrences: 18

Context: ...del.get_input_embeddings()(input_ids)             special_image_mask = input_ids == self.config.video_token_id        ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `start_index`

Occurrences: 2

Context: ...        ...     container.seek(0)         ...     start_index = indices[0]         ...     end_index = indices[...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `start_tokens`

Occurrences: 2

Context: ... self.config.num_query_tokens * 4                 start_tokens = video_tokens + [self.config.text_config.bos_tok...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "video_token_id": "video_token_index",     }     sub_configs = {         "text_config": AutoConfig,         "q...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `text_config`

Occurrences: 18

Context: ...alize [`InstructBlipVideoQFormerConfig`].         text_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `text_model_type`

Occurrences: 2

Context: ...  elif isinstance(text_config, dict):             text_model_type = text_config.get("model_type", "opt")           ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `to_ndarray`

Occurrences: 1

Context: ....append(frame)         ...     return np.stack([x.to_ndarray(format="rgb24") for x in frames])          >>> mo...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...        )         vision_outputs = vision_outputs.to_tuple() if not return_dict else vision_outputs         ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `torch`

Occurrences: 65

Context: ...ense.  from typing import Optional, Union  import torch  from transformers.models.instructblip.configurat...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `total_frames`

Occurrences: 3

Context: ...rom the videWhy is this video funny?o         >>> total_frames = container.streams.video[0].frames         >>> i...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...typing import Optional, Union  import torch  from transformers.models.instructblip.configuration_instructblip im...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `transformers.models.instructblip.configuration_instructblip`

Occurrences: 1

Context: ...typing import Optional, Union  import torch  from transformers.models.instructblip.configuration_instructblip import (     InstructBlipQFormerConfig,     Instr...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `transformers.models.instructblip.modeling_instructblip`

Occurrences: 1

Context: ...ormerConfig,     InstructBlipVisionConfig, ) from transformers.models.instructblip.modeling_instructblip import (     InstructBlipForConditionalGeneration...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch  from transf...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `use_cache`

Occurrences: 10

Context: ...  interpolate_pos_encoding: bool = False,         use_cache: Optional[bool] = None,         **kwargs: Unpack[...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `use_decoder_only_language_model`

Occurrences: 3

Context: ...ize = self.vision_config.hidden_size         self.use_decoder_only_language_model = self.text_config.model_type in MODEL_FOR_CAUSAL...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # step 1: forward the images through the...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `video_token_id`

Occurrences: 5

Context: ...instructblipvideo"     attribute_map = {         "video_token_id": "video_token_index",     }     sub_configs = { ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `video_token_index`

Occurrences: 6

Context: ...y tokens passed through the Transformer.          video_token_index (`int`, *optional*):             Token index of s...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `video_tokens`

Occurrences: 2

Context: ...            if input_ids is None:                 video_tokens = [self.config.video_token_index] * self.config.n...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `vision_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         vision_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...el, height, width)          vision_outputs = self.vision_model(             pixel_values=pixel_values,          ...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `vision_outputs`

Occurrences: 14

Context: ...h_size * frames, channel, height, width)          vision_outputs = self.vision_model(             pixel_values=pix...

[View in documentation](modular_instructblipvideo.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...                    logits=logits, labels=labels, vocab_size=self.config.text_config.vocab_size, **kwargs     ...

[View in documentation](modular_instructblipvideo.py_docs.md)

