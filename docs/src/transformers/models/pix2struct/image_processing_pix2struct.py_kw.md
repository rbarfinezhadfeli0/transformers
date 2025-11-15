# Keywords: image_processing_pix2struct.py

**File**: `src/transformers/models/pix2struct/image_processing_pix2struct.py`
**Keywords extracted**: 111

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...b_download  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import con...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import convert_to_rgb, n...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `ChannelDimension`

Occurrences: 24

Context: ...at, to_pil_image from ...image_utils import (     ChannelDimension,     ImageInput,     get_image_size,     infer_ch...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `ChildProcessError`

Occurrences: 1

Context: ...ader: str, input_data_format: Optional[Union[str, ChildProcessError]] = None, **kwargs ):     """     Renders the inp...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `Image`

Occurrences: 12

Context: ...rmissions and # limitations under the License. """Image processor class for Pix2Struct."""  import io imp...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `ImageDraw`

Occurrences: 3

Context: ...:     import textwrap      from PIL import Image, ImageDraw, ImageFont  if is_torch_available():     import t...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `ImageFont`

Occurrences: 2

Context: ...t textwrap      from PIL import Image, ImageDraw, ImageFont  if is_torch_available():     import torch  logge...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ......image_utils import (     ChannelDimension,     ImageInput,     get_image_size,     infer_channel_dimension_...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...  valid_images, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, is_torch_availab...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `Optional`

Occurrences: 16

Context: ...uct."""  import io import math from typing import Optional, Union  import numpy as np from huggingface_hub i...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `Pix2StructImageProcessor`

Occurrences: 2

Context: ...nnelDimension.LAST)      return new_image   class Pix2StructImageProcessor(BaseImageProcessor):     r"""     Constructs a Pi...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `Pix2StructImageProcessorKwargs`

Occurrences: 2

Context: ...e__) DEFAULT_FONT_PATH = "ybelkada/fonts"   class Pix2StructImageProcessorKwargs(ImagesKwargs, total=False):     """     max_patch...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, is_torch_available, is_vision_available, logging...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `TextWrapper`

Occurrences: 1

Context: ... more than 80 characters.      wrapper = textwrap.TextWrapper(width=80)     lines = wrapper.wrap(text=text)    ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...get("data_format") is not None:             raise ValueError("data_format is not an accepted input as the outp...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..._kwargs = Pix2StructImageProcessorKwargs      def __init__(         self,         do_convert_rgb: bool = Tru...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `adjusted_stddev`

Occurrences: 2

Context: ...p.mean(image)         std = np.std(image)         adjusted_stddev = max(std, 1.0 / math.sqrt(np.prod(image.shape)))...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ..._width),             mode="bilinear",             align_corners=False,             antialias=True,         ).sque...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ..."      model_input_names = ["flattened_patches", "attention_mask"]     valid_kwargs = Pix2StructImageProcessorKwar...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `attention_masks`

Occurrences: 2

Context: ...         # create attention mask in numpy         attention_masks = [(image.sum(axis=-1) != 0).astype(np.float32) f...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `background_color`

Occurrences: 4

Context: ...ize: int = 36,     text_color: str = "black",     background_color: str = "white",     left_padding: int = 5,     ri...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `bottom_padding`

Occurrences: 3

Context: ...t_padding: int = 5,     top_padding: int = 5,     bottom_padding: int = 5,     font_bytes: Optional[bytes] = None,...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `channels_first`

Occurrences: 3

Context: ...mat of the image. Can be either "ChannelDimension.channels_first" or             "ChannelDimension.channels_last"....

[View in documentation](image_processing_pix2struct.py_docs.md)

### `channels_last`

Occurrences: 3

Context: ....channels_first" or             "ChannelDimension.channels_last".      Returns:         `np.ndarray`: The image w...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `col_ids`

Occurrences: 5

Context: ...(1, columns).reshape([rows * columns, 1])         col_ids = torch.arange(columns).reshape([1, columns]).rep...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...sor, BatchFeature from ...image_transforms import convert_to_rgb, normalize, to_channel_dimension_format, to_pil_i...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `data_format`

Occurrences: 9

Context: ...der (`str`):             The header text.         data_format (`Union[ChannelDimension, str]`, *optional*):    ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ... a Pix2Struct image processor.      Args:         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `do_normalize`

Occurrences: 13

Context: ...     Whether to convert the image to RGB.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `encoded_outputs`

Occurrences: 2

