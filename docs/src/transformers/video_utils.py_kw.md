# Keywords: video_utils.py

**File**: `src/transformers/video_utils.py`
**Keywords extracted**: 145

---

## Keyword Index

### `BytesIO`

Occurrences: 4

Context: ...taclasses import dataclass, fields from io import BytesIO from typing import NewType, Optional, Union from ...

[View in documentation](video_utils.py_docs.md)

### `Callable`

Occurrences: 13

Context: ...rt os import warnings from collections.abc import Callable, Iterable, Mapping from contextlib import redirec...

[View in documentation](video_utils.py_docs.md)

### `ChannelDimension`

Occurrences: 18

Context: ...channel_dimension_format from .image_utils import ChannelDimension, infer_channel_dimension_format, is_valid_image f...

[View in documentation](video_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](video_utils.py_docs.md)

### `ImageOps`

Occurrences: 1

Context: ..._available():     import PIL.Image     import PIL.ImageOps      if is_torchvision_available():         from ...

[View in documentation](video_utils.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...  if not is_yt_dlp_available():             raise ImportError("To load a video from YouTube url you have  to in...

[View in documentation](video_utils.py_docs.md)

### `IndexError`

Occurrences: 1

Context: ...in videos for image_paths in sublist]     except (IndexError, TypeError):         pass      if isinstance(vide...

[View in documentation](video_utils.py_docs.md)

### `NewType`

Occurrences: 3

Context: ... fields from io import BytesIO from typing import NewType, Optional, Union from urllib.parse import urlpars...

[View in documentation](video_utils.py_docs.md)

### `PIL.Image`

Occurrences: 6

Context: ...ackends, )   if is_vision_available():     import PIL.Image     import PIL.ImageOps      if is_torchvision_av...

[View in documentation](video_utils.py_docs.md)

### `PIL.ImageOps`

Occurrences: 1

Context: ...sion_available():     import PIL.Image     import PIL.ImageOps      if is_torchvision_available():         from ...

[View in documentation](video_utils.py_docs.md)

### `PaddingMode`

Occurrences: 9

Context: ...import numpy as np  from .image_transforms import PaddingMode, to_channel_dimension_format from .image_utils im...

[View in documentation](video_utils.py_docs.md)

### `TypeError`

Occurrences: 3

Context: ...r image_paths in sublist]     except (IndexError, TypeError):         pass      if isinstance(videos, str) or...

