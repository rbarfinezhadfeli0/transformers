# Keywords: test_video_utils.py

**File**: `tests/utils/test_video_utils.py`
**Keywords extracted**: 87

---

## Keyword Index

### `BaseVideoProcessor`

Occurrences: 5

Context: ...e():     import PIL      from transformers import BaseVideoProcessor     from transformers.video_utils import VideoMet...

[View in documentation](test_video_utils.py_docs.md)

### `BaseVideoProcessorTester`

Occurrences: 1

Context: ...ideo   @require_vision @require_torchvision class BaseVideoProcessorTester(unittest.TestCase):     """     Tests that the `t...

[View in documentation](test_video_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. # # Licensed under the Apache License, Versi...

[View in documentation](test_video_utils.py_docs.md)

### `LoadVideoTester`

Occurrences: 1

Context: ...eos[0].shape)   @require_vision @require_av class LoadVideoTester(unittest.TestCase):     def test_load_video_url(s...

[View in documentation](test_video_utils.py_docs.md)

### `NumPy`

Occurrences: 1

Context: ...         # mean and std can be passed as lists or NumPy arrays.         expected = (array - torch.tensor(...

[View in documentation](test_video_utils.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...et_size_dict from transformers.image_utils import SizeDict from transformers.processing_utils import VideosK...

[View in documentation](test_video_utils.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...rchvision class BaseVideoProcessorTester(unittest.TestCase):     """     Tests that the `transforms` can be ...

