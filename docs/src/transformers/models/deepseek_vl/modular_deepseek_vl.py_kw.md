# Keywords: modular_deepseek_vl.py

**File**: `src/transformers/models/deepseek_vl/modular_deepseek_vl.py`
**Keywords extracted**: 117

---

## Keyword Index

### `AttributeError`

Occurrences: 6

Context: ...eddings_for_image_generation(self):         raise AttributeError("Not needed for DeepseekVL")      def decode_imag...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `AutoConfig`

Occurrences: 7

Context: ...    logging, ) from ..auto import CONFIG_MAPPING, AutoConfig, AutoModel from ..idefics.modeling_idefics import...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ... ) from ..auto import CONFIG_MAPPING, AutoConfig, AutoModel from ..idefics.modeling_idefics import IdeficsBas...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...ainedConfig from ...image_processing_utils import BatchFeature from ...image_utils import ImageInput from ...pro...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...auto_docstring,     logging, ) from ..auto import CONFIG_MAPPING, AutoConfig, AutoModel from ..idefics.modeling_id...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `DeepseekVLAligner`

Occurrences: 2

Context: ...(IdeficsCausalLMOutputWithPast):     pass   class DeepseekVLAligner(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `DeepseekVLBaseModelOutputWithPast`

Occurrences: 1

Context: ...ken_id         super().__init__(**kwargs)   class DeepseekVLBaseModelOutputWithPast(IdeficsBaseModelOutputWithPast):     pass   class...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `DeepseekVLCausalLMOutputWithPast`

Occurrences: 1

Context: ...IdeficsBaseModelOutputWithPast):     pass   class DeepseekVLCausalLMOutputWithPast(IdeficsCausalLMOutputWithPast):     pass   class ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `DeepseekVLConfig`

Occurrences: 4

Context: ...l   logger = logging.get_logger(__name__)   class DeepseekVLConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `DeepseekVLForConditionalGeneration`

Occurrences: 2

Context: ..._aligner         del self.generation_head   class DeepseekVLForConditionalGeneration(JanusForConditionalGeneration):     output_modali...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `DeepseekVLImageProcessor`

Occurrences: 6

