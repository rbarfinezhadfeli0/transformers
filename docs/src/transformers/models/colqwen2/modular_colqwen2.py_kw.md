# Keywords: modular_colqwen2.py

**File**: `src/transformers/models/colqwen2/modular_colqwen2.py`
**Keywords extracted**: 155

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...ort Cache from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_i...

[View in documentation](modular_colqwen2.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...mport Optional, Union  from ...cache_utils import Cache from ...feature_extraction_utils import BatchFeat...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColPali`

Occurrences: 3

Context: ...docstring(     custom_intro="""     Following the ColPali approach, ColQwen2 leverages VLMs to construct ef...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColPaliForRetrieval`

Occurrences: 2

Context: ...e, logging from ..colpali.modeling_colpali import ColPaliForRetrieval, ColPaliPreTrainedModel from ..colpali.processing...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColPaliPreTrainedModel`

Occurrences: 2

Context: ...pali.modeling_colpali import ColPaliForRetrieval, ColPaliPreTrainedModel from ..colpali.processing_colpali import ColPaliP...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColPaliProcessor`

Occurrences: 2

Context: ...nedModel from ..colpali.processing_colpali import ColPaliProcessor from .configuration_colqwen2 import ColQwen2Confi...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColQwen`

Occurrences: 1

Context: ...self.image_processor.model_input_names          # ColQwen doesn't process videos. Make a copy of list when ...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColQwen2Config`

Occurrences: 2

Context: ...PaliProcessor from .configuration_colqwen2 import ColQwen2Config   if is_torch_available():     import torch  logg...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColQwen2ForRetrieval`

Occurrences: 2

Context: ...uggingface.co/papers/2407.01449).     """ ) class ColQwen2ForRetrieval(ColPaliForRetrieval):     _checkpoint_conversion_...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColQwen2ForRetrievalOutput`

Occurrences: 3

Context: ...s for ColQwen2 embeddings output.     """ ) class ColQwen2ForRetrievalOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColQwen2PreTrainedModel`

Occurrences: 2

Context: ...input_names + image_processor_input_names   class ColQwen2PreTrainedModel(ColPaliPreTrainedModel):     pass   @dataclass @a...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColQwen2Processor`

Occurrences: 4

Context: ..._kwargs": {"return_tensors": "pt"},     }   class ColQwen2Processor(ColPaliProcessor):     r"""     Constructs a ColQ...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColQwen2ProcessorKwargs`

Occurrences: 4

Context: ...ch  logger = logging.get_logger(__name__)   class ColQwen2ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](modular_colqwen2.py_docs.md)

### `ColVision`

Occurrences: 1

Context: ... ...) of a document.      ColQwen2 is part of the ColVision model family, which was introduced with ColPali i...

[View in documentation](modular_colqwen2.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...valOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modular_colqwen2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_colqwen2.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput, is_valid_image from ...processing_utils import M...

[View in documentation](modular_colqwen2.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modular_colqwen2.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import ModelOutput, auto_docstring, can_return_tuple, is_torch_avail...

[View in documentation](modular_colqwen2.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...t, is_valid_image from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](modular_colqwen2.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case ...

[View in documentation](modular_colqwen2.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...m dataclasses import dataclass from typing import Optional, Union  from ...cache_utils import Cache from ......

[View in documentation](modular_colqwen2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import ModelOutput, auto...

[View in documentation](modular_colqwen2.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...e from ...processing_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](modular_colqwen2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ng_utils import MultiModalData, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](modular_colqwen2.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case of a NumPy array/...

[View in documentation](modular_colqwen2.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...s).             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](modular_colqwen2.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modular_colqwen2.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ext is None and images is None:             raise ValueError("Either text or images must be provided")        ...

[View in documentation](modular_colqwen2.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...[`Qwen2VLProcessor`]. See the [`~Qwen2VLProcessor.__call__`]     for more information.      Args:         im...

[View in documentation](modular_colqwen2.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...prefix to be used for the query.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](modular_colqwen2.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...       )              return batch_query      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """   ...

[View in documentation](modular_colqwen2.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...f token ids to be fed to a model.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](modular_colqwen2.py_docs.md)

### `augmented_query`

Occurrences: 2

Context: ...]              for query in text:                 augmented_query = self.query_prefix + query + suffix             ...

[View in documentation](modular_colqwen2.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...nput, TextInput from ...utils import ModelOutput, auto_docstring, can_return_tuple, is_torch_available, logging fr...

[View in documentation](modular_colqwen2.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...s.rnn.pad_sequence(                 pixel_values, batch_first=True             )  # (batch_size, max_num_patche...

[View in documentation](modular_colqwen2.py_docs.md)

### `batch_query`

Occurrences: 2

Context: ... texts_query.append(augmented_query)              batch_query = self.tokenizer(                 texts_query,   ...

[View in documentation](modular_colqwen2.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...][:, 1] * return_data["image_grid_thw"][:, 2]  # (batch_size,)              # Split the pixel_values tensor in...

[View in documentation](modular_colqwen2.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...d_thw: Optional[torch.LongTensor] = None,         cache_position: Optional[torch.LongTensor] = None,     ) -> ColQ...

[View in documentation](modular_colqwen2.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...class from typing import Optional, Union  from ...cache_utils import Cache from ...feature_extraction_utils imp...

[View in documentation](modular_colqwen2.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple, is_torch_available, logging from ..colpali.model...

[View in documentation](modular_colqwen2.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...   "images_kwargs": {             "data_format": "channels_first",             "do_convert_rgb": True,         }, ...

[View in documentation](modular_colqwen2.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...       The tokenizer is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](modular_colqwen2.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ...      "do_convert_rgb": True,         },         "common_kwargs": {"return_tensors": "pt"},     }   class ColQwen...

[View in documentation](modular_colqwen2.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...odel):     pass   @dataclass @auto_docstring(     custom_intro="""     Base class for ColQwen2 embeddings output...

[View in documentation](modular_colqwen2.py_docs.md)

### `data_format`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "data_format": "channels_first",             "do_convert_rgb":...

[View in documentation](modular_colqwen2.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions under the License.  from dataclasses import dataclass from typing import Optional, Union  from ...cache...

[View in documentation](modular_colqwen2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_colqwen2.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    "data_format": "channels_first",             "do_convert_rgb": True,         },         "common_kwargs": {"ret...

[View in documentation](modular_colqwen2.py_docs.md)

### `document`

Occurrences: 4

Context: ...ficient multi-vector embeddings directly     from document images (“screenshots”) for document retrieval. Th...

[View in documentation](modular_colqwen2.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...          inputs_embeds = self.vlm.language_model.embed_tokens(input_ids)              if pixel_values is not No...

[View in documentation](modular_colqwen2.py_docs.md)

### `embedding_proj_layer`

Occurrences: 2

Context: ...ce_length, hidden_size)         proj_dtype = self.embedding_proj_layer.weight.dtype         embeddings = self.embedding_...

[View in documentation](modular_colqwen2.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...f.config.vlm_config.image_token_id).unsqueeze(-1).expand_as(inputs_embeds)                 )                 ...

[View in documentation](modular_colqwen2.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ..., Union  from ...cache_utils import Cache from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](modular_colqwen2.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...y of list when removing         # otherwise `self.feature_extractor.model_input_names` is also modified         image...

[View in documentation](modular_colqwen2.py_docs.md)

### `forward`

Occurrences: 1

Context: ...    @can_return_tuple     @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modular_colqwen2.py_docs.md)

### `from`

Occurrences: 12

Context: ...permissions and # limitations under the License.  from dataclasses import dataclass from typing import O...

[View in documentation](modular_colqwen2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class ColQwen2ProcessorKwargs(Process...

[View in documentation](modular_colqwen2.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ..._patches = [                 self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for i...

[View in documentation](modular_colqwen2.py_docs.md)

### `get_rope_index`

Occurrences: 1

Context: ...       position_ids, rope_deltas = self.vlm.model.get_rope_index(             input_ids=input_ids,             ima...

[View in documentation](modular_colqwen2.py_docs.md)

### `grid_thw`

Occurrences: 1

Context: ...     image_embeds = self.vlm.visual(pixel_values, grid_thw=image_grid_thw)                 image_mask = (   ...

[View in documentation](modular_colqwen2.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         The embeddings of the model.     past...

[View in documentation](modular_colqwen2.py_docs.md)

### `hidden_states`

Occurrences: 3

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modular_colqwen2.py_docs.md)

### `im_end`

Occurrences: 1

Context: ...|><|image_pad|><|vision_end|>Describe the image.<|im_end|><|endoftext|>"         self.visual_prompt_prefix...

[View in documentation](modular_colqwen2.py_docs.md)

### `im_start`

Occurrences: 1

Context: ...ix is None:             visual_prompt_prefix = "<|im_start|>user\n<|vision_start|><|image_pad|><|vision_end|...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_embeds`

Occurrences: 4

Context: ...     if pixel_values is not None:                 image_embeds = self.vlm.visual(pixel_values, grid_thw=image_gr...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_grid_thw`

Occurrences: 16

Context: ...es, **output_kwargs["images_kwargs"])             image_grid_thw = image_inputs["image_grid_thw"]              if ...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_inputs`

Occurrences: 3

Context: ....visual_prompt_prefix] * len(images)              image_inputs = self.image_processor(images=images, **output_kw...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_mask`

Occurrences: 2

Context: ..._values, grid_thw=image_grid_thw)                 image_mask = (                     (input_ids == self.config...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_pad`

Occurrences: 2

Context: ...late=chat_template)         self.image_token = "<|image_pad|>" if not hasattr(tokenizer, "image_token") else ...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...__`]     for more information.      Args:         image_processor ([`Qwen2VLImageProcessor`], *optional*):         ...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_processor_input_names`

Occurrences: 4

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for image_size in...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...h_query      def _get_num_multimodal_tokens(self, image_sizes=None, **kwargs):         """         Computes the...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_token`

Occurrences: 6

Context: ...enizer, chat_template=chat_template)         self.image_token = "<|image_pad|>" if not hasattr(tokenizer, "imag...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...             (input_ids == self.config.vlm_config.image_token_id).unsqueeze(-1).expand_as(inputs_embeds)          ...

[View in documentation](modular_colqwen2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, is_valid_image from ...process...

[View in documentation](modular_colqwen2.py_docs.md)

### `images_kwargs`

Occurrences: 7

Context: ...        "padding": "longest",         },         "images_kwargs": {             "data_format": "channels_first", ...

[View in documentation](modular_colqwen2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         suffix =...

[View in documentation](modular_colqwen2.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model.     ...

[View in documentation](modular_colqwen2.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...abels: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_colqwen2.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](modular_colqwen2.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...rt ModelOutput, auto_docstring, can_return_tuple, is_torch_available, logging from ..colpali.modeling_colpali import C...

[View in documentation](modular_colqwen2.py_docs.md)

### `is_valid_image`

Occurrences: 4

Context: ...tchFeature from ...image_utils import ImageInput, is_valid_image from ...processing_utils import MultiModalData, P...

[View in documentation](modular_colqwen2.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modular_colqwen2.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...eds is None:             inputs_embeds = self.vlm.language_model.embed_tokens(input_ids)              if pixel_val...

[View in documentation](modular_colqwen2.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...states if output_hidden_states else None          last_hidden_states = vlm_output[0]  # (batch_size, sequence_length, ...

[View in documentation](modular_colqwen2.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...                labels = return_data["input_ids"].masked_fill(return_data["token_type_ids"] == 0, -100)        ...

[View in documentation](modular_colqwen2.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ...pe)                 inputs_embeds = inputs_embeds.masked_scatter(image_mask, image_embeds)          vlm_output = s...

[View in documentation](modular_colqwen2.py_docs.md)

### `max_num_patches`

Occurrences: 1

Context: ...s, batch_first=True             )  # (batch_size, max_num_patches, pixel_values)              if return_token_type_...

[View in documentation](modular_colqwen2.py_docs.md)

### `merge_length`

Occurrences: 2

Context: ...   if image_grid_thw is not None:                 merge_length = self.image_processor.merge_size**2             ...

[View in documentation](modular_colqwen2.py_docs.md)

### `merge_size`

Occurrences: 5

Context: ...              merge_length = self.image_processor.merge_size**2                 index = 0                 for ...

[View in documentation](modular_colqwen2.py_docs.md)

### `model_input_names`

Occurrences: 5

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](modular_colqwen2.py_docs.md)

### `modeling_colpali`

Occurrences: 1

Context: ...tuple, is_torch_available, logging from ..colpali.modeling_colpali import ColPaliForRetrieval, ColPaliPreTrainedMode...

[View in documentation](modular_colqwen2.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...) or self.image_processor.merge_size              num_image_patches = [                 self.image_processor.get_numb...

[View in documentation](modular_colqwen2.py_docs.md)

### `num_image_tokens`

Occurrences: 3

Context: ...age_size in image_sizes             ]             num_image_tokens = [(num_patches // merge_size**2) for num_patches...

[View in documentation](modular_colqwen2.py_docs.md)

### `num_images`

Occurrences: 1

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):             The temporal, heig...

[View in documentation](modular_colqwen2.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...es             ]             num_image_tokens = [(num_patches // merge_size**2) for num_patches in num_image_pa...

[View in documentation](modular_colqwen2.py_docs.md)

### `num_patches_h`

Occurrences: 3

Context: ...d_thw: (batch_size, 3) where image_grid_thw[i] = (num_patches_h, num_patches_w, temporal_patch_size)             ...

[View in documentation](modular_colqwen2.py_docs.md)

### `num_patches_image_n`

Occurrences: 1

Context: ... )  # [(num_patches_image_0, pixel_values), ..., (num_patches_image_n, pixel_values)]              # Pad the list of pi...

[View in documentation](modular_colqwen2.py_docs.md)

### `num_patches_w`

Occurrences: 3

Context: ...ize, 3) where image_grid_thw[i] = (num_patches_h, num_patches_w, temporal_patch_size)             offsets = image...

[View in documentation](modular_colqwen2.py_docs.md)

### `output_attentions`

Occurrences: 7

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_colqwen2.py_docs.md)

### `output_hidden_states`

Occurrences: 8

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_colqwen2.py_docs.md)

### `output_kwargs`

Occurrences: 5

Context: ... when `images` is not `None`.         """         output_kwargs = self._merge_kwargs(             ColQwen2Process...

[View in documentation](modular_colqwen2.py_docs.md)

### `pad_sequence`

Occurrences: 1

Context: ... return_data["pixel_values"] = torch.nn.utils.rnn.pad_sequence(                 pixel_values, batch_first=True  ...

[View in documentation](modular_colqwen2.py_docs.md)

### `past_key_values`

Occurrences: 8

Context: ...size)`):         The embeddings of the model.     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modular_colqwen2.py_docs.md)

### `pixel_sequence`

Occurrences: 2

Context: ...       pixel_values = torch.cat(                 [pixel_sequence[:offset] for pixel_sequence, offset in zip(pixel_...

[View in documentation](modular_colqwen2.py_docs.md)

### `pixel_value`

Occurrences: 1

Context: ..._n, pixel_values)]              # Pad the list of pixel_value tensors to the same length along the sequence dim...

[View in documentation](modular_colqwen2.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](modular_colqwen2.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...e in image_processor_input_names if name not in ["pixel_values_videos", "video_grid_thw"]         ]         return toke...

[View in documentation](modular_colqwen2.py_docs.md)

### `position_ids`

Occurrences: 4

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_colqwen2.py_docs.md)

### `processing_colpali`

Occurrences: 1

Context: ...rRetrieval, ColPaliPreTrainedModel from ..colpali.processing_colpali import ColPaliProcessor from .configuration_colqw...

[View in documentation](modular_colqwen2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...e_utils import ImageInput, is_valid_image from ...processing_utils import MultiModalData, ProcessingKwargs, Processo...

[View in documentation](modular_colqwen2.py_docs.md)

### `proj_dtype`

Occurrences: 2

Context: ...batch_size, sequence_length, hidden_size)         proj_dtype = self.embedding_proj_layer.weight.dtype         ...

[View in documentation](modular_colqwen2.py_docs.md)

### `query_augmentation_token`

Occurrences: 1

Context: ... if suffix is None:                 suffix = self.query_augmentation_token * 10              texts_query: list[str] = []    ...

[View in documentation](modular_colqwen2.py_docs.md)

### `query_prefix`

Occurrences: 7

Context: ...enized and prepended to the image tokens.         query_prefix (`str`, *optional*): A prefix to be used for the ...

[View in documentation](modular_colqwen2.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](modular_colqwen2.py_docs.md)

### `return_data`

Occurrences: 9

Context: ...kwargs["text_kwargs"],             )              return_data = BatchFeature(data={**text_inputs, **image_input...

[View in documentation](modular_colqwen2.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         pixel_values: Opt...

[View in documentation](modular_colqwen2.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...rgb": True,         },         "common_kwargs": {"return_tensors": "pt"},     }   class ColQwen2Processor(ColPaliP...

[View in documentation](modular_colqwen2.py_docs.md)

### `return_token_type_ids`

Occurrences: 4

Context: ...wargs["text_kwargs"].pop("suffix", None)          return_token_type_ids = suffix is not None          if text is None and...

[View in documentation](modular_colqwen2.py_docs.md)

### `rope_deltas`

Occurrences: 1

Context: ...elf.config.use_return_dict          position_ids, rope_deltas = self.vlm.model.get_rope_index(             inpu...

[View in documentation](modular_colqwen2.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...dings (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         The embeddings of the mo...

[View in documentation](modular_colqwen2.py_docs.md)

### `temporal_patch_size`

Occurrences: 1

Context: ...mage_grid_thw[i] = (num_patches_h, num_patches_w, temporal_patch_size)             offsets = image_grid_thw[:, 1] * ima...

[View in documentation](modular_colqwen2.py_docs.md)

### `text_inputs`

Occurrences: 2

Context: ..."<|placeholder|>", self.image_token)              text_inputs = self.tokenizer(                 texts_doc,     ...

[View in documentation](modular_colqwen2.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": "longest",         }, ...

[View in documentation](modular_colqwen2.py_docs.md)

### `texts_doc`

Occurrences: 8

Context: ...f images or list of list of images")              texts_doc = [self.visual_prompt_prefix] * len(images)      ...

[View in documentation](modular_colqwen2.py_docs.md)

### `texts_query`

Occurrences: 3

Context: ...= self.query_augmentation_token * 10              texts_query: list[str] = []              for query in text:  ...

[View in documentation](modular_colqwen2.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...return_data["input_ids"].masked_fill(return_data["token_type_ids"] == 0, -100)                 return_data.update(...

[View in documentation](modular_colqwen2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](modular_colqwen2.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...             ColQwen2ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](modular_colqwen2.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](modular_colqwen2.py_docs.md)

### `torch`

Occurrences: 22

Context: ...Qwen2Config   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Co...

[View in documentation](modular_colqwen2.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License.  from dataclasses import dataclass from typing import Optional, Union  from ...cache_utils impor...

[View in documentation](modular_colqwen2.py_docs.md)

### `use_cache`

Occurrences: 5

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modular_colqwen2.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          position_ids, rope_deltas = self.vlm.mod...

[View in documentation](modular_colqwen2.py_docs.md)

### `video_grid_thw`

Occurrences: 2

Context: ...put_names if name not in ["pixel_values_videos", "video_grid_thw"]         ]         return tokenizer_input_names ...

[View in documentation](modular_colqwen2.py_docs.md)

### `video_pad`

Occurrences: 1

Context: ...kenizer.image_token         self.video_token = "<|video_pad|>" if not hasattr(tokenizer, "video_token") else ...

[View in documentation](modular_colqwen2.py_docs.md)

### `video_token`

Occurrences: 3

Context: ...e_token") else tokenizer.image_token         self.video_token = "<|video_pad|>" if not hasattr(tokenizer, "vide...

[View in documentation](modular_colqwen2.py_docs.md)

### `vision_data`

Occurrences: 3

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](modular_colqwen2.py_docs.md)

### `vision_end`

Occurrences: 1

Context: ..."<|im_start|>user\n<|vision_start|><|image_pad|><|vision_end|>Describe the image.<|im_end|><|endoftext|>"     ...

[View in documentation](modular_colqwen2.py_docs.md)

### `vision_start`

Occurrences: 1

Context: ...      visual_prompt_prefix = "<|im_start|>user\n<|vision_start|><|image_pad|><|vision_end|>Describe the image.<|...

[View in documentation](modular_colqwen2.py_docs.md)

### `visual_prompt_prefix`

Occurrences: 7

Context: ...     in a chat into a tokenizable string.         visual_prompt_prefix (`str`, *optional*): A string that gets tokenized...

[View in documentation](modular_colqwen2.py_docs.md)

### `vlm_config`

Occurrences: 1

Context: ...= (                     (input_ids == self.config.vlm_config.image_token_id).unsqueeze(-1).expand_as(inputs_em...

[View in documentation](modular_colqwen2.py_docs.md)

### `vlm_hidden_states`

Occurrences: 2

Context: ...cache_position=cache_position,         )          vlm_hidden_states = vlm_output.hidden_states if output_hidden_state...

[View in documentation](modular_colqwen2.py_docs.md)

### `vlm_output`

Occurrences: 5

Context: ...masked_scatter(image_mask, image_embeds)          vlm_output = self.vlm.model(             input_ids=None,    ...

[View in documentation](modular_colqwen2.py_docs.md)

