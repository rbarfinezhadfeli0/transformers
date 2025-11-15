# Keywords: test_modeling_sam2_video.py

**File**: `tests/models/sam2_video/test_modeling_sam2_video.py`
**Keywords extracted**: 69

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `Image`

Occurrences: 4

Context: ...r   if is_vision_available():     from PIL import Image   def prepare_image():     img_url = "https://hug...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...tions under the License. """Testing suite for the PyTorch SAM2 model."""  import gc import unittest  import...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `Sam2VideoModel`

Occurrences: 2

Context: ...):     import torch      from transformers import Sam2VideoModel, Sam2VideoProcessor   if is_vision_available():  ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `Sam2VideoModelIntegrationTest`

Occurrences: 1

Context: ...deo(video_url)     return raw_video   @slow class Sam2VideoModelIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...slow class Sam2VideoModelIntegrationTest(unittest.TestCase):     def setUp(self):         super().setUp()   ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `add_inputs_to_inference_session`

Occurrences: 10

Context: ... (it can be any integers)          self.processor.add_inputs_to_inference_session(             inference_session=inference_session,...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `ann_frame_idx`

Occurrences: 31

Context: ...raw_video, inference_device=torch_device)         ann_frame_idx = 0  # the frame index we interact with         a...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `ann_obj_id`

Occurrences: 13

Context: ...x = 0  # the frame index we interact with         ann_obj_id = 1  # give a unique id to each object we interac...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `ann_obj_ids`

Occurrences: 4

Context: ...x = 0  # the frame index we interact with         ann_obj_ids = [2, 3]  # give a unique id to each object we in...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `assert_close`

Occurrences: 15

Context: ...[-3], raw_video.shape[-2]))         torch.testing.assert_close(             video_res_masks[0, 0, :3, :3],      ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...sts  from transformers.testing_utils import (     backend_empty_cache,     slow,     torch_device, ) from transformers....

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `frame`

Occurrences: 19

Context: ...ce=torch_device)         ann_frame_idx = 0  # the frame index we interact with         ann_obj_id = 1  # ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `frame_idx`

Occurrences: 20

Context: ... inference_session=inference_session,             frame_idx=ann_frame_idx,             obj_ids=ann_obj_id,   ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...setUp()         self.video_model = Sam2VideoModel.from_pretrained("facebook/sam2.1-hiera-tiny").to(torch.float32)  ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `img_url`

Occurrences: 6

Context: ... from PIL import Image   def prepare_image():     img_url = "https://huggingface.co/datasets/hf-internal-te...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `inference_device`

Occurrences: 9

Context: ...elf.processor.init_video_session(video=raw_video, inference_device=torch_device)         ann_frame_idx = 0  # the fr...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `inference_session`

Occurrences: 60

Context: ...elf):         raw_video = prepare_video()         inference_session = self.processor.init_video_session(video=raw_vid...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `init_video_session`

Occurrences: 9

Context: ...ideo()         inference_session = self.processor.init_video_session(video=raw_video, inference_device=torch_device)  ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `input_boxes`

Occurrences: 3

Context: ..._idx,             obj_ids=ann_obj_id,             input_boxes=[[[300, 0, 500, 400]]],         )         outputs...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `input_labels`

Occurrences: 7

Context: ...       input_points=[[[[210, 350]]]],             input_labels=[[[1]]],         )         outputs = self.video_m...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `input_mask`

Occurrences: 1

Context: ...ract with (it can be any integers)          # get input_mask         self.processor.add_inputs_to_inference_se...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `input_masks`

Occurrences: 1

Context: ..._idx,             obj_ids=ann_obj_id,             input_masks=self.processor.post_process_masks(               ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `input_points`

Occurrences: 7

Context: ..._idx,             obj_ids=ann_obj_id,             input_points=[[[[210, 350]]]],             input_labels=[[[1]]...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import is_torch_available, is_vision_available from transformers.video_util...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...rom transformers.utils import is_torch_available, is_vision_available from transformers.video_utils import load_video  ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `load_video`

Occurrences: 2

Context: ...on_available from transformers.video_utils import load_video   if is_torch_available():     import torch      ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `low_res_masks`

Occurrences: 13

Context: ...ference_session, frame_idx=ann_frame_idx)         low_res_masks = outputs.pred_masks         self.assertEqual(low...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `max_frame_num_to_track`

Occurrences: 11

Context: ... inference_session=inference_session,             max_frame_num_to_track=2,         ):             video_res_masks = self....

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...ce/documentation-images/resolve/main/transformers/model_doc/dog-sam.png"     raw_image = Image.open(requests....

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `obj_ids`

Occurrences: 10

Context: ...             frame_idx=ann_frame_idx,             obj_ids=ann_obj_id,             input_points=[[[[210, 350...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `original_size`

Occurrences: 1

Context: ...     input_labels=[[[1, 1]]],                     original_size=inputs.original_sizes[0],                 )      ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `original_sizes`

Occurrences: 2

Context: ...1, 1]]],                     original_size=inputs.original_sizes[0],                 )             sam2_video_outp...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...inference_session=inference_session, frame=inputs.pixel_values[0])             video_res_masks.append(          ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `post_process_masks`

Occurrences: 16

Context: ...6, 256))         video_res_masks = self.processor.post_process_masks([low_res_masks], [raw_video.shape[-3:-1]], binari...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `pred_masks`

Occurrences: 21

Context: ...dx=ann_frame_idx)         low_res_masks = outputs.pred_masks         self.assertEqual(low_res_masks.shape, (1,...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `prepare_dog_img`

Occurrences: 1

Context: ...e).raw).convert("RGB")     return raw_image   def prepare_dog_img():     img_url = "https://huggingface.co/datasets...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `prepare_groceries_image`

Occurrences: 1

Context: ...e).raw).convert("RGB")     return raw_image   def prepare_groceries_image():     img_url = "https://huggingface.co/datasets...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `prepare_image`

Occurrences: 1

Context: ...sion_available():     from PIL import Image   def prepare_image():     img_url = "https://huggingface.co/datasets...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `prepare_video`

Occurrences: 10

Context: ...e).raw).convert("RGB")     return raw_image   def prepare_video():     video_url = "https://huggingface.co/datase...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `propagate_in_video_iterator`

Occurrences: 8

Context: ...        for sam2_video_output in self.video_model.propagate_in_video_iterator(             inference_session=inference_session,...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `raw_image`

Occurrences: 6

Context: ...testing/sam2-fixtures/resolve/main/truck.jpg"     raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `raw_video`

Occurrences: 65

Context: ...sting/sam2-fixtures/resolve/main/bedroom.mp4"     raw_video, _ = load_video(video_url)     return raw_video  ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `requests`

Occurrences: 4

Context: ...SAM2 model."""  import gc import unittest  import requests  from transformers.testing_utils import (     bac...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...self.processor(images=frame, device=torch_device, return_tensors="pt")             if frame_idx == 0:             ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...oModelIntegrationTest(unittest.TestCase):     def setUp(self):         super().setUp()         self.video...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `start_frame_idx`

Occurrences: 7

Context: ... inference_session=inference_session,             start_frame_idx=ann_frame_idx,             max_frame_num_to_track...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ..._device)         self.video_model.eval()      def tearDown(self):         super().tearDown()         # clean...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `test_inference_mask_generation_video_batched_bb`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_mask_generation_video_batched_bb(self):         raw_video = prepare_video()       ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `test_inference_mask_generation_video_multi_objects_multi_points`