Context: ....astype(np.float32) for image in images]          encoded_outputs = BatchFeature(             data={"flattened_patc...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `extract_flattened_patches`

Occurrences: 3

Context: ...max_patches         self.is_vqa = is_vqa      def extract_flattened_patches(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `flattened_patches`

Occurrences: 2

Context: ... input images.     """      model_input_names = ["flattened_patches", "attention_mask"]     valid_kwargs = Pix2Struct...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `font_bytes`

Occurrences: 8

Context: ...adding: int = 5,     bottom_padding: int = 5,     font_bytes: Optional[bytes] = None,     font_path: Optional[...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `font_path`

Occurrences: 9

Context: ... = 5,     font_bytes: Optional[bytes] = None,     font_path: Optional[str] = None, ) -> Image.Image:     """ ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...n.FIRST, input_data_format)         image = torch.from_numpy(image)          patch_height, patch_width = patch...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...mport (     ChannelDimension,     ImageInput,     get_image_size,     infer_channel_dimension_format,     make_fla...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__) DEFAULT_FONT_PATH = "ybelkada/fonts"   ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `header_image`

Occurrences: 5

Context: ...(image, input_data_format=input_data_format)      header_image = render_text(header, **kwargs)     new_width = m...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `header_text`

Occurrences: 11

Context: ...age processor is for the VQA task. If `True` and `header_text` is passed in, text is         rendered onto the ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...n  import numpy as np from huggingface_hub import hf_hub_download  from ...image_processing_utils import BaseImageP...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `https`

Occurrences: 5

Context: ...Optional[Union[list[str], str]]   # adapted from: https://discuss.pytorch.org/t/tf-image-extract-patches-...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...g import Optional, Union  import numpy as np from huggingface_hub import hf_hub_download  from ...image_processing_...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `image_channels`

Occurrences: 4

Context: ...# [1, rows, columns, patch_height * patch_width * image_channels]         patches = torch_extract_patches(image, p...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `image_height`

Occurrences: 5

Context: ...h = text_width + left_padding + right_padding     image_height = text_height + top_padding + bottom_padding     ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ... """         Normalize an image. image = (image - image_mean) / image_std.          Args:             image (`...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...m huggingface_hub import hf_hub_download  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...ext to render as a header. Only has an effect if `image_processor.is_vqa` is `True`.     """      max_patches: int ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ormalize an image. image = (image - image_mean) / image_std.          Args:             image (`np.ndarray`):...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `image_tensor`

Occurrences: 10

Context: ...hes-in-pytorch/171409/2 def torch_extract_patches(image_tensor, patch_height, patch_width):     """     Utility ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import convert_to_rgb, normalize, to_channel_dime...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...to_channel_dimension_format, to_pil_image from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `image_width`

Occurrences: 5

Context: ... image with a bit of padding around the text.     image_width = text_width + left_padding + right_padding     i...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...lable, is_vision_available, logging from ...utils.import_utils import requires_backends   if is_vision_available...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...imension,     ImageInput,     get_image_size,     infer_channel_dimension_format,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `input_data_format`

Occurrences: 17

Context: ...ender_header(     image: np.ndarray, header: str, input_data_format: Optional[Union[str, ChildProcessError]] = None, ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, is_torch_available, is_vision_available, logging from ...utils.impor...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...m ...utils import TensorType, is_torch_available, is_vision_available, logging from ...utils.import_utils import requir...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `is_vqa`

Occurrences: 11

Context: ...ruct paper and code, the patch size is 16x16.     is_vqa (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `left_padding`

Occurrences: 4

Context: ..."black",     background_color: str = "white",     left_padding: int = 5,     right_padding: int = 5,     top_pad...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ......

[View in documentation](image_processing_pix2struct.py_docs.md)

### `math`

Occurrences: 5

Context: ...cessor class for Pix2Struct."""  import io import math from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `max_patches`

Occurrences: 24

Context: ...sorKwargs(ImagesKwargs, total=False):     """     max_patches (`int`, *optional*):         Maximum number of pa...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...     rendered onto the input images.     """      model_input_names = ["flattened_patches", "attention_mask"]     val...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `new_header_height`

Occurrences: 4

Context: ...int(image.height * (new_width / image.width))     new_header_height = int(header_image.height * (new_width / header_i...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `new_height`

Occurrences: 3

Context: ...width = max(header_image.width, image.width)      new_height = int(image.height * (new_width / image.width))  ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `new_image`

Occurrences: 9

Context: ...e.height * (new_width / header_image.width))      new_image = Image.new("RGB", (new_width, new_height + new_h...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `new_width`

Occurrences: 6

Context: ... header_image = render_text(header, **kwargs)     new_width = max(header_image.width, image.width)      new_h...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `normalize`

Occurrences: 7

Context: ...e from ...image_transforms import convert_to_rgb, normalize, to_channel_dimension_format, to_pil_image from ....

[View in documentation](image_processing_pix2struct.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...rns a tensor of shape     (1, `rows`, `columns`, `num_channels`x `patch_height` x `patch_width`).      Args:    ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `num_feasible_cols`

Occurrences: 2

Context: ..._height / patch_height), max_patches), 1)         num_feasible_cols = max(min(math.floor(scale * image_width / patch_...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `num_feasible_rows`

Occurrences: 2

Context: ...ge_height) * (patch_width / image_width))         num_feasible_rows = max(min(math.floor(scale * image_height / patch...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...t math from typing import Optional, Union  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `patch_height`

Occurrences: 17

Context: .../171409/2 def torch_extract_patches(image_tensor, patch_height, patch_width):     """     Utility function to ex...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `patch_size`

Occurrences: 21

Context: ...        Maximum number of patches to extract.     patch_size (`dict[str, int]`, *optional*, defaults to `{"hei...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `patch_width`

Occurrences: 17

Context: ...torch_extract_patches(image_tensor, patch_height, patch_width):     """     Utility function to extract patches...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `patches_shape`

Occurrences: 4

Context: ...atches(image, patch_height, patch_width)          patches_shape = patches.shape         rows = patches_shape[1]  ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...verridden by the `do_normalize` parameter in the `preprocess`             method. According to Pix2Struct pape...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `preprocessing_utils`

Occurrences: 3

Context: ...52c1d92b3bbd2550a7399123/pix2struct/preprocessing/preprocessing_utils.py#L106 def render_text(     text: str,     text_...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     to_numpy_array,     valid_images, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `render_header`

Occurrences: 3

Context: ...ruct/preprocessing/preprocessing_utils.py#L87 def render_header(     image: np.ndarray, header: str, input_data_f...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `render_text`

Occurrences: 3

Context: ...uct/preprocessing/preprocessing_utils.py#L106 def render_text(     text: str,     text_size: int = 36,     text...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `requires_backends`

Occurrences: 5

Context: ...ilable, logging from ...utils.import_utils import requires_backends   if is_vision_available():     import textwrap  ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `resized_height`

Occurrences: 2

Context: ...ge_width / patch_width), max_patches), 1)         resized_height = max(num_feasible_rows * patch_height, 1)       ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `resized_width`

Occurrences: 2

Context: ... max(num_feasible_rows * patch_height, 1)         resized_width = max(num_feasible_cols * patch_width, 1)        ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ch_size: Optional[dict[str, int]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `right_padding`

Occurrences: 3

Context: ...or: str = "white",     left_padding: int = 5,     right_padding: int = 5,     top_padding: int = 5,     bottom_pa...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `row_ids`

Occurrences: 5

Context: ...s, depth])          # [rows * columns, 1]         row_ids = torch.arange(rows).reshape([rows, 1]).repeat(1,...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `temp_draw`

Occurrences: 2

Context: ...ight in pixels when     # rendering the text.     temp_draw = ImageDraw.Draw(Image.new("RGB", (1, 1), backgro...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hes": images, "attention_mask": attention_masks}, tensor_type=return_tensors         )          return encoded_...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `text_color`

Occurrences: 3

Context: ...text(     text: str,     text_size: int = 36,     text_color: str = "black",     background_color: str = "whit...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `text_height`

Occurrences: 2

Context: ... (1, 1), background_color))     _, _, text_width, text_height = temp_draw.textbbox((0, 0), wrapped_text, font) ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `text_size`

Occurrences: 3

Context: ...utils.py#L106 def render_text(     text: str,     text_size: int = 36,     text_color: str = "black",     bac...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `text_width`

Occurrences: 2

Context: ...e.new("RGB", (1, 1), background_color))     _, _, text_width, text_height = temp_draw.textbbox((0, 0), wrapped...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `textwrap`

Occurrences: 2

Context: ...s_backends   if is_vision_available():     import textwrap      from PIL import Image, ImageDraw, ImageFont ...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 3

Context: ...mage_transforms import convert_to_rgb, normalize, to_channel_dimension_format, to_pil_image from ...image_utils import (     Ch...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `to_numpy_array`

Occurrences: 4

Context: ...mension_format,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...processing_utils imp...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `to_pil_image`

Occurrences: 2

Context: ...t_to_rgb, normalize, to_channel_dimension_format, to_pil_image from ...image_utils import (     ChannelDimension...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `top_padding`

Occurrences: 4

Context: ...padding: int = 5,     right_padding: int = 5,     top_padding: int = 5,     bottom_padding: int = 5,     font_b...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `torch`

Occurrences: 17

Context: ...w, ImageFont  if is_torch_available():     import torch  logger = logging.get_logger(__name__) DEFAULT_FO...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `torch_extract_patches`

Occurrences: 3

Context: .../tf-image-extract-patches-in-pytorch/171409/2 def torch_extract_patches(image_tensor, patch_height, patch_width):     """...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ss for Pix2Struct."""  import io import math from typing import Optional, Union  import numpy as np from h...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...mes = ["flattened_patches", "attention_mask"]     valid_kwargs = Pix2StructImageProcessorKwargs      def __init_...

[View in documentation](image_processing_pix2struct.py_docs.md)

### `wrapped_text`

Occurrences: 3

Context: ...width=80)     lines = wrapper.wrap(text=text)     wrapped_text = "\n".join(lines)      if font_bytes is not None...

[View in documentation](image_processing_pix2struct.py_docs.md)

