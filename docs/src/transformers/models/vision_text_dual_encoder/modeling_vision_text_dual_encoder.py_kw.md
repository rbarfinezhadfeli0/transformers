# Keywords: modeling_vision_text_dual_encoder.py

**File**: `src/transformers/models/vision_text_dual_encoder/modeling_vision_text_dual_encoder.py`
**Keywords extracted**: 109

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...gs, logging from ..auto.configuration_auto import AutoConfig from ..auto.modeling_auto import AutoModel from ....

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...m transformers import VisionTextDualEncoderModel, AutoImageProcessor         >>> from transformers.image_utils import ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `AutoModel`

Occurrences: 5

Context: ...mport AutoConfig from ..auto.modeling_auto import AutoModel from ..clip.modeling_clip import CLIPOutput, CLIP...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...m transformers import VisionTextDualEncoderModel, AutoTokenizer          >>> model = VisionTextDualEncoderModel.f...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ... torch import nn  from ...modeling_outputs import BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `CLIPOutput`

Occurrences: 3

Context: ...import AutoModel from ..clip.modeling_clip import CLIPOutput, CLIPVisionConfig, CLIPVisionModel from .configur...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...ds: Optional[torch.Tensor] = None,     ) -> torch.FloatTensor:         r"""         Returns:             text_f...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `Image`

Occurrences: 2

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `Optional`

Occurrences: 18

Context: ...sionTextDualEncoder model."""  from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `PreTrainedModel`

Occurrences: 9

Context: ...elOutputWithPooling from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, filter_out_n...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...rmissions and # limitations under the License. """PyTorch VisionTextDualEncoder model."""  from typing impo...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...is None or text_model is None):             raise ValueError("Either a configuration or an vision and a text m...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoder`

Occurrences: 1

Context: ...s and # limitations under the License. """PyTorch VisionTextDualEncoder model."""  from typing import Optional, Union  im...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderConfig`

Occurrences: 5

Context: ...om .configuration_vision_text_dual_encoder import VisionTextDualEncoderConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderModel`

Occurrences: 12

Context: ..._loss + image_loss) / 2.0   @auto_docstring class VisionTextDualEncoderModel(PreTrainedModel):     config: VisionTextDualEncod...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderProcessor`

Occurrences: 2

