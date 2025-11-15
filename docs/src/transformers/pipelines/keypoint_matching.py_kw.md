# Keywords: keypoint_matching.py

**File**: `src/transformers/pipelines/keypoint_matching.py`
**Keywords extracted**: 48

---

## Keyword Index

### `AutoModelForKeypointMatching`

Occurrences: 1

Context: ...    """     Keypoint matching pipeline using any `AutoModelForKeypointMatching`. This pipeline matches keypoints between two ima...

[View in documentation](keypoint_matching.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](keypoint_matching.py_docs.md)

### `Image`

Occurrences: 6

Context: ...e   if is_vision_available():     from PIL import Image      from ..image_utils import load_image   Image...

[View in documentation](keypoint_matching.py_docs.md)

### `ImagePair`

Occurrences: 6

Context: ...Image      from ..image_utils import load_image   ImagePair: TypeAlias = Sequence[Union["Image.Image", str]] ...

[View in documentation](keypoint_matching.py_docs.md)

### `Keypoint`

Occurrences: 8

Context: ...ias = Sequence[Union["Image.Image", str]]   class Keypoint(TypedDict):     x: float     y: float   class Mat...

[View in documentation](keypoint_matching.py_docs.md)

### `KeypointMatchingPipeline`

Occurrences: 1

Context: ...mages     raise ValueError(error_message)   class KeypointMatchingPipeline(Pipeline):     """     Keypoint matching pipeline...

[View in documentation](keypoint_matching.py_docs.md)

### `Match`

Occurrences: 9

Context: ...int(TypedDict):     x: float     y: float   class Match(TypedDict):     keypoint_image_0: Keypoint     ke...

