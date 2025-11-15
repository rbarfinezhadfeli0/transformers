# Keywords: processing_clipseg.py

**File**: `src/transformers/models/clipseg/processing_clipseg.py`
**Keywords extracted**: 27

---

## Keyword Index

### `BatchEncoding`

Occurrences: 4

Context: ...essorMixin from ...tokenization_utils_base import BatchEncoding   class CLIPSegProcessor(ProcessorMixin):     r""...

[View in documentation](processing_clipseg.py_docs.md)

### `CLIPSegProcessor`

Occurrences: 5

Context: ...enization_utils_base import BatchEncoding   class CLIPSegProcessor(ProcessorMixin):     r"""     Constructs a CLIPSe...

[View in documentation](processing_clipseg.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_clipseg.py_docs.md)

### `NumPy`

Occurrences: 4

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](processing_clipseg.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ... for CLIPSeg """  from ...processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncod...

[View in documentation](processing_clipseg.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](processing_clipseg.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...h.              return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](processing_clipseg.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...mpt is None and images is None:             raise ValueError("You have to specify either text, visual prompt o...

[View in documentation](processing_clipseg.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...PTokenizerFast`]. See the     [`~CLIPSegProcessor.__call__`] and [`~CLIPSegProcessor.decode`] for more infor...

[View in documentation](processing_clipseg.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor=None, tokenizer=None, **kwa...

[View in documentation](processing_clipseg.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_clipseg.py_docs.md)

### `conditional_pixel_values`

Occurrences: 2

Context: ...s": image_features.pixel_values,                 "conditional_pixel_values": prompt_features.pixel_values,             }    ...

[View in documentation](processing_clipseg.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...args)          if images is not None:             image_features = self.image_processor(images, return_tensors=ret...

[View in documentation](processing_clipseg.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         image_processor ([`ViTImageProcessor`], *optional*):             ...

[View in documentation](processing_clipseg.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ing`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_clipseg.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_clipseg.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_clipseg.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...xt` is not               `None`).             - **pixel_values** -- Pixel values to be fed to a model. Returned ...

[View in documentation](processing_clipseg.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...age/Text processor class for CLIPSeg """  from ...processing_utils import ProcessorMixin from ...tokenization_utils_...

[View in documentation](processing_clipseg.py_docs.md)

### `prompt_features`

Occurrences: 3

Context: ...        if visual_prompt is not None:             prompt_features = self.image_processor(visual_prompt, return_tens...

[View in documentation](processing_clipseg.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_clipseg.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...self, text=None, images=None, visual_prompt=None, return_tensors=None, **kwargs):         """         Main method ...

[View in documentation](processing_clipseg.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...return BatchEncoding(data=dict(**image_features), tensor_type=return_tensors)   __all__ = ["CLIPSegProcessor"] ...

[View in documentation](processing_clipseg.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ......processing_utils import ProcessorMixin from ...tokenization_utils_base import BatchEncoding   class CLIPSegProcessor(Pro...

[View in documentation](processing_clipseg.py_docs.md)

### `visual_prompt`

Occurrences: 8

Context: ...)      def __call__(self, text=None, images=None, visual_prompt=None, return_tensors=None, **kwargs):         """...

[View in documentation](processing_clipseg.py_docs.md)