[View in documentation](test_video_utils.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... backends with url         with self.assertRaises(ValueError):             video, _ = load_video(             ...

[View in documentation](test_video_utils.py_docs.md)

### `VideoMetadata`

Occurrences: 5

Context: ...rocessor     from transformers.video_utils import VideoMetadata, load_video   def get_random_video(height, width,...

[View in documentation](test_video_utils.py_docs.md)

### `VideosKwargs`

Occurrences: 5

Context: ...izeDict from transformers.processing_utils import VideosKwargs from transformers.testing_utils import (     requ...

[View in documentation](test_video_utils.py_docs.md)

### `array_equal`

Occurrences: 9

Context: ...shape, (1, 16, 32, 3))         self.assertTrue(np.array_equal(videos_list[0][0], np.array(pil_image)))         ...

[View in documentation](test_video_utils.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...normalize(array, mean, std)         torch.testing.assert_close(normalized_array, expected)      def test_center_...

[View in documentation](test_video_utils.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...ze"))             cropped_video = video_processor.center_crop(video, size_dict)             self.assertIsInstan...

[View in documentation](test_video_utils.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ..._torch=True)          rgb_video = video_processor.convert_to_rgb(video[:, :1])         self.assertEqual(rgb_video....

[View in documentation](test_video_utils.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...ze_dict(size, default_to_square=True, param_name="crop_size"))             cropped_video = video_processor.ce...

[View in documentation](test_video_utils.py_docs.md)

### `crop_sizes`

Occurrences: 2

Context: ...e dimensions only and on both dimensions.         crop_sizes = [8, (8, 64), 20, (32, 64)]         for size in ...

[View in documentation](test_video_utils.py_docs.md)

### `cropped_video`

Occurrences: 3

Context: ...square=True, param_name="crop_size"))             cropped_video = video_processor.center_crop(video, size_dict)  ...

[View in documentation](test_video_utils.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...       size_dict = SizeDict(**get_size_dict(size, default_to_square=True, param_name="crop_size"))             croppe...

[View in documentation](test_video_utils.py_docs.md)

### `expected_size`

Occurrences: 2

Context: ...nstance(cropped_video, torch.Tensor)              expected_size = (size, size) if isinstance(size, int) else size...

[View in documentation](test_video_utils.py_docs.md)

### `from_numpy`

Occurrences: 4

Context: ...        # move channel first         return torch.from_numpy(video).permute(0, 3, 1, 2)     return video   @re...

[View in documentation](test_video_utils.py_docs.md)

### `get_random_video`

Occurrences: 16

Context: ...ideo_utils import VideoMetadata, load_video   def get_random_video(height, width, num_frames=8, return_torch=False):...

[View in documentation](test_video_utils.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...e from transformers.image_processing_utils import get_size_dict from transformers.image_utils import SizeDict fro...

[View in documentation](test_video_utils.py_docs.md)

### `group_videos_by_shape`

Occurrences: 6

Context: ...re_vision, ) from transformers.video_utils import group_videos_by_shape, make_batched_videos, reorder_videos   if is_torc...

[View in documentation](test_video_utils.py_docs.md)

### `grouped_videos`

Occurrences: 15

Context: ... same size but different number of frames         grouped_videos, grouped_videos_index = group_videos_by_shape([vi...

[View in documentation](test_video_utils.py_docs.md)

### `grouped_videos_index`

Occurrences: 10

Context: ...ifferent number of frames         grouped_videos, grouped_videos_index = group_videos_by_shape([video_1, video_2])      ...

[View in documentation](test_video_utils.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...t  import numpy as np from huggingface_hub import hf_hub_download  from transformers import is_torch_available, is_...

[View in documentation](test_video_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...icense.  import unittest  import numpy as np from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](test_video_utils.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.image_processing_utils import get_size_dict from transformers.image_util...

[View in documentation](test_video_utils.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...sing_utils import get_size_dict from transformers.image_utils import SizeDict from transformers.processing_util...

[View in documentation](test_video_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ... import hf_hub_download  from transformers import is_torch_available, is_vision_available from transformers.image_proc...

[View in documentation](test_video_utils.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...oad  from transformers import is_torch_available, is_vision_available from transformers.image_processing_utils import g...

[View in documentation](test_video_utils.py_docs.md)

### `load_video`

Occurrences: 17

Context: ...om transformers.video_utils import VideoMetadata, load_video   def get_random_video(height, width, num_frames=...

[View in documentation](test_video_utils.py_docs.md)

### `make_batched_videos`

Occurrences: 10

Context: ...formers.video_utils import group_videos_by_shape, make_batched_videos, reorder_videos   if is_torch_available():     im...

[View in documentation](test_video_utils.py_docs.md)

### `model_init_kwargs`

Occurrences: 4

Context: ...lf):         video_processor = BaseVideoProcessor(model_init_kwargs=VideosKwargs)         video = get_random_video(16...

[View in documentation](test_video_utils.py_docs.md)

### `normalized_array`

Occurrences: 2

Context: ...None]) / torch.tensor(std)[:, None, None]         normalized_array = video_processor.normalize(array, mean, std)    ...

[View in documentation](test_video_utils.py_docs.md)

### `num_frames`

Occurrences: 9

Context: ... load_video   def get_random_video(height, width, num_frames=8, return_torch=False):     random_frame = np.ran...

[View in documentation](test_video_utils.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...tions under the License.  import unittest  import numpy as np from huggingface_hub import hf_hub_download...

[View in documentation](test_video_utils.py_docs.md)

### `param_name`

Occurrences: 2

Context: ...     size_dict = SizeDict(**get_size_dict((8, 8), param_name="size"))         resized_video = video_processor....

[View in documentation](test_video_utils.py_docs.md)

### `pil_image`

Occurrences: 3

Context: ...         video = get_random_video(16, 32)         pil_image = PIL.Image.fromarray(video[0])         videos_li...

[View in documentation](test_video_utils.py_docs.md)

### `pil_video`

Occurrences: 5

Context: ...         video = get_random_video(16, 32)         pil_video = [PIL.Image.fromarray(frame) for frame in video]...

[View in documentation](test_video_utils.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ers.image_utils import SizeDict from transformers.processing_utils import VideosKwargs from transformers.testing_uti...

[View in documentation](test_video_utils.py_docs.md)

### `random_frame`

Occurrences: 2

Context: ...ht, width, num_frames=8, return_torch=False):     random_frame = np.random.randint(0, 256, (height, width, 3), d...

[View in documentation](test_video_utils.py_docs.md)

### `regrouped_videos`

Occurrences: 15

Context: ...self.assertEqual(len(grouped_videos), 2)          regrouped_videos = reorder_videos(grouped_videos, grouped_videos_i...

[View in documentation](test_video_utils.py_docs.md)

### `reorder_videos`

Occurrences: 6

Context: ...mport group_videos_by_shape, make_batched_videos, reorder_videos   if is_torch_available():     import torch  if i...

[View in documentation](test_video_utils.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...   video_file_path = hf_hub_download(             repo_id="raushan-testing-hf/videos-test", filename="sampl...

[View in documentation](test_video_utils.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...ng-hf/videos-test", filename="sample_demo_1.mp4", repo_type="dataset"         )         video, _ = load_video...

[View in documentation](test_video_utils.py_docs.md)

### `require_av`

Occurrences: 2

Context: ...args from transformers.testing_utils import (     require_av,     require_cv2,     require_decord,     require...

[View in documentation](test_video_utils.py_docs.md)

### `require_decord`

Occurrences: 3

Context: ...ils import (     require_av,     require_cv2,     require_decord,     require_torch,     require_torchcodec,     r...

[View in documentation](test_video_utils.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...uire_av,     require_cv2,     require_decord,     require_torch,     require_torchcodec,     require_torchvision,...

[View in documentation](test_video_utils.py_docs.md)

### `require_torchcodec`

Occurrences: 3

Context: ...e_cv2,     require_decord,     require_torch,     require_torchcodec,     require_torchvision,     require_vision, ) f...

[View in documentation](test_video_utils.py_docs.md)

### `require_torchvision`

Occurrences: 4

Context: ...d,     require_torch,     require_torchcodec,     require_torchvision,     require_vision, ) from transformers.video_ut...

[View in documentation](test_video_utils.py_docs.md)

### `require_vision`

Occurrences: 3

Context: ... require_torchcodec,     require_torchvision,     require_vision, ) from transformers.video_utils import group_vid...

[View in documentation](test_video_utils.py_docs.md)

### `requires_yt_dlp`

Occurrences: 1

Context: ...e reason it cannot redirect to out buffer?     # @requires_yt_dlp     # def test_load_video_youtube(self):     #   ...

[View in documentation](test_video_utils.py_docs.md)

### `resized_video`

Occurrences: 3

Context: ...get_size_dict((8, 8), param_name="size"))         resized_video = video_processor.resize(video, size=size_dict)  ...

[View in documentation](test_video_utils.py_docs.md)

### `return_torch`

Occurrences: 8

Context: ...def get_random_video(height, width, num_frames=8, return_torch=False):     random_frame = np.random.randint(0, 2...

[View in documentation](test_video_utils.py_docs.md)

### `rgb_video`

Occurrences: 4

Context: ..._random_video(20, 20, return_torch=True)          rgb_video = video_processor.convert_to_rgb(video[:, :1])   ...

[View in documentation](test_video_utils.py_docs.md)

### `size_dict`

Occurrences: 4

Context: ... # Size can be an int or a tuple of ints.         size_dict = SizeDict(**get_size_dict((8, 8), param_name="si...

[View in documentation](test_video_utils.py_docs.md)

### `test_center_crop`

Occurrences: 1

Context: ...assert_close(normalized_array, expected)      def test_center_crop(self):         video_processor = BaseVideoProcess...

[View in documentation](test_video_utils.py_docs.md)

### `test_convert_to_rgb`

Occurrences: 1

Context: ...ped_video.shape, (8, 3, *expected_size))      def test_convert_to_rgb(self):         video_processor = BaseVideoProcess...

[View in documentation](test_video_utils.py_docs.md)

### `test_group_and_reorder_videos`

Occurrences: 1

Context: ...rtEqual(rgb_video.shape, (8, 3, 20, 20))      def test_group_and_reorder_videos(self):         """Tests that videos can be groupe...

[View in documentation](test_video_utils.py_docs.md)

### `test_load_video_backend_local`

Occurrences: 1

Context: ...     @require_torchcodec     @require_cv2     def test_load_video_backend_local(self):         video_file_path = hf_hub_download(...

[View in documentation](test_video_utils.py_docs.md)

### `test_load_video_backend_url`

Occurrences: 1

Context: ...     @require_torchcodec     @require_cv2     def test_load_video_backend_url(self):         video, _ = load_video(            ...

[View in documentation](test_video_utils.py_docs.md)

### `test_load_video_fps`

Occurrences: 1

Context: ...ertEqual(video.shape, (22, 360, 640, 3))      def test_load_video_fps(self):         video, _ = load_video(            ...

[View in documentation](test_video_utils.py_docs.md)

### `test_load_video_local`

Occurrences: 1

Context: ... is the whole video, no sampling applied      def test_load_video_local(self):         video_file_path = hf_hub_download(...

[View in documentation](test_video_utils.py_docs.md)

### `test_load_video_num_frames`

Occurrences: 1

Context: ...ssertIsInstance(metadata, VideoMetadata)      def test_load_video_num_frames(self):         video, _ = load_video(            ...

[View in documentation](test_video_utils.py_docs.md)

### `test_load_video_url`

Occurrences: 1

Context: ...class LoadVideoTester(unittest.TestCase):     def test_load_video_url(self):         video, _ = load_video(            ...

[View in documentation](test_video_utils.py_docs.md)

### `test_load_video_youtube`

Occurrences: 1

Context: ...t to out buffer?     # @requires_yt_dlp     # def test_load_video_youtube(self):     #     video = load_video("https://www....

[View in documentation](test_video_utils.py_docs.md)

### `test_make_batched_videos_numpy`

Occurrences: 1

Context: ...e(np.array_equal(videos_list[0], video))      def test_make_batched_videos_numpy(self):         # Test a single image is converted...

[View in documentation](test_video_utils.py_docs.md)

### `test_make_batched_videos_pil`

Occurrences: 1

Context: ...directly, i.e. to a whole video.     """      def test_make_batched_videos_pil(self):         # Test a single image is converted...

[View in documentation](test_video_utils.py_docs.md)

### `test_make_batched_videos_torch`

Occurrences: 1

Context: ...deos_list[0], video))      @require_torch     def test_make_batched_videos_torch(self):         # Test a single image is converted...

[View in documentation](test_video_utils.py_docs.md)

### `test_normalize`

Occurrences: 1

Context: ...Equal(resized_video.shape, (8, 3, 8, 8))      def test_normalize(self):         video_processor = BaseVideoProcess...

[View in documentation](test_video_utils.py_docs.md)

### `test_resize`

Occurrences: 1

Context: ...e(np.array_equal(videos_list[0], video))      def test_resize(self):         video_processor = BaseVideoProcess...

[View in documentation](test_video_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ssing_utils import VideosKwargs from transformers.testing_utils import (     require_av,     require_cv2,     req...

[View in documentation](test_video_utils.py_docs.md)

### `torch`

Occurrences: 15

Context: ...rder_videos   if is_torch_available():     import torch  if is_vision_available():     import PIL      fr...

[View in documentation](test_video_utils.py_docs.md)

### `torch_video`

Occurrences: 7

Context: ...      video = get_random_video(16, 32)[0]         torch_video = torch.from_numpy(video)         videos_list = m...

[View in documentation](test_video_utils.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...from huggingface_hub import hf_hub_download  from transformers import is_torch_available, is_vision_available fr...

[View in documentation](test_video_utils.py_docs.md)

### `transformers.image_processing_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.image_processing_utils import get_size_dict from transformers.image_util...

[View in documentation](test_video_utils.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ....image_processing_utils import get_size_dict from transformers.image_utils import SizeDict from transformers.processing_util...

[View in documentation](test_video_utils.py_docs.md)

### `transformers.processing_utils`

Occurrences: 1

Context: ...rom transformers.image_utils import SizeDict from transformers.processing_utils import VideosKwargs from transformers.testing_uti...

[View in documentation](test_video_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...formers.processing_utils import VideosKwargs from transformers.testing_utils import (     require_av,     require_cv2,     req...

[View in documentation](test_video_utils.py_docs.md)

### `transformers.video_utils`

Occurrences: 2

Context: ...  require_torchvision,     require_vision, ) from transformers.video_utils import group_videos_by_shape, make_batched_videos...

[View in documentation](test_video_utils.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ions and # limitations under the License.  import unittest  import numpy as np from huggingface_hub import h...

[View in documentation](test_video_utils.py_docs.md)

### `video_file_path`

Occurrences: 7

Context: ...ied      def test_load_video_local(self):         video_file_path = hf_hub_download(             repo_id="raushan-t...

[View in documentation](test_video_utils.py_docs.md)

### `video_fps`

Occurrences: 1

Context: ...       # `num_frames` is mutually exclusive with `video_fps`         with self.assertRaises(ValueError):     ...

[View in documentation](test_video_utils.py_docs.md)

### `video_processor`

Occurrences: 9

Context: ...t[0], video))      def test_resize(self):         video_processor = BaseVideoProcessor(model_init_kwargs=VideosKwar...

[View in documentation](test_video_utils.py_docs.md)

### `video_utils`

Occurrences: 2

Context: ...chvision,     require_vision, ) from transformers.video_utils import group_videos_by_shape, make_batched_videos...

[View in documentation](test_video_utils.py_docs.md)

### `videos_list`

Occurrences: 45

Context: ...pil_image = PIL.Image.fromarray(video[0])         videos_list = make_batched_videos(pil_image)         self.ass...

[View in documentation](test_video_utils.py_docs.md)