Occurrences: 1

Context: ...l=1e-2,             rtol=1e-2,         )      def test_inference_mask_generation_video_multi_objects_multi_points(self):         raw_video = prepare_video()       ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `test_inference_mask_generation_video_multi_points`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_mask_generation_video_multi_points(self):         raw_video = prepare_video()       ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `test_inference_mask_generation_video_one_bb`

Occurrences: 1

Context: ...l=1e-2,             rtol=1e-2,         )      def test_inference_mask_generation_video_one_bb(self):         raw_video = prepare_video()       ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `test_inference_mask_generation_video_one_point`

Occurrences: 1

Context: ...       backend_empty_cache(torch_device)      def test_inference_mask_generation_video_one_point(self):         raw_video = prepare_video()       ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `test_inference_mask_generation_video_one_point_one_bb`

Occurrences: 1

Context: ...l=1e-2,             rtol=1e-2,         )      def test_inference_mask_generation_video_one_point_one_bb(self):         raw_video = prepare_video()       ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `test_inference_mask_generation_video_one_point_propagate_in_video_directly`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_mask_generation_video_one_point_propagate_in_video_directly(self):         raw_video = prepare_video()       ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `test_inference_propagate_on_streamed_video`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_propagate_on_streamed_video(self):         raw_video = prepare_video()       ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `test_inference_propagate_video_from_mask_input`

Occurrences: 1

Context: ...l=1e-4,             rtol=1e-4,         )      def test_inference_propagate_video_from_mask_input(self):         raw_video = prepare_video()       ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...port unittest  import requests  from transformers.testing_utils import (     backend_empty_cache,     slow,     t...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `torch`

Occurrences: 41

Context: ... load_video   if is_torch_available():     import torch      from transformers import Sam2VideoModel, Sam...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `torch_device`

Occurrences: 28

Context: ...s import (     backend_empty_cache,     slow,     torch_device, ) from transformers.utils import is_torch_availa...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `transformers`

Occurrences: 5

Context: ... import gc import unittest  import requests  from transformers.testing_utils import (     backend_empty_cache,  ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... import gc import unittest  import requests  from transformers.testing_utils import (     backend_empty_cache,     slow,     t...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...d_empty_cache,     slow,     torch_device, ) from transformers.utils import is_torch_available, is_vision_available fr...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `transformers.video_utils`

Occurrences: 1

Context: ...port is_torch_available, is_vision_available from transformers.video_utils import load_video   if is_torch_available():     ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `unittest`

Occurrences: 2

Context: ... for the PyTorch SAM2 model."""  import gc import unittest  import requests  from transformers.testing_utils...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `video_model`

Occurrences: 19

Context: ...setUp(self):         super().setUp()         self.video_model = Sam2VideoModel.from_pretrained("facebook/sam2.1...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `video_res_masks`

Occurrences: 41

Context: ...al(low_res_masks.shape, (1, 1, 256, 256))         video_res_masks = self.processor.post_process_masks([low_res_mask...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `video_url`

Occurrences: 2

Context: ...)     return raw_image   def prepare_video():     video_url = "https://huggingface.co/datasets/hf-internal-te...

[View in documentation](test_modeling_sam2_video.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ..._available, is_vision_available from transformers.video_utils import load_video   if is_torch_available():     ...

[View in documentation](test_modeling_sam2_video.py_docs.md)