[View in documentation](keypoint_matching.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...on_available, requires_backends from .base import Pipeline   if is_vision_available():     from PIL import I...

[View in documentation](keypoint_matching.py_docs.md)

### `Sequence`

Occurrences: 6

Context: ...s under the License.  from collections.abc import Sequence from typing import Any, TypeAlias, TypedDict, Uni...

[View in documentation](keypoint_matching.py_docs.md)

### `TypeAlias`

Occurrences: 2

Context: ...tions.abc import Sequence from typing import Any, TypeAlias, TypedDict, Union  from typing_extensions import ...

[View in documentation](keypoint_matching.py_docs.md)

### `TypedDict`

Occurrences: 3

Context: ...mport Sequence from typing import Any, TypeAlias, TypedDict, Union  from typing_extensions import overload  f...

[View in documentation](keypoint_matching.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...es         ):             return images     raise ValueError(error_message)   class KeypointMatchingPipeline(P...

[View in documentation](keypoint_matching.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...ms, {}, postprocess_params      @overload     def __call__(self, inputs: ImagePair, threshold: float = 0.0, ...

[View in documentation](keypoint_matching.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ctor = False     _load_tokenizer = False      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](keypoint_matching.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...sizes}         return preprocess_outputs      def _forward(self, preprocess_outputs):         model_inputs =...

[View in documentation](keypoint_matching.py_docs.md)

### `_is_valid_image`

Occurrences: 3

Context: ...  " - A list of pairs of images.",     )      def _is_valid_image(image):         """images is a PIL Image or a str...

[View in documentation](keypoint_matching.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...       requires_backends(self, "vision")      def _sanitize_parameters(self, threshold=None, timeout=None):         prep...

[View in documentation](keypoint_matching.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Sequence from typing import Any, TypeAlias...

[View in documentation](keypoint_matching.py_docs.md)

### `error_message`

Occurrences: 2

Context: ...mages: Any) -> Sequence[Sequence[ImagePair]]:     error_message = (         "Input images must be a one of the fo...

[View in documentation](keypoint_matching.py_docs.md)

### `formatted_inputs`

Occurrences: 3

Context: ...ng pipeline without an inputs argument!")         formatted_inputs = validate_image_pairs(inputs)         outputs = ...

[View in documentation](keypoint_matching.py_docs.md)

### `forward_outputs`

Occurrences: 5

Context: ...odel_outputs = self.model(**model_inputs)         forward_outputs = {"model_outputs": model_outputs, "target_sizes"...

[View in documentation](keypoint_matching.py_docs.md)

### `image_pair`

Occurrences: 4

Context: ...n [images]         if all(             isinstance(image_pair, Sequence)             and len(image_pair) == 2  ...

[View in documentation](keypoint_matching.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ... for image in images]         model_inputs = self.image_processor(images=images, return_tensors="pt")         model...

[View in documentation](keypoint_matching.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ...n  from typing_extensions import overload  from ..image_utils import is_pil_image from ..utils import is_vision...

[View in documentation](keypoint_matching.py_docs.md)

### `is_pil_image`

Occurrences: 2

Context: ...nsions import overload  from ..image_utils import is_pil_image from ..utils import is_vision_available, requires...

[View in documentation](keypoint_matching.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...age_utils import is_pil_image from ..utils import is_vision_available, requires_backends from .base import Pipeline   i...

[View in documentation](keypoint_matching.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_image   ImagePair: TypeAlias = Sequence[Union["Image.Im...

[View in documentation](keypoint_matching.py_docs.md)

### `matching_scores`

Occurrences: 1

Context: ...s["keypoints1"],             postprocess_outputs["matching_scores"],         ):             kp_0 = Keypoint(x=kp_0[...

[View in documentation](keypoint_matching.py_docs.md)

### `model_inputs`

Occurrences: 8

Context: ...ge, timeout=timeout) for image in images]         model_inputs = self.image_processor(images=images, return_tens...

[View in documentation](keypoint_matching.py_docs.md)

### `model_outputs`

Occurrences: 6

Context: ...puts = preprocess_outputs["model_inputs"]         model_outputs = self.model(**model_inputs)         forward_outp...

[View in documentation](keypoint_matching.py_docs.md)

### `overload`

Occurrences: 3

Context: ..., TypedDict, Union  from typing_extensions import overload  from ..image_utils import is_pil_image from ..ut...

[View in documentation](keypoint_matching.py_docs.md)

### `pair_result`

Occurrences: 5

Context: ...tprocess_outputs = postprocess_outputs[0]         pair_result = []         for kp_0, kp_1, score in zip(       ...

[View in documentation](keypoint_matching.py_docs.md)

### `post_process_keypoint_matching`

Occurrences: 1

Context: ...       postprocess_outputs = self.image_processor.post_process_keypoint_matching(             model_outputs, target_sizes=target_s...

[View in documentation](keypoint_matching.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...sizes"]]}         return forward_outputs      def postprocess(self, forward_outputs, threshold=0.0) -> list[Mat...

[View in documentation](keypoint_matching.py_docs.md)

### `postprocess_outputs`

Occurrences: 6

Context: ...t_sizes = forward_outputs["target_sizes"]         postprocess_outputs = self.image_processor.post_process_keypoint_matc...

[View in documentation](keypoint_matching.py_docs.md)

### `postprocess_params`

Occurrences: 3

Context: ...   preprocess_params["timeout"] = timeout         postprocess_params = {}         if threshold is not None:           ...

[View in documentation](keypoint_matching.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...return outputs[0]         return outputs      def preprocess(self, images, timeout=None):         images = [lo...

[View in documentation](keypoint_matching.py_docs.md)

### `preprocess_outputs`

Occurrences: 5

Context: ..._sizes = [image.size for image in images]         preprocess_outputs = {"model_inputs": model_inputs, "target_sizes": ...

[View in documentation](keypoint_matching.py_docs.md)

### `preprocess_params`

Occurrences: 3

Context: ...ters(self, threshold=None, timeout=None):         preprocess_params = {}         if timeout is not None:             ...

[View in documentation](keypoint_matching.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...il_image from ..utils import is_vision_available, requires_backends from .base import Pipeline   if is_vision_availab...

[View in documentation](keypoint_matching.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...odel_inputs = self.image_processor(images=images, return_tensors="pt")         model_inputs = model_inputs.to(self...

[View in documentation](keypoint_matching.py_docs.md)

### `target_sizes`

Occurrences: 9

Context: ...odel_inputs = model_inputs.to(self.dtype)         target_sizes = [image.size for image in images]         prepro...

[View in documentation](keypoint_matching.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Sequence from typing import Any, TypeAlias, TypedDict, Union  from typ...

[View in documentation](keypoint_matching.py_docs.md)

### `typing_extensions`

Occurrences: 1

Context: ...ing import Any, TypeAlias, TypedDict, Union  from typing_extensions import overload  from ..image_utils import is_pil...

[View in documentation](keypoint_matching.py_docs.md)

### `validate_image_pairs`

Occurrences: 2

Context: ...keypoint_image_1: Keypoint     score: float   def validate_image_pairs(images: Any) -> Sequence[Sequence[ImagePair]]:   ...

[View in documentation](keypoint_matching.py_docs.md)