Context: ...tributeError("Not needed for DeepseekVL")   class DeepseekVLImageProcessor(JanusImageProcessor):     def __init__(self, **su...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `DeepseekVLImageProcessorFast`

Occurrences: 2

Context: ...tributeError("Not needed for DeepseekVL")   class DeepseekVLImageProcessorFast(JanusImageProcessorFast):     def __init__(self, ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `DeepseekVLModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`DeepseekVLModel`]. It is used to instantiate a     DeepseekVL mod...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `DeepseekVLPreTrainedModel`

Occurrences: 2

Context: ...     x = self.linear2(x)         return x   class DeepseekVLPreTrainedModel(JanusPreTrainedModel):     _no_split_modules = ["...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `DeepseekVLProcessor`

Occurrences: 5

Context: ..._kwargs": {"return_tensors": "pt"},     }   class DeepseekVLProcessor(ProcessorMixin):     r"""     Constructs a Deepse...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `DeepseekVLProcessorKwargs`

Occurrences: 3

Context: ...tributeError("Not needed for DeepseekVL")   class DeepseekVLProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `IdeficsBaseModelOutputWithPast`

Occurrences: 2

Context: ... AutoModel from ..idefics.modeling_idefics import IdeficsBaseModelOutputWithPast, IdeficsCausalLMOutputWithPast from ..janus.image...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `JanusForConditionalGeneration`

Occurrences: 2

Context: ...eProcessorFast from ..janus.modeling_janus import JanusForConditionalGeneration, JanusModel, JanusPreTrainedModel   logger = logg...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `JanusImageProcessor`

Occurrences: 2

Context: ...thPast from ..janus.image_processing_janus import JanusImageProcessor from ..janus.image_processing_janus_fast import J...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `JanusImageProcessorFast`

Occurrences: 2

Context: ...r from ..janus.image_processing_janus_fast import JanusImageProcessorFast from ..janus.modeling_janus import JanusForCondit...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `JanusModel`

Occurrences: 2

Context: ...eling_janus import JanusForConditionalGeneration, JanusModel, JanusPreTrainedModel   logger = logging.get_logg...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `JanusPreTrainedModel`

Occurrences: 2

Context: ...import JanusForConditionalGeneration, JanusModel, JanusPreTrainedModel   logger = logging.get_logger(__name__)   class D...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `LlamaConfig`

Occurrences: 2

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `LlamaConfig`):             The config object or dictionary of...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `LlamaDecoderLayer`

Occurrences: 1

Context: ...(JanusPreTrainedModel):     _no_split_modules = ["LlamaDecoderLayer"]   @auto_docstring class DeepseekVLModel(JanusMo...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 6

Context: ...tionalities of [`DeepseekVLImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~DeepseekVLProcessor.__call__`] ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...imitations under the License.  from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...pack from ...tokenization_utils_base import (     PreTokenizedInput,     TextInput, ) from ...utils import (     auto...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...orch.nn as nn  from ...configuration_utils import PreTrainedConfig from ...image_processing_utils import BatchFeatur...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...ards all its arguments to LlamaTokenizerFast's [`~PreTrainedTokenizer.batch_decode`]. Please         refer to the docst...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import ( ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...ion[AutoConfig, dict]`,  *optional*, defaults to `SiglipVisionConfig`):             The config object or dictionary of...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ed.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...on_utils_base import (     PreTokenizedInput,     TextInput, ) from ...utils import (     auto_docstring,    ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ext is None and images is None:             raise ValueError("You must specify either text or images.")       ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...kenizerFast`]. See the     [`~DeepseekVLProcessor.__call__`] and [`~DeepseekVLProcessor.decode`] for more in...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...AutoConfig, "vision_config": AutoConfig}      def __init__(         self,         text_config: Optional[Auto...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...nput,     TextInput, ) from ...utils import (     auto_docstring,     logging, ) from ..auto import CONFIG_MAPPING...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...          return BatchFeature(data=data)      def batch_decode(self, *args, **kwargs):         """         This ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*):             A Jinja template...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...      "text_kwargs": {"padding": False},         "common_kwargs": {"return_tensors": "pt"},     }   class Deepsee...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...nion  import torch import torch.nn as nn  from ...configuration_utils import PreTrainedConfig from ...image_processing_...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `decode`

Occurrences: 4

Context: ...VLProcessor.__call__`] and [`~DeepseekVLProcessor.decode`] for more information.      Args:         image_...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `decode_image_tokens`

Occurrences: 1

Context: ...ributeError("Not needed for DeepseekVL")      def decode_image_tokens(self):         raise AttributeError("Not needed f...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `deepseek_vl`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "deepseek_vl"     sub_configs = {"text_config": AutoConfig, "v...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `forward`

Occurrences: 1

Context: ... = nn.Linear(out_features, out_features)      def forward(self, vision_encodings: torch.Tensor) -> torch.Te...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...g = config          self.vision_model = AutoModel.from_config(config.vision_config)         self.aligner = Deep...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `generate`

Occurrences: 1

Context: ...ributeError("Not needed for DeepseekVL")      def generate(self):         raise AttributeError("Not needed f...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `generation_aligner`

Occurrences: 1

Context: ...  del self.generation_embeddings         del self.generation_aligner         del self.generation_head   class Deepseek...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `generation_embeddings`

Occurrences: 1

Context: ...init()          del self.vqmodel         del self.generation_embeddings         del self.generation_aligner         del s...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `generation_head`

Occurrences: 1

Context: ...     del self.generation_aligner         del self.generation_head   class DeepseekVLForConditionalGeneration(JanusF...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nusModel, JanusPreTrainedModel   logger = logging.get_logger(__name__)   class DeepseekVLConfig(PreTrainedConf...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...m_config(config=config.text_config)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...onfig          in_features = config.vision_config.hidden_size         out_features = config.text_config.hidden_...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `image_processing_janus`

Occurrences: 1

Context: ...hPast, IdeficsCausalLMOutputWithPast from ..janus.image_processing_janus import JanusImageProcessor from ..janus.image_pro...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `image_processing_janus_fast`

Occurrences: 1

Context: ...ing_janus import JanusImageProcessor from ..janus.image_processing_janus_fast import JanusImageProcessorFast from ..janus.model...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...image_processing_utils import BatchFeature from ...image_utils import Im...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         image_processor ([`DeepseekVLImageProcessor`]):             The i...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `image_token`

Occurrences: 4

Context: ...        num_image_tokens=576,     ):         self.image_token = tokenizer.image_token         self.num_image_to...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...ect or dictionary of the vision backbone.         image_token_id (`int`, *optional*, defaults to 100015):         ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...] = self.image_processor(images, **output_kwargs["images_kwargs"])["pixel_values"]          return BatchFeature(d...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `in_features`

Occurrences: 2

Context: ....__init__()         self.config = config          in_features = config.vision_config.hidden_size         out_fe...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...essorKwargs, tokenizer_init_kwargs=self.tokenizer.init_kwargs, **kwargs         )         if text is None and i...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...aligner = DeepseekVLAligner(config)          self.language_model = AutoModel.from_config(config=config.text_config...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `model_type`

Occurrences: 7

Context: ... >>> configuration = model.config     ```"""      model_type = "deepseek_vl"     sub_configs = {"text_config":...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `modeling_idefics`

Occurrences: 1

Context: ...FIG_MAPPING, AutoConfig, AutoModel from ..idefics.modeling_idefics import IdeficsBaseModelOutputWithPast, IdeficsCau...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `modeling_janus`

Occurrences: 1

Context: ..._fast import JanusImageProcessorFast from ..janus.modeling_janus import JanusForConditionalGeneration, JanusModel,...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `num_image_tokens`

Occurrences: 5

Context: ...     in a chat into a tokenizable string.         num_image_tokens (`int`, *optional*, defaults to 576):            ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `one_img_tokens`

Occurrences: 2

Context: ...of strings")          prompt_strings = []         one_img_tokens = self.image_token * self.num_image_tokens       ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `out_features`

Occurrences: 4

Context: ...atures = config.vision_config.hidden_size         out_features = config.text_config.hidden_size          self.li...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `output_kwargs`

Occurrences: 3

Context: ... when `images` is not `None`.         """         output_kwargs = self._merge_kwargs(             DeepseekVLProce...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...nalGeneration(JanusForConditionalGeneration):     output_modalities = "text"      def prepare_embeddings_for_image_ge...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `post_init`

Occurrences: 1

Context: ... weights and apply final processing.         self.post_init()          del self.vqmodel         del self.gene...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `postprocess`

Occurrences: 2

Context: ...        super().__init__(**super_kwargs)      def postprocess(self):         raise AttributeError("Not needed f...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `prepare_embeddings_for_image_generation`

Occurrences: 1

Context: ...eration):     output_modalities = "text"      def prepare_embeddings_for_image_generation(self):         raise AttributeError("Not needed f...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `prompt_strings`

Occurrences: 3

Context: ...provide a string, or a list of strings")          prompt_strings = []         one_img_tokens = self.image_token * ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...": {"padding": False},         "common_kwargs": {"return_tensors": "pt"},     }   class DeepseekVLProcessor(Proces...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `siglip_vision_model`

Occurrences: 1

Context: ...["model_type"] = vision_config.get("model_type", "siglip_vision_model")             vision_config = CONFIG_MAPPING[visi...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ig     ```"""      model_type = "deepseek_vl"     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `super_kwargs`

Occurrences: 4

Context: ...or(JanusImageProcessor):     def __init__(self, **super_kwargs):         super().__init__(**super_kwargs)      d...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `text_config`

Occurrences: 16

Context: ...Config`] for more information.      Args:         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {"padding": False},         "common_kwargs": {"...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import (     PreTokenizedInput,     TextInput, ) ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...ge_kwargs(             DeepseekVLProcessorKwargs, tokenizer_init_kwargs=self.tokenizer.init_kwargs, **kwargs         )   ...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `torch`

Occurrences: 7

Context: ...ense.  from typing import Optional, Union  import torch import torch.nn as nn  from ...configuration_util...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ...configuration_utils import PreTrai...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...bulary.      Example:      ```python     >>> from transformers import DeepseekVLConfig, DeepseekVLModel      >>>...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch import torch...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `unnormalize`

Occurrences: 1

Context: ...ributeError("Not needed for DeepseekVL")      def unnormalize(self):         raise AttributeError("Not needed f...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `vision_config`

Occurrences: 16

Context: ...bject or dictionary of the text backbone.         vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](modular_deepseek_vl.py_docs.md)

### `vision_encodings`

Occurrences: 2

Context: ...ut_features, out_features)      def forward(self, vision_encodings: torch.Tensor) -> torch.Tensor:         x = self....

[View in documentation](modular_deepseek_vl.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ...onfig)         self.config = config          self.vision_model = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modular_deepseek_vl.py_docs.md)