Context: ....     VisionTextDualEncoderModel,         ...     VisionTextDualEncoderProcessor,         ...     AutoImageProcessor,         ... ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...sh_attn = True     _supports_sdpa = True      def __init__(         self,         config: Optional[VisionTex...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `attention_mask`

Occurrences: 8

Context: ...   self,         input_ids: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, filter_out_non_signature_kwargs, logging from .....

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del):     config: VisionTextDualEncoderConfig     base_model_prefix = "vision_text_dual_encoder"     input_modalities...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...    text_features (`torch.FloatTensor` of shape `(batch_size, output_dim`): The text embeddings obtained by   ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `caption_loss`

Occurrences: 2

Context: ...ss(similarity: torch.Tensor) -> torch.Tensor:     caption_loss = contrastive_loss(similarity)     image_loss = c...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `clip_loss`

Occurrences: 3

Context: ...opied from transformers.models.clip.modeling_clip.clip_loss def clip_loss(similarity: torch.Tensor) -> torch....

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `config_class`

Occurrences: 2

Context: ... else:             if not isinstance(config, self.config_class):                 raise ValueError(f"config: {con...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...ter_out_non_signature_kwargs, logging from ..auto.configuration_auto import AutoConfig from ..auto.modeling_auto impor...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `configuration_vision_text_dual_encoder`

Occurrences: 1

Context: ...IPOutput, CLIPVisionConfig, CLIPVisionModel from .configuration_vision_text_dual_encoder import VisionTextDualEncoderConfig   logger = log...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `contrastive_loss`

Occurrences: 4

Context: ...opied from transformers.models.clip.modeling_clip.contrastive_loss def contrastive_loss(logits: torch.Tensor) -> tor...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...Tensor) -> torch.Tensor:     return nn.functional.cross_entropy(logits, torch.arange(len(logits), device=logits.d...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...TrainedModel from ...utils import auto_docstring, filter_out_non_signature_kwargs, logging from ..auto.configuration_auto import Au...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `forward`

Occurrences: 1

Context: ...eturn image_features      @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...   else:                 vision_model = AutoModel.from_config(config.vision_config)          if text_model is N...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `from_pretrained`

Occurrences: 13

Context: ...r          >>> model = VisionTextDualEncoderModel.from_pretrained("clip-italian/clip-italian")         >>> tokenize...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `from_vision_text_configs`

Occurrences: 2

Context: ...             config = VisionTextDualEncoderConfig.from_vision_text_configs(vision_model.config, text_model.config)         e...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `from_vision_text_pretrained`

Occurrences: 3

Context: ...r)         >>> model = VisionTextDualEncoderModel.from_vision_text_pretrained(         ...     "google/vit-base-patch16-224", "...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(self, pixel_values: torch.Tensor) -> torch.FloatT...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt VisionTextDualEncoderConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.cli...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...     self.vision_embed_dim = config.vision_config.hidden_size         self.text_embed_dim = config.text_config....

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `image_embeds`

Occurrences: 10

Context: ...      return_dict=return_dict,         )          image_embeds = vision_outputs[1]  # pooler_output         imag...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `image_loss`

Occurrences: 2

Context: ...  caption_loss = contrastive_loss(similarity)     image_loss = contrastive_loss(similarity.t())     return (ca...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...etrained("clip-italian/clip-italian")         >>> image_processor = AutoImageProcessor.from_pretrained("google/vit-...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ... AutoImageProcessor         >>> from transformers.image_utils import load_image          >>> model = VisionText...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...True, return_tensors="pt")         >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...     def get_text_features(         self,         input_ids: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ase_model_prefix = "vision_text_dual_encoder"     input_modalities = ["image", "text"]     _supports_flash_attn = Tr...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `kwargs`

Occurrences: 10

Context: ...ional[str] = None,         *model_args,         **kwargs,     ) -> PreTrainedModel:         """         Pa...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `kwargs_text`

Occurrences: 6

Context: ...argument.startswith("vision_")         }          kwargs_text = {             argument[len("text_") :]: value f...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `kwargs_vision`

Occurrences: 8

Context: ...m_pretrained("./vit-bert")         ```"""         kwargs_vision = {             argument[len("vision_") :]: value...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...         >>> from transformers.image_utils import load_image          >>> model = VisionTextDualEncoderModel.f...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `logit_scale`

Occurrences: 5

Context: ...im, self.projection_dim, bias=False)         self.logit_scale = nn.Parameter(torch.tensor(self.config.logit_sca...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...git_scale = nn.Parameter(torch.tensor(self.config.logit_scale_init_value))          self.post_init()      @filter_out_non_...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `logits_per_image`

Occurrences: 9

Context: ...return_loss=True,         ... )         >>> loss, logits_per_image = outputs.loss, outputs.logits_per_image  # this ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `logits_per_text`

Occurrences: 6

Context: ...     logit_scale = self.logit_scale.exp()         logits_per_text = torch.matmul(text_embeds, image_embeds.t()) * l...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `model_args`

Occurrences: 5

Context: ...odel_name_or_path: Optional[str] = None,         *model_args,         **kwargs,     ) -> PreTrainedModel:     ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...model_name_or_path)              if vision_config.model_type == "clip":                 kwargs_vision["config"...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ....configuration_auto import AutoConfig from ..auto.modeling_auto import AutoModel from ..clip.modeling_clip import...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `modeling_clip`

Occurrences: 3

Context: .....auto.modeling_auto import AutoModel from ..clip.modeling_clip import CLIPOutput, CLIPVisionConfig, CLIPVisionMo...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...Union  import torch from torch import nn  from ...modeling_outputs import BaseModelOutputWithPooling from ...modelin...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...outputs import BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...   [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.                     - A path or url to a *PyTo...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `output_attentions`

Occurrences: 6

Context: ...e_ids: Optional[torch.LongTensor] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, output_dim`): The text embeddings obtained by             ap...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `output_hidden_states`

Occurrences: 5

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ... @auto_docstring     def get_image_features(self, pixel_values: torch.Tensor) -> torch.FloatTensor:         r"""...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `pooler_output`

Occurrences: 4

Context: ...text_features = self.text_projection(text_outputs.pooler_output)          return text_features      @filter_out_n...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.Tensor] = None,         token_typ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...elf.config.logit_scale_init_value))          self.post_init()      @filter_out_non_signature_kwargs()     @au...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `pretrained`

Occurrences: 4

Context: ...imilarity score          >>> # save and load from pretrained         >>> model.save_pretrained("vit-bert")    ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...dim = config.text_config.hidden_size         self.projection_dim = config.projection_dim          self.visual_proj...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `pt_model`

Occurrences: 2

Context: ... or url to a *PyTorch checkpoint folder* (e.g, `./pt_model`). In this case, a configuration                 ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import (         .....

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple[torc...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...n_ids: Optional[torch.LongTensor] = None,         return_loss: Optional[bool] = None,         token_type_ids: O...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... un gatto", "una foto di un cane"], padding=True, return_tensors="pt")         >>> with torch.inference_mode():   ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...# save and load from pretrained         >>> model.save_pretrained("vit-bert")         >>> model = VisionTextDualEnc...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `text_config`

Occurrences: 6

Context: ...        text_model = AutoModel.from_config(config.text_config)          self.vision_model = vision_model       ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `text_embed_dim`

Occurrences: 2

Context: ...m = config.vision_config.hidden_size         self.text_embed_dim = config.text_config.hidden_size         self.pro...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `text_embeds`

Occurrences: 10

Context: ...s = self.visual_projection(image_embeds)          text_embeds = text_outputs[1]  # pooler_output         text_e...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `text_model`

Occurrences: 19

Context: ..._model: Optional[PreTrainedModel] = None,         text_model: Optional[PreTrainedModel] = None,     ):        ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `text_model_name_or_path`

Occurrences: 6

Context: ...model_name_or_path: Optional[str] = None,         text_model_name_or_path: Optional[str] = None,         *model_args,      ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `text_model_output`

Occurrences: 1

Context: ...           image_embeds=image_embeds,             text_model_output=text_outputs,             vision_model_output=vis...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `text_outputs`

Occurrences: 6

Context: ...et_text_features(**inputs)         ```"""         text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `text_projection`

Occurrences: 4

Context: ...im, self.projection_dim, bias=False)         self.text_projection = nn.Linear(self.text_embed_dim, self.projection_...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `token_type_ids`

Occurrences: 6

Context: ...ition_ids: Optional[torch.Tensor] = None,         token_type_ids: Optional[torch.Tensor] = None,     ) -> torch.Fl...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `torch`

Occurrences: 28

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn  from ...modeling_outputs im...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.clip.modeling_clip.contrastive_loss def co...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...EncoderModel, AutoImageProcessor         >>> from transformers.image_utils import load_image          >>> model = VisionText...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `transformers.models.clip.modeling_clip.clip_loss`

Occurrences: 1

Context: ...n(logits), device=logits.device))   # Copied from transformers.models.clip.modeling_clip.clip_loss def clip_loss(similarity: torch.Tensor) -> torch....

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `transformers.models.clip.modeling_clip.contrastive_loss`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.clip.modeling_clip.contrastive_loss def contrastive_loss(logits: torch.Tensor) -> tor...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """PyTorch VisionTextDualEncoder model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...n_model is None:             if isinstance(config.vision_config, CLIPVisionConfig):                 vision_model ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `vision_embed_dim`

Occurrences: 2

Context: ...el.config = self.config.text_config          self.vision_embed_dim = config.vision_config.hidden_size         self.t...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `vision_model`

Occurrences: 21

Context: ...onal[VisionTextDualEncoderConfig] = None,         vision_model: Optional[PreTrainedModel] = None,         text_m...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `vision_model_name_or_path`

Occurrences: 7

Context: ...from_vision_text_pretrained(         cls,         vision_model_name_or_path: Optional[str] = None,         text_model_name_or...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `vision_model_output`

Occurrences: 1

Context: ...      text_model_output=text_outputs,             vision_model_output=vision_outputs,         )      @classmethod     d...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `vision_outputs`

Occurrences: 6

Context: ...t_image_features(**inputs)         ```"""         vision_outputs = self.vision_model(pixel_values=pixel_values)   ...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `vision_text_dual_encoder`

Occurrences: 1

Context: ...ionTextDualEncoderConfig     base_model_prefix = "vision_text_dual_encoder"     input_modalities = ["image", "text"]     _su...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

### `visual_projection`

Occurrences: 4

Context: ...jection_dim = config.projection_dim          self.visual_projection = nn.Linear(self.vision_embed_dim, self.projectio...

[View in documentation](modeling_vision_text_dual_encoder.py_docs.md)

