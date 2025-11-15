# Keywords: processing_video_llava.py

**File**: `src/transformers/models/video_llava/processing_video_llava.py`
**Keywords extracted**: 64

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput, get_image_...

[View in documentation](processing_video_llava.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_video_llava.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...ls import BatchFeature from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processin...

[View in documentation](processing_video_llava.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 4

Context: ...tionalities of [`VideoLlavaImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~VideoLlavaProcessor.__call__`] ...

[View in documentation](processing_video_llava.py_docs.md)

### `NumPy`

Occurrences: 4

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case ...

[View in documentation](processing_video_llava.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...sor class for VideoLlava. """  from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](processing_video_llava.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...essorMixin from ...tokenization_utils_base import PaddingStrategy, PreTokenizedInput, TextInput, TruncationStrategy...

[View in documentation](processing_video_llava.py_docs.md)

### `PreTokenizedInput`

Occurrences: 5

Context: .....tokenization_utils_base import PaddingStrategy, PreTokenizedInput, TextInput, TruncationStrategy from ...utils impo...

[View in documentation](processing_video_llava.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...e, to_numpy_array from ...processing_utils import ProcessorMixin from ...tokenization_utils_base import PaddingStr...

[View in documentation](processing_video_llava.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. In case of a NumPy array/...

[View in documentation](processing_video_llava.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...extInput, TruncationStrategy from ...utils import TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](processing_video_llava.py_docs.md)

### `TextInput`

Occurrences: 5

Context: ...s_base import PaddingStrategy, PreTokenizedInput, TextInput, TruncationStrategy from ...utils import TensorTy...

[View in documentation](processing_video_llava.py_docs.md)

### `TruncationStrategy`

Occurrences: 2

Context: ...rt PaddingStrategy, PreTokenizedInput, TextInput, TruncationStrategy from ...utils import TensorType, logging   logger...

[View in documentation](processing_video_llava.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...d not isinstance(text[0], str):             raise TypeError("Invalid input text. Please provide a string, or ...

[View in documentation](processing_video_llava.py_docs.md)

### `VideoLlava`

Occurrences: 3

Context: ...ations under the License. """ Processor class for VideoLlava. """  from typing import Optional, Union  import ...

[View in documentation](processing_video_llava.py_docs.md)

### `VideoLlavaImageProcessor`

Occurrences: 4

Context: ...vaProcessor`] offers all the functionalities of [`VideoLlavaImageProcessor`] and [`LlamaTokenizerFast`]. See the     [`~Vide...

[View in documentation](processing_video_llava.py_docs.md)

### `VideoLlavaProcessor`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class VideoLlavaProcessor(ProcessorMixin):     r"""     Constructs a VideoL...

[View in documentation](processing_video_llava.py_docs.md)

### `VideoLlavaVideoProcessor`

Occurrences: 1

Context: ...r is a required input.         video_processor ([`VideoLlavaVideoProcessor`], *optional*):             The video processor i...

[View in documentation](processing_video_llava.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...kenizerFast`]. See the     [`~VideoLlavaProcessor.__call__`] and [`~VideoLlavaProcessor.decode`] for more in...

[View in documentation](processing_video_llava.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...pended, no need to set this arg.     """      def __init__(         self,         image_processor=None,     ...

[View in documentation](processing_video_llava.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_video_llava.py_docs.md)

### `chat_template`

Occurrences: 4

Context: ...cial token used to denote video location.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](processing_video_llava.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...deo_token         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_token)         self.video_token_id = t...

[View in documentation](processing_video_llava.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](processing_video_llava.py_docs.md)

### `encoded_images`

Occurrences: 3

Context: ...a = {}         if images is not None:             encoded_images = self.image_processor(images=images, return_tens...

[View in documentation](processing_video_llava.py_docs.md)

### `encoded_videos`

Occurrences: 4

Context: ...text]          if videos is not None:             encoded_videos = self.video_processor(videos=videos, return_tens...

[View in documentation](processing_video_llava.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](processing_video_llava.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...tchFeature from ...image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import P...

[View in documentation](processing_video_llava.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ils import TensorType, logging   logger = logging.get_logger(__name__)   class VideoLlavaProcessor(ProcessorMi...

[View in documentation](processing_video_llava.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         image_processor ([`VideoLlavaImageProcessor`], *optional*):      ...

[View in documentation](processing_video_llava.py_docs.md)

### `image_token`

Occurrences: 9

Context: ...      Should be same as in model's config         image_token (`str`, *optional*, defaults to `"<image>"`):    ...

[View in documentation](processing_video_llava.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...zer, "video_token") else video_token         self.image_token_id = tokenizer.convert_tokens_to_ids(self.image_toke...

[View in documentation](processing_video_llava.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput, get_image_size, to_numpy_array...

[View in documentation](processing_video_llava.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ure`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_video_llava.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_video_llava.py_docs.md)

### `max_length`

Occurrences: 8

Context: ...n[bool, str, TruncationStrategy]] = None,         max_length: Optional[int] = None,         return_tensors: Op...

[View in documentation](processing_video_llava.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_video_llava.py_docs.md)

### `num_additional_image_tokens`

Occurrences: 6

Context: ...     in a chat into a tokenizable string.         num_additional_image_tokens (`int`, *optional*, defaults to 1):             N...

[View in documentation](processing_video_llava.py_docs.md)

### `num_frames`

Occurrences: 2

Context: ... width = get_image_size(one_video[0])             num_frames = one_video.shape[0]  # frame dim is always after...

[View in documentation](processing_video_llava.py_docs.md)

### `num_image_tokens`

Occurrences: 7

Context: ...mages.get("pixel_values_images")[0]))             num_image_tokens = (height // self.patch_size) * (width // self.pa...

[View in documentation](processing_video_llava.py_docs.md)

### `num_video_tokens`

Occurrences: 2

Context: ...s += self.num_additional_image_tokens             num_video_tokens = num_image_tokens * num_frames             text ...

[View in documentation](processing_video_llava.py_docs.md)

### `numpy`

Occurrences: 1

Context: .... """  from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](processing_video_llava.py_docs.md)

### `one_video`

Occurrences: 7

Context: ...         data.update(encoded_videos)              one_video = encoded_videos.get("pixel_values_videos")[0]   ...

[View in documentation](processing_video_llava.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...       The tokenizer is a required input.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](processing_video_llava.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_video_llava.py_docs.md)

### `pixel_values_images`

Occurrences: 1

Context: ...get_image_size(to_numpy_array(encoded_images.get("pixel_values_images")[0]))             num_image_tokens = (height // ...

[View in documentation](processing_video_llava.py_docs.md)

### `pixel_values_videos`

Occurrences: 3

Context: ...rned when `images` is not `None`.             - **pixel_values_videos** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_video_llava.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...mageInput, get_image_size, to_numpy_array from ...processing_utils import ProcessorMixin from ...tokenization_utils_...

[View in documentation](processing_video_llava.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_video_llava.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...        max_length: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = TensorType.PY...

[View in documentation](processing_video_llava.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...t_inputs)          return BatchFeature(data=data, tensor_type=return_tensors)   __all__ = ["VideoLlavaProcessor...

[View in documentation](processing_video_llava.py_docs.md)

### `text_inputs`

Occurrences: 3

Context: ... * num_video_tokens) for sample in text]          text_inputs = self.tokenizer(             text,             r...

[View in documentation](processing_video_llava.py_docs.md)

### `to_numpy_array`

Occurrences: 3

Context: ......image_utils import ImageInput, get_image_size, to_numpy_array from ...processing_utils import ProcessorMixin fr...

[View in documentation](processing_video_llava.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ......processing_utils import ProcessorMixin from ...tokenization_utils_base import PaddingStrategy, PreTokenizedInput, TextIn...

[View in documentation](processing_video_llava.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """ Processor class for VideoLlava. """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_video_llava.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ... The image processor is a required input.         video_processor ([`VideoLlavaVideoProcessor`], *optional*):      ...

[View in documentation](processing_video_llava.py_docs.md)

### `video_token`

Occurrences: 9

Context: ...cial token used to denote image location.         video_token (`str`, *optional*, defaults to `"<video>"`):    ...

[View in documentation](processing_video_llava.py_docs.md)

### `video_token_id`

Occurrences: 1

Context: ...vert_tokens_to_ids(self.image_token)         self.video_token_id = tokenizer.convert_tokens_to_ids(self.video_toke...

[View in documentation](processing_video_llava.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 5

Context: ...        Patch size from the vision tower.         vision_feature_select_strategy (`str`, *optional*, defaults to `"default"`):    ...

[View in documentation](processing_video_llava.py_docs.md)