[View in documentation](video_utils.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...or self.frames_indices is None:             raise ValueError("Cannot infer video `timestamps` when `fps` or `f...

[View in documentation](video_utils.py_docs.md)

### `VideoCapture`

Occurrences: 1

Context: ..._opencv, ["cv2"])     import cv2      video = cv2.VideoCapture(video_path)     total_num_frames = int(video.get(...

[View in documentation](video_utils.py_docs.md)

### `VideoDecoder`

Occurrences: 2

Context: ...torchcodec"])     from torchcodec.decoders import VideoDecoder      decoder = VideoDecoder(         video_path, ...

[View in documentation](video_utils.py_docs.md)

### `VideoInput`

Occurrences: 7

Context: ... NewType("URL", str) Path = NewType("Path", str)  VideoInput = Union[     list["PIL.Image.Image"],     np.ndar...

[View in documentation](video_utils.py_docs.md)

### `VideoMetadata`

Occurrences: 28

Context: ...Path],     list[list[Path]], ]   @dataclass class VideoMetadata(Mapping):     total_num_frames: int     fps: Opti...

[View in documentation](video_utils.py_docs.md)

### `VideoMetadataType`

Occurrences: 2

Context: ...key):                 setattr(self, key, value)   VideoMetadataType = Union[     VideoMetadata, dict, list[Union[dict...

[View in documentation](video_utils.py_docs.md)

### `VideoReader`

Occurrences: 2

Context: ..._video_decord, ["decord"])     from decord import VideoReader, cpu      vr = VideoReader(uri=video_path, ctx=cp...

[View in documentation](video_utils.py_docs.md)

### `YouTube`

Occurrences: 1

Context: ...          raise ImportError("To load a video from YouTube url you have  to install `yt_dlp` first.")       ...

[View in documentation](video_utils.py_docs.md)

### `YoutubeDL`

Occurrences: 2

Context: ...oad_video, ["yt_dlp"])         from yt_dlp import YoutubeDL          buffer = BytesIO()         with redirect...

[View in documentation](video_utils.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...(self):         return len(fields(self))      def __getitem__(self, item):         return getattr(self, item)  ...

[View in documentation](video_utils.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...ames_indices: Optional[list[int]] = None      def __iter__(self):         return (f.name for f in fields(sel...

[View in documentation](video_utils.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...   return (f.name for f in fields(self))      def __len__(self):         return len(fields(self))      def ...

[View in documentation](video_utils.py_docs.md)

### `__setitem__`

Occurrences: 1

Context: ...tem):         return getattr(self, item)      def __setitem__(self, key, value):         return setattr(self, k...

[View in documentation](video_utils.py_docs.md)

### `_expand_for_data_format`

Occurrences: 3

Context: ... = infer_channel_dimension_format(video)      def _expand_for_data_format(values):         """         Convert values to be...

[View in documentation](video_utils.py_docs.md)

### `after_height`

Occurrences: 1

Context: ...of three formats:             - `((before_height, after_height), (before_width, after_width))` unique pad widths...

[View in documentation](video_utils.py_docs.md)

### `after_width`

Occurrences: 1

Context: ...- `((before_height, after_height), (before_width, after_width))` unique pad widths for each axis.             -...

[View in documentation](video_utils.py_docs.md)

### `av_guess_frame_rate`

Occurrences: 1

Context: ...ms.video[0].average_rate  # should we better use `av_guess_frame_rate`?     duration = total_num_frames / video_fps if ...

[View in documentation](video_utils.py_docs.md)

### `average_fps`

Occurrences: 1

Context: ...adata.num_frames     video_fps = decoder.metadata.average_fps     metadata = VideoMetadata(         total_num_f...

[View in documentation](video_utils.py_docs.md)

### `average_rate`

Occurrences: 1

Context: ...frames     video_fps = container.streams.video[0].average_rate  # should we better use `av_guess_frame_rate`?   ...

[View in documentation](video_utils.py_docs.md)

### `before_height`

Occurrences: 1

Context: ...es. Can be one of three formats:             - `((before_height, after_height), (before_width, after_width))` uni...

[View in documentation](video_utils.py_docs.md)

### `before_width`

Occurrences: 1

Context: ...:             - `((before_height, after_height), (before_width, after_width))` unique pad widths for each axis. ...

[View in documentation](video_utils.py_docs.md)

### `bytes_obj`

Occurrences: 2

Context: ...L() as f:             f.download([video])         bytes_obj = buffer.getvalue()         file_obj = BytesIO(by...

[View in documentation](video_utils.py_docs.md)

### `channel_dim`

Occurrences: 7

Context: ..._metadata   def get_video_size(video: np.ndarray, channel_dim: Optional[ChannelDimension] = None) -> tuple[int,...

[View in documentation](video_utils.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output video. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: video in (num_fram...

[View in documentation](video_utils.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: video in (num_frame...

[View in documentation](video_utils.py_docs.md)

### `class`

Occurrences: 1

Context: ... list[Path],     list[list[Path]], ]   @dataclass class VideoMetadata(Mapping):     total_num_frames: int...

[View in documentation](video_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...nder the License.  import os import warnings from collections.abc import Callable, Iterable, Mapping from contextli...

[View in documentation](video_utils.py_docs.md)

### `constant_values`

Occurrences: 4

Context: ...    mode: PaddingMode = PaddingMode.CONSTANT,     constant_values: Union[float, Iterable[float]] = 0.0,     data_fo...

[View in documentation](video_utils.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...tions.abc import Callable, Iterable, Mapping from contextlib import redirect_stdout from dataclasses import da...

[View in documentation](video_utils.py_docs.md)

### `convert_pil_frames_to_video`

Occurrences: 3

Context: ...n np.min(video) >= 0 and np.max(video) <= 1   def convert_pil_frames_to_video(videos: list[VideoInput]) -> list[Union[np.ndarra...

[View in documentation](video_utils.py_docs.md)

### `convert_to_rgb`

Occurrences: 1

Context: ...es_fn, **kwargs)     return video, metadata   def convert_to_rgb(     video: np.ndarray,     input_data_format: Op...

[View in documentation](video_utils.py_docs.md)

### `data_format`

Occurrences: 4

Context: ..._values: Union[float, Iterable[float]] = 0.0,     data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](video_utils.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...ib import redirect_stdout from dataclasses import dataclass, fields from io import BytesIO from typing import...

[View in documentation](video_utils.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...pping from contextlib import redirect_stdout from dataclasses import dataclass, fields from io import BytesIO f...

[View in documentation](video_utils.py_docs.md)

### `decord`

Occurrences: 9

Context: ...oMetadata` object.     """     # Lazy import from decord     requires_backends(read_video_decord, ["decord...

[View in documentation](video_utils.py_docs.md)

### `default_sample_indices_fn`

Occurrences: 2

Context: ..._num_frames).astype(int)     return indices   def default_sample_indices_fn(metadata: VideoMetadata, num_frames=None, fps=Non...

[View in documentation](video_utils.py_docs.md)

### `duration_seconds`

Occurrences: 1

Context: ... fps=video_fps,         duration=decoder.metadata.duration_seconds,         video_backend="torchcodec",         heig...

[View in documentation](video_utils.py_docs.md)

### `end_index`

Occurrences: 2

Context: ...kwargs)     frames = []     container.seek(0)     end_index = indices[-1]     for i, frame in enumerate(conta...

[View in documentation](video_utils.py_docs.md)

### `end_pts`

Occurrences: 1

Context: ...       video_path,         start_pts=0.0,         end_pts=None,         pts_unit="sec",         output_form...

[View in documentation](video_utils.py_docs.md)

### `file_obj`

Occurrences: 4

Context: ...o])         bytes_obj = buffer.getvalue()         file_obj = BytesIO(bytes_obj)     elif video.startswith("h...

[View in documentation](video_utils.py_docs.md)

### `flat_videos_list`

Occurrences: 6

Context: ...   # Recursively flatten any nested structure     flat_videos_list = []     for item in videos:         if isinstanc...

[View in documentation](video_utils.py_docs.md)

### `fn_kwargs`

Occurrences: 2

Context: ...:          def sample_indices_fn_func(metadata, **fn_kwargs):             return default_sample_indices_fn(me...

[View in documentation](video_utils.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...//"):         file_obj = BytesIO(httpx.get(video, follow_redirects=True).content)     elif os.path.isfile(video):   ...

[View in documentation](video_utils.py_docs.md)

### `frame_idx`

Occurrences: 2

Context: ...s` or `frames_indices` is None.")         return [frame_idx / self.fps for frame_idx in self.frames_indices] ...

[View in documentation](video_utils.py_docs.md)

### `frames_indices`

Occurrences: 12

Context: ... None     video_backend: Optional[str] = None     frames_indices: Optional[list[int]] = None      def __iter__(sel...

[View in documentation](video_utils.py_docs.md)

### `from`

Occurrences: 23

Context: ...ons under the License.  import os import warnings from collections.abc import Callable, Iterable, Mappin...

[View in documentation](video_utils.py_docs.md)

### `get_avg_fps`

Occurrences: 1

Context: ...# decord has problems with gpu     video_fps = vr.get_avg_fps()     total_num_frames = len(vr)     duration = t...

[View in documentation](video_utils.py_docs.md)

### `get_batch`

Occurrences: 1

Context: ...es_fn(metadata=metadata, **kwargs)     video = vr.get_batch(indices).asnumpy()      metadata.update(         ...

[View in documentation](video_utils.py_docs.md)

### `get_frames_at`

Occurrences: 1

Context: ...(metadata=metadata, **kwargs)     video = decoder.get_frames_at(indices=indices).data.contiguous()     metadata.f...

[View in documentation](video_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)  URL = NewType("URL", str) Path = NewTy...

[View in documentation](video_utils.py_docs.md)

### `get_uniform_frame_indices`

Occurrences: 2

Context: ...(f"Unsupported data format: {channel_dim}")   def get_uniform_frame_indices(total_num_frames: int, num_frames: Optional[int] ...

[View in documentation](video_utils.py_docs.md)

### `get_video_size`

Occurrences: 3

Context: ...ist(range(len(video))),                 "height": get_video_size(video)[0] if is_valid_video(video) else None,    ...

[View in documentation](video_utils.py_docs.md)

### `given`

Occurrences: 3

Context: ...lt metadata and fill attributes we can infer from given video         video_metadata = [             {   ...

[View in documentation](video_utils.py_docs.md)

### `group_videos_by_shape`

Occurrences: 1

Context: ...mat is not None else video     return video   def group_videos_by_shape(     videos: list["torch.Tensor"], ) -> tuple[dic...

[View in documentation](video_utils.py_docs.md)

### `grouped_videos`

Occurrences: 8

Context: ...d index in the grouped list as value.     """     grouped_videos = {}     grouped_videos_index = {}     for i, vid...

[View in documentation](video_utils.py_docs.md)

### `grouped_videos_index`

Occurrences: 7

Context: ...ist as value.     """     grouped_videos = {}     grouped_videos_index = {}     for i, video in enumerate(videos):      ...

[View in documentation](video_utils.py_docs.md)

### `httpx`

Occurrences: 2

Context: ..., Union from urllib.parse import urlparse  import httpx import numpy as np  from .image_transforms import...

[View in documentation](video_utils.py_docs.md)

### `image_paths`

Occurrences: 2

Context: ...stance(videos[0][0][0], str):             return [image_paths for sublist in videos for image_paths in sublist]...

[View in documentation](video_utils.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ... urlparse  import httpx import numpy as np  from .image_transforms import PaddingMode, to_channel_dimension_format f...

[View in documentation](video_utils.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...rt PaddingMode, to_channel_dimension_format from .image_utils import ChannelDimension, infer_channel_dimension_...

[View in documentation](video_utils.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 4

Context: ...format from .image_utils import ChannelDimension, infer_channel_dimension_format, is_valid_image from .utils import (     is_av_av...

[View in documentation](video_utils.py_docs.md)

### `input_channel_dim`

Occurrences: 1

Context: ...l_dimension_format(video, ChannelDimension.FIRST, input_channel_dim=input_data_format)      # 3 channels for RGB alre...

[View in documentation](video_utils.py_docs.md)

### `input_data_format`

Occurrences: 11

Context: ...   def convert_to_rgb(     video: np.ndarray,     input_data_format: Optional[Union[str, ChannelDimension]] = None, )...

[View in documentation](video_utils.py_docs.md)

### `is_av_available`

Occurrences: 2

Context: ...n_format, is_valid_image from .utils import (     is_av_available,     is_cv2_available,     is_decord_available,  ...

[View in documentation](video_utils.py_docs.md)

### `is_batched_video`

Occurrences: 1

Context: ... == 5:         return False     return True   def is_batched_video(videos):     if isinstance(videos, (list, tuple))...

[View in documentation](video_utils.py_docs.md)

### `is_decord_available`

Occurrences: 2

Context: ... (     is_av_available,     is_cv2_available,     is_decord_available,     is_numpy_array,     is_torch_available,     ...

[View in documentation](video_utils.py_docs.md)

### `is_numpy_array`

Occurrences: 4

Context: ...   is_cv2_available,     is_decord_available,     is_numpy_array,     is_torch_available,     is_torch_tensor,    ...

[View in documentation](video_utils.py_docs.md)

### `is_scaled_video`

Occurrences: 1

Context: ... == 5:         return True     return False   def is_scaled_video(video: np.ndarray) -> bool:     """     Checks to...

[View in documentation](video_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...     is_decord_available,     is_numpy_array,     is_torch_available,     is_torch_tensor,     is_torchcodec_available...

[View in documentation](video_utils.py_docs.md)

### `is_torch_tensor`

Occurrences: 4

Context: ...,     is_numpy_array,     is_torch_available,     is_torch_tensor,     is_torchcodec_available,     is_torchvision_...

[View in documentation](video_utils.py_docs.md)

### `is_torchcodec_available`

Occurrences: 2

Context: ...     is_torch_available,     is_torch_tensor,     is_torchcodec_available,     is_torchvision_available,     is_vision_avai...

[View in documentation](video_utils.py_docs.md)

### `is_torchvision_available`

Occurrences: 3

Context: ...is_torch_tensor,     is_torchcodec_available,     is_torchvision_available,     is_vision_available,     is_yt_dlp_available...

[View in documentation](video_utils.py_docs.md)

### `is_valid_image`

Occurrences: 3

Context: ...ChannelDimension, infer_channel_dimension_format, is_valid_image from .utils import (     is_av_available,     is_...

[View in documentation](video_utils.py_docs.md)

### `is_valid_video`

Occurrences: 8

Context: ...ch_tensor(frame)) and frame.ndim == 3     )   def is_valid_video(video):     if not isinstance(video, (list, tuple...

[View in documentation](video_utils.py_docs.md)

### `is_valid_video_frame`

Occurrences: 3

Context: ...], list[list[Union[dict, VideoMetadata]]] ]   def is_valid_video_frame(frame):     return isinstance(frame, PIL.Image.Im...

[View in documentation](video_utils.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...odec_available,     is_torchvision_available,     is_vision_available,     is_yt_dlp_available,     logging,     requir...

[View in documentation](video_utils.py_docs.md)

### `is_yt_dlp_available`

Occurrences: 2

Context: ...rchvision_available,     is_vision_available,     is_yt_dlp_available,     logging,     requires_backends, )   if is_vi...

[View in documentation](video_utils.py_docs.md)

### `load_video`

Occurrences: 3

Context: ...     "torchcodec": read_video_torchcodec, }   def load_video(     video: VideoInput,     num_frames: Optional[...

[View in documentation](video_utils.py_docs.md)

### `make_batched_metadata`

Occurrences: 1

Context: ...at_videos_list)     return flat_videos_list   def make_batched_metadata(videos: VideoInput, video_metadata: VideoMetadata...

[View in documentation](video_utils.py_docs.md)

### `make_batched_videos`

Occurrences: 2

Context: ...ed.append(video)     return video_converted   def make_batched_videos(videos) -> list[Union[np.ndarray, "torch.Tensor",...

[View in documentation](video_utils.py_docs.md)

### `metadata_list`

Occurrences: 2

Context: ...= [                 VideoMetadata(**metadata) for metadata_list in video_metadata for metadata in metadata_list  ...

[View in documentation](video_utils.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...annel_dim = infer_channel_dimension_format(video, num_channels=(1, 3, 4))      if channel_dim == ChannelDimensio...

[View in documentation](video_utils.py_docs.md)

### `num_ffmpeg_threads`

Occurrences: 1

Context: ...e on the number of threads for efficiency         num_ffmpeg_threads=0,         device=kwargs.get("device", "cpu"),   ...

[View in documentation](video_utils.py_docs.md)

### `num_frame`

Occurrences: 1

Context: ...   Creates a numpy array for uniform sampling of `num_frame` frames from `total_num_frames`     when loading ...

[View in documentation](video_utils.py_docs.md)

### `num_frames`

Occurrences: 50

Context: ... get_uniform_frame_indices(total_num_frames: int, num_frames: Optional[int] = None):     """     Creates a num...

[View in documentation](video_utils.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...urllib.parse import urlparse  import httpx import numpy as np  from .image_transforms import PaddingMode,...

[View in documentation](video_utils.py_docs.md)

### `output_format`

Occurrences: 1

Context: ...    end_pts=None,         pts_unit="sec",         output_format="TCHW",     )     video_fps = info["video_fps"]  ...

[View in documentation](video_utils.py_docs.md)

### `pad_kwargs`

Occurrences: 3

Context: ...  padding = _expand_for_data_format(padding)      pad_kwargs = {}     if mode not in padding_map:         rais...

[View in documentation](video_utils.py_docs.md)

### `padding_map`

Occurrences: 3

Context: ....ndim == 5 else values         return values      padding_map = {         PaddingMode.CONSTANT: "constant",    ...

[View in documentation](video_utils.py_docs.md)

### `processed_videos`

Occurrences: 2

Context: ...s, grouped_videos_index   def reorder_videos(     processed_videos: dict[tuple[int, int], "torch.Tensor"],     group...

[View in documentation](video_utils.py_docs.md)

### `pts_unit`

Occurrences: 1

Context: ...     start_pts=0.0,         end_pts=None,         pts_unit="sec",         output_format="TCHW",     )     vi...

[View in documentation](video_utils.py_docs.md)

### `read_video`

Occurrences: 1

Context: ...stead."     )     video, _, info = torchvision_io.read_video(         video_path,         start_pts=0.0,      ...

[View in documentation](video_utils.py_docs.md)

### `read_video_decord`

Occurrences: 3

Context: ...dices     return np.stack(frames), metadata   def read_video_decord(     video_path: Union["URL", "Path"],     sample...

[View in documentation](video_utils.py_docs.md)

### `read_video_opencv`

Occurrences: 3

Context: ...l_num_frames, dtype=int)     return indices   def read_video_opencv(     video_path: Union["URL", "Path"],     sample...

[View in documentation](video_utils.py_docs.md)

### `read_video_pyav`

Occurrences: 3

Context: ...         }     )     return video, metadata   def read_video_pyav(     video_path: Union["URL", "Path"],     sample...

[View in documentation](video_utils.py_docs.md)

### `read_video_torchcodec`

Occurrences: 3

Context: ...         }     )     return video, metadata   def read_video_torchcodec(     video_path: Union["URL", "Path"],     sample...

[View in documentation](video_utils.py_docs.md)

### `read_video_torchvision`

Occurrences: 2

Context: ...ndices = indices     return video, metadata   def read_video_torchvision(     video_path: Union["URL", "Path"],     sample...

[View in documentation](video_utils.py_docs.md)

### `redirect_stdout`

Occurrences: 2

Context: ...allable, Iterable, Mapping from contextlib import redirect_stdout from dataclasses import dataclass, fields from io...

[View in documentation](video_utils.py_docs.md)

### `reorder_videos`

Occurrences: 1

Context: ...return grouped_videos, grouped_videos_index   def reorder_videos(     processed_videos: dict[tuple[int, int], "tor...

[View in documentation](video_utils.py_docs.md)

### `requires_backends`

Occurrences: 6

Context: ...ilable,     is_yt_dlp_available,     logging,     requires_backends, )   if is_vision_available():     import PIL.Ima...

[View in documentation](video_utils.py_docs.md)

### `sample_indices_fn`

Occurrences: 37

Context: ...opencv(     video_path: Union["URL", "Path"],     sample_indices_fn: Callable,     **kwargs, ) -> tuple[np.ndarray, V...

[View in documentation](video_utils.py_docs.md)

### `sample_indices_fn_func`

Occurrences: 2

Context: ...ic     if sample_indices_fn is None:          def sample_indices_fn_func(metadata, **fn_kwargs):             return defaul...

[View in documentation](video_utils.py_docs.md)

### `sampled_fps`

Occurrences: 1

Context: ...dx in self.frames_indices]      @property     def sampled_fps(self) -> float:         "FPS of the sampled video...

[View in documentation](video_utils.py_docs.md)

### `seek_mode`

Occurrences: 1

Context: ... approximate when we load the whole video         seek_mode="exact",         # Allow FFmpeg decide on the num...

[View in documentation](video_utils.py_docs.md)

### `single`

Occurrences: 3

Context: ... return False     # If not a list, then we have a single 4D video or 5D batched tensor     elif not is_val...

[View in documentation](video_utils.py_docs.md)

### `start_pts`

Occurrences: 1

Context: ...vision_io.read_video(         video_path,         start_pts=0.0,         end_pts=None,         pts_unit="sec"...

[View in documentation](video_utils.py_docs.md)

### `timestamps`

Occurrences: 2

Context: ... setattr(self, key, value)      @property     def timestamps(self) -> list[float]:         "Timestamps of the ...

[View in documentation](video_utils.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 3

Context: ...as np  from .image_transforms import PaddingMode, to_channel_dimension_format from .image_utils import ChannelDimension, infer_...

[View in documentation](video_utils.py_docs.md)

### `to_ndarray`

Occurrences: 1

Context: ...    frames.append(frame)      video = np.stack([x.to_ndarray(format="rgb24") for x in frames])     metadata.fr...

[View in documentation](video_utils.py_docs.md)

### `torch`

Occurrences: 13

Context: ...rchvision_io  if is_torch_available():     import torch   logger = logging.get_logger(__name__)  URL = Ne...

[View in documentation](video_utils.py_docs.md)

### `torchcodec`

Occurrences: 9

Context: ...emoved in future versions. "         "Please use `torchcodec` instead."     )     video, _, info = torchvision...

[View in documentation](video_utils.py_docs.md)

### `torchcodec.decoders`

Occurrences: 1

Context: ...s(read_video_torchcodec, ["torchcodec"])     from torchcodec.decoders import VideoDecoder      decoder = VideoDecoder( ...

[View in documentation](video_utils.py_docs.md)

### `torchvision`

Occurrences: 8

Context: ...      if is_torchvision_available():         from torchvision import io as torchvision_io  if is_torch_availabl...

[View in documentation](video_utils.py_docs.md)

### `torchvision_io`

Occurrences: 2

Context: ...vailable():         from torchvision import io as torchvision_io  if is_torch_available():     import torch   logg...

[View in documentation](video_utils.py_docs.md)

### `total_num_frames`

Occurrences: 46

Context: ... ]   @dataclass class VideoMetadata(Mapping):     total_num_frames: int     fps: Optional[float] = None     width: O...

[View in documentation](video_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort dataclass, fields from io import BytesIO from typing import NewType, Optional, Union from urllib.parse...

[View in documentation](video_utils.py_docs.md)

### `update`

Occurrences: 3

Context: ...ices) / self.total_num_frames * self.fps      def update(self, dictionary):         for key, value in dict...

[View in documentation](video_utils.py_docs.md)

### `urllib.parse`

Occurrences: 1

Context: ... from typing import NewType, Optional, Union from urllib.parse import urlparse  import httpx import numpy as np ...

[View in documentation](video_utils.py_docs.md)

### `urlparse`

Occurrences: 2

Context: ...NewType, Optional, Union from urllib.parse import urlparse  import httpx import numpy as np  from .image_tra...

[View in documentation](video_utils.py_docs.md)

### `valid_videos`

Occurrences: 1

Context: ...alid_video_frame(frame) for frame in video)   def valid_videos(videos):     # If we have a list of videos, it co...

[View in documentation](video_utils.py_docs.md)

### `video_backend`

Occurrences: 6

Context: ...] = None     duration: Optional[float] = None     video_backend: Optional[str] = None     frames_indices: Optiona...

[View in documentation](video_utils.py_docs.md)

### `video_converted`

Occurrences: 3

Context: ..._image(videos[0][0])):         return videos      video_converted = []     for video in videos:         video = [np...

[View in documentation](video_utils.py_docs.md)

### `video_decoder`

Occurrences: 2

Context: ...ackend} before loading the video."         )      video_decoder = VIDEO_DECODERS[backend]     video, metadata = v...

[View in documentation](video_utils.py_docs.md)

### `video_fps`

Occurrences: 21

Context: ... total_num_frames = metadata.total_num_frames     video_fps = metadata.fps      # If num_frames is not given ...

[View in documentation](video_utils.py_docs.md)

### `video_is_url`

Occurrences: 2

Context: ...ion     # both will fail in case of url links     video_is_url = video.startswith("http://") or video.startswith...

[View in documentation](video_utils.py_docs.md)

### `video_metadata`

Occurrences: 13

Context: ...t   def make_batched_metadata(videos: VideoInput, video_metadata: VideoMetadataType) -> list[VideoMetadata]:     i...

[View in documentation](video_utils.py_docs.md)

### `video_or_frame`

Occurrences: 3

Context: ...if isinstance(videos, (list, tuple)):         for video_or_frame in videos:             if not (is_valid_video(vid...

[View in documentation](video_utils.py_docs.md)

### `video_path`

Occurrences: 15

Context: ...)     return indices   def read_video_opencv(     video_path: Union["URL", "Path"],     sample_indices_fn: Cal...

[View in documentation](video_utils.py_docs.md)

### `warnings`

Occurrences: 2

Context: ... limitations under the License.  import os import warnings from collections.abc import Callable, Iterable, M...

[View in documentation](video_utils.py_docs.md)

### `yt_dlp`

Occurrences: 4

Context: ...ad a video from YouTube url you have  to install `yt_dlp` first.")         # Lazy import from yt_dlp      ...

[View in documentation](video_utils.py_docs.md)

