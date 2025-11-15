# Keywords: document_question_answering.py

**File**: `src/transformers/pipelines/document_question_answering.py`
**Keywords extracted**: 135

---

## Keyword Index

### `AutoModelForDocumentQuestionAnswering`

Occurrences: 1

Context: ...  Document Question Answering pipeline using any `AutoModelForDocumentQuestionAnswering`. The inputs/outputs are     similar to the (extr...

[View in documentation](document_question_answering.py_docs.md)

### `ChunkPipeline`

Occurrences: 2

Context: ...ision_available,     logging, ) from .base import ChunkPipeline, build_pipeline_init_args from .question_answerin...

[View in documentation](document_question_answering.py_docs.md)

### `DocumentQuestionAnsweringPipeline`

Occurrences: 2

Context: ..._image_processor=True, has_tokenizer=True)) class DocumentQuestionAnsweringPipeline(ChunkPipeline):     # TODO: Update task_summary d...

[View in documentation](document_question_answering.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ...import GenerationConfig from ..utils import (     ExplicitEnum,     add_end_docstrings,     is_pytesseract_avail...

[View in documentation](document_question_answering.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...oad  import numpy as np  from ..generation import GenerationConfig from ..utils import (     ExplicitEnum,     add_e...

[View in documentation](document_question_answering.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The Impira Team and the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](document_question_answering.py_docs.md)

### `Image`

Occurrences: 8

Context: ...s   if is_vision_available():     from PIL import Image      from ..image_utils import load_image  if is_...

[View in documentation](document_question_answering.py_docs.md)

### `MODEL_FOR_DOCUMENT_QUESTION_ANSWERING_MAPPING_NAMES`

Occurrences: 2

Context: ...orch      from ..models.auto.modeling_auto import MODEL_FOR_DOCUMENT_QUESTION_ANSWERING_MAPPING_NAMES  TESSERACT_LOADED = False if is_pytesseract_avail...

[View in documentation](document_question_answering.py_docs.md)

### `ModelType`

Occurrences: 10

Context: ...xes")      return words, normalized_boxes   class ModelType(ExplicitEnum):     LayoutLM = "layoutlm"     Layo...

[View in documentation](document_question_answering.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...en(words) != len(normalized_boxes):         raise ValueError("Not as many words as there are bounding boxes") ...

[View in documentation](document_question_answering.py_docs.md)

### `VisionEncoderDecoder`

Occurrences: 8

Context: ...utlm"     LayoutLMv2andv3 = "layoutlmv2andv3"     VisionEncoderDecoder = "vision_encoder_decoder"   @add_end_docstrings(...

[View in documentation](document_question_answering.py_docs.md)

### `VisionEncoderDecoderConfig`

Occurrences: 1

Context: ...      if self.model.config.__class__.__name__ == "VisionEncoderDecoderConfig":             self.model_type = ModelType.VisionE...

[View in documentation](document_question_answering.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 1

Context: ...             raise ValueError("If you are using a VisionEncoderDecoderModel, you must provide a feature extractor")          ...

[View in documentation](document_question_answering.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...params, postprocess_params      @overload     def __call__(         self,         image: Union["Image.Image"...

[View in documentation](document_question_answering.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfig(         max_new_tokens=256,     )      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](document_question_answering.py_docs.md)

### `_forward`

Occurrences: 1

Context: ..._idx == num_spans - 1,                 }      def _forward(self, model_inputs, **generate_kwargs):         p...

[View in documentation](document_question_answering.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...f.model_type = ModelType.LayoutLMv2andv3      def _sanitize_parameters(         self,         padding=None,         doc_...

[View in documentation](document_question_answering.py_docs.md)

### `actual_box`

Occurrences: 2

Context: ...y, w, h in zip(left, top, width, height):         actual_box = [x, y, x + w, y + h]         actual_boxes.appen...

[View in documentation](document_question_answering.py_docs.md)

### `actual_boxes`

Occurrences: 3

Context: ...to (left, top, left+width, top+height) format     actual_boxes = []     for x, y, w, h in zip(left, top, width, ...

[View in documentation](document_question_answering.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...onfig from ..utils import (     ExplicitEnum,     add_end_docstrings,     is_pytesseract_available,     is_torch_avail...

[View in documentation](document_question_answering.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ... self.tokenizer(                     task_prompt, add_special_tokens=False, return_tensors="pt"                 ).inpu...

[View in documentation](document_question_answering.py_docs.md)

### `apply_tesseract`

Occurrences: 4

Context: ...ing.get_logger(__name__)   # normalize_bbox() and apply_tesseract() are derived from apply_tesseract in models/layo...

[View in documentation](document_question_answering.py_docs.md)

### `assistant_model`

Occurrences: 3

Context: ...    forward_params = {}         if getattr(self, "assistant_model", None) is not None:             forward_params["...

[View in documentation](document_question_answering.py_docs.md)

### `assistant_tokenizer`

Occurrences: 3

Context: ... = self.assistant_model         if getattr(self, "assistant_tokenizer", None) is not None:             forward_params["...

[View in documentation](document_question_answering.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...l_outputs["words"] = words         model_outputs["attention_mask"] = model_inputs.get("attention_mask", None)     ...

[View in documentation](document_question_answering.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...uts, **kwargs):         sequence = self.tokenizer.batch_decode(model_outputs["sequences"])[0]          # TODO: A...

[View in documentation](document_question_answering.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...,     logging, ) from .base import ChunkPipeline, build_pipeline_init_args from .question_answering import select_starts_end...

[View in documentation](document_question_answering.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...r model is Donut")         else:             self.check_model_type(MODEL_FOR_DOCUMENT_QUESTION_ANSWERING_MAPPING_NAM...

[View in documentation](document_question_answering.py_docs.md)

### `cls_index`

Occurrences: 2

Context: ...okenizer.cls_token_id)[0]                     for cls_index in cls_indices:                         p_mask[sp...

[View in documentation](document_question_answering.py_docs.md)

### `cls_indices`

Occurrences: 2

Context: ...zer.cls_token_id is not None:                     cls_indices = np.nonzero(np.array(input_ids_span_idx) == self...

[View in documentation](document_question_answering.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ..."input_ids"][span_idx]                 # keep the cls_token unmasked (some models use it to indicate unanswer...

[View in documentation](document_question_answering.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...able questions)                 if self.tokenizer.cls_token_id is not None:                     cls_indices = np...

[View in documentation](document_question_answering.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ... image_features["pixel_values"],                 "decoder_input_ids": self.tokenizer(                     task_prompt...

[View in documentation](document_question_answering.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...ss(         self,         input,         padding="do_not_pad",         doc_stride=None,         max_seq_len=No...

[View in documentation](document_question_answering.py_docs.md)

### `doc_stride`

Occurrences: 10

Context: ...ters(         self,         padding=None,         doc_stride=None,         max_question_len=None,         lang...

[View in documentation](document_question_answering.py_docs.md)

### `document_qa`

Occurrences: 2

Context: ...   >>> from transformers import pipeline      >>> document_qa = pipeline(model="impira/layoutlm-document-qa")  ...

[View in documentation](document_question_answering.py_docs.md)

### `end_logits`

Occurrences: 4

Context: ...ut["start_logits"].float()             if output["end_logits"].dtype in (torch.bfloat16, torch.float16):      ...

[View in documentation](document_question_answering.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...       sequence = sequence.replace(self.tokenizer.eos_token, "").replace(self.tokenizer.pad_token, "")       ...

[View in documentation](document_question_answering.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...atures.update(image_inputs)             elif self.feature_extractor is not None:                 image_features.updat...

[View in documentation](document_question_answering.py_docs.md)

### `forward_params`

Occurrences: 5

Context: ...ible_answer"] = handle_impossible_answer          forward_params = {}         if getattr(self, "assistant_model", ...

[View in documentation](document_question_answering.py_docs.md)

### `generate_kwargs`

Occurrences: 4

Context: ...        }      def _forward(self, model_inputs, **generate_kwargs):         p_mask = model_inputs.pop("p_mask", Non...

[View in documentation](document_question_answering.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ...ation parameters in its configuration files     (`generation_config.json`), the following default values will be used...

[View in documentation](document_question_answering.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...D = True     import pytesseract  logger = logging.get_logger(__name__)   # normalize_bbox() and apply_tesserac...

[View in documentation](document_question_answering.py_docs.md)

### `handle_impossible_answer`

Occurrences: 9

Context: ...    max_seq_len=None,         top_k=None,         handle_impossible_answer=None,         timeout=None,         **kwargs,    ...

[View in documentation](document_question_answering.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ...r"   @add_end_docstrings(build_pipeline_init_args(has_image_processor=True, has_tokenizer=True)) class DocumentQuestion...

[View in documentation](document_question_answering.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ...uild_pipeline_init_args(has_image_processor=True, has_tokenizer=True)) class DocumentQuestionAnsweringPipeline(Ch...

[View in documentation](document_question_answering.py_docs.md)

### `https`

Occurrences: 4

Context: ...ment-qa")     >>> document_qa(     ...     image="https://huggingface.co/spaces/impira/docquery/resolve/2...

[View in documentation](document_question_answering.py_docs.md)

### `image_features`

Occurrences: 10

Context: ..._seq_len // 2, 256)          image = None         image_features = {}         if input.get("image", None) is not N...

[View in documentation](document_question_answering.py_docs.md)

### `image_height`

Occurrences: 2

Context: ...actual_boxes.append(actual_box)      image_width, image_height = image.size      # finally, normalize the boundi...

[View in documentation](document_question_answering.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...self.image_processor is not None:                 image_inputs = self.image_processor(images=image, return_tenso...

[View in documentation](document_question_answering.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...ut["image"], timeout=timeout)             if self.image_processor is not None:                 image_inputs = self....

[View in documentation](document_question_answering.py_docs.md)

### `image_to_data`

Occurrences: 1

Context: ... boxes."""     # apply OCR     data = pytesseract.image_to_data(image, lang=lang, output_type="dict", config=tess...

[View in documentation](document_question_answering.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...vailable():     from PIL import Image      from ..image_utils import load_image  if is_torch_available():     i...

[View in documentation](document_question_answering.py_docs.md)

### `image_width`

Occurrences: 2

Context: ...+ h]         actual_boxes.append(actual_box)      image_width, image_height = image.size      # finally, normal...

[View in documentation](document_question_answering.py_docs.md)

### `input_id`

Occurrences: 2

Context: ...                bbox = []                     for input_id, sequence_id, word_id in zip(                    ...

[View in documentation](document_question_answering.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...kens=False, return_tensors="pt"                 ).input_ids,                 "return_dict_in_generate": True,...

[View in documentation](document_question_answering.py_docs.md)

### `input_ids_span_idx`

Occurrences: 2

Context: ...= image_features["pixel_values"]                  input_ids_span_idx = encoding["input_ids"][span_idx]                ...

[View in documentation](document_question_answering.py_docs.md)

### `irrelevant_indices`

Occurrences: 6

Context: ...ter empty words and corresponding coordinates     irrelevant_indices = [idx for idx, word in enumerate(words) if not w...

[View in documentation](document_question_answering.py_docs.md)

### `is_last`

Occurrences: 6

Context: ...      "output_attentions": True,                 "is_last": True,             }         else:             t...

[View in documentation](document_question_answering.py_docs.md)

### `is_pytesseract_available`

Occurrences: 2

Context: ...t (     ExplicitEnum,     add_end_docstrings,     is_pytesseract_available,     is_torch_available,     is_vision_available,...

[View in documentation](document_question_answering.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ..._pair"] = words                 tokenizer_kwargs["is_split_into_words"] = True             else:                 tokeni...

[View in documentation](document_question_answering.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...end_docstrings,     is_pytesseract_available,     is_torch_available,     is_vision_available,     logging, ) from .ba...

[View in documentation](document_question_answering.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ytesseract_available,     is_torch_available,     is_vision_available,     logging, ) from .base import ChunkPipeline, ...

[View in documentation](document_question_answering.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_image  if is_torch_available():     import torch      f...

[View in documentation](document_question_answering.py_docs.md)

### `max_answer_len`

Occurrences: 11

Context: ...     tesseract_config: str | None = None,         max_answer_len=None,         max_seq_len=None,         top_k=Non...

[View in documentation](document_question_answering.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...                 padding=padding,                 max_length=max_seq_len,                 stride=doc_stride,  ...

[View in documentation](document_question_answering.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ... the following default values will be used:     - max_new_tokens: 256      Example:      ```python     >>> from tr...

[View in documentation](document_question_answering.py_docs.md)

### `max_question_len`

Occurrences: 5

Context: ...   padding=None,         doc_stride=None,         max_question_len=None,         lang: str | None = None,         te...

[View in documentation](document_question_answering.py_docs.md)

### `max_seq_len`

Occurrences: 10

Context: ...None = None,         max_answer_len=None,         max_seq_len=None,         top_k=None,         handle_impossib...

[View in documentation](document_question_answering.py_docs.md)

### `min_null_score`

Occurrences: 5

Context: ...False, max_answer_len=15, **kwargs     ):         min_null_score = 1000000  # large and positive         answers =...

[View in documentation](document_question_answering.py_docs.md)

### `model_inputs`

Occurrences: 8

Context: ...ns - 1,                 }      def _forward(self, model_inputs, **generate_kwargs):         p_mask = model_input...

[View in documentation](document_question_answering.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...is None:             max_seq_len = self.tokenizer.model_max_length          if doc_stride is None:             doc_s...

[View in documentation](document_question_answering.py_docs.md)

### `model_outputs`

Occurrences: 17

Context: ...on_config"] = self.generation_config              model_outputs = self.model.generate(**model_inputs, **generate_...

[View in documentation](document_question_answering.py_docs.md)

### `model_type`

Occurrences: 10

Context: ...== "VisionEncoderDecoderConfig":             self.model_type = ModelType.VisionEncoderDecoder             if s...

[View in documentation](document_question_answering.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...lable():     import torch      from ..models.auto.modeling_auto import MODEL_FOR_DOCUMENT_QUESTION_ANSWERING_MAPP...

[View in documentation](document_question_answering.py_docs.md)

### `normalize_bbox`

Occurrences: 1

Context: ...seract  logger = logging.get_logger(__name__)   # normalize_bbox() and apply_tesseract() are derived from apply_te...

[View in documentation](document_question_answering.py_docs.md)

### `normalize_box`

Occurrences: 2

Context: ...o avoid creating an # unnecessary dependency. def normalize_box(box, width, height):     return [         int(100...

[View in documentation](document_question_answering.py_docs.md)

### `normalized_boxes`

Occurrences: 4

Context: ...      # finally, normalize the bounding boxes     normalized_boxes = []     for box in actual_boxes:         normali...

[View in documentation](document_question_answering.py_docs.md)

### `num_spans`

Occurrences: 4

Context: ...apping", None)  # We do not use this              num_spans = len(encoding["input_ids"])              # p_mas...

[View in documentation](document_question_answering.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...e from typing import Any, Union, overload  import numpy as np  from ..generation import GenerationConfig ...

[View in documentation](document_question_answering.py_docs.md)

### `only_second`

Occurrences: 1

Context: ..._token_type_ids=True,                 truncation="only_second",                 return_overflowing_tokens=True,...

[View in documentation](document_question_answering.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...,                 "words": None,                 "output_attentions": True,                 "is_last": True,         ...

[View in documentation](document_question_answering.py_docs.md)

### `output_type`

Occurrences: 1

Context: ...ata = pytesseract.image_to_data(image, lang=lang, output_type="dict", config=tesseract_config)     words, left,...

[View in documentation](document_question_answering.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 1

Context: ...: ydshieh and/or Narsil             encoding.pop("overflow_to_sample_mapping", None)  # We do not use this              num_sp...

[View in documentation](document_question_answering.py_docs.md)

### `p_mask`

Occurrences: 12

Context: ...ld {                 **encoding,                 "p_mask": None,                 "word_ids": None,        ...

[View in documentation](document_question_answering.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...f.tokenizer.eos_token, "").replace(self.tokenizer.pad_token, "")         sequence = re.sub(r"<.*?>", "", sequ...

[View in documentation](document_question_answering.py_docs.md)

### `padding_side`

Occurrences: 2

Context: ...xes"                 )          if self.tokenizer.padding_side != "right":             raise ValueError(        ...

[View in documentation](document_question_answering.py_docs.md)

### `pipeline`

Occurrences: 24

Context: ..._extraction_layoutlmv3.py. # However, because the pipeline may evolve from what layoutlmv3 currently does, i...

[View in documentation](document_question_answering.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This document question answering pipeline c...

[View in documentation](document_question_answering.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...ing = {                 "inputs": image_features["pixel_values"],                 "decoder_input_ids": self.toke...

[View in documentation](document_question_answering.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...] = is_last         return model_outputs      def postprocess(self, model_outputs, top_k=1, **kwargs):         ...

[View in documentation](document_question_answering.py_docs.md)

### `postprocess_encoder_decoder_single`

Occurrences: 2

Context: ...VisionEncoderDecoder:             answers = [self.postprocess_encoder_decoder_single(o) for o in model_outputs]         else:         ...

[View in documentation](document_question_answering.py_docs.md)

### `postprocess_extractive_qa`

Occurrences: 2

Context: ...outputs]         else:             answers = self.postprocess_extractive_qa(model_outputs, top_k=top_k, **kwargs)          an...

[View in documentation](document_question_answering.py_docs.md)

### `postprocess_params`

Occurrences: 5

Context: ...      **kwargs,     ):         preprocess_params, postprocess_params = {}, {}         if padding is not None:         ...

[View in documentation](document_question_answering.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...eturn super().__call__(inputs, **kwargs)      def preprocess(         self,         input,         padding="do...

[View in documentation](document_question_answering.py_docs.md)

### `preprocess_params`

Occurrences: 9

Context: ...   timeout=None,         **kwargs,     ):         preprocess_params, postprocess_params = {}, {}         if padding i...

[View in documentation](document_question_answering.py_docs.md)

### `pytesseract`

Occurrences: 3

Context: ...ailable():     TESSERACT_LOADED = True     import pytesseract  logger = logging.get_logger(__name__)   # normal...

[View in documentation](document_question_answering.py_docs.md)

### `question_answering`

Occurrences: 2

Context: ...ort ChunkPipeline, build_pipeline_init_args from .question_answering import select_starts_ends   if is_vision_availabl...

[View in documentation](document_question_answering.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...pt"                 ).input_ids,                 "return_dict_in_generate": True,             }             yield {        ...

[View in documentation](document_question_answering.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...        truncation="only_second",                 return_overflowing_tokens=True,                 **tokenizer_kwargs,        ...

[View in documentation](document_question_answering.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...image_inputs = self.image_processor(images=image, return_tensors="pt")                 image_inputs = image_inputs...

[View in documentation](document_question_answering.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...               stride=doc_stride,                 return_token_type_ids=True,                 truncation="only_second",  ...

[View in documentation](document_question_answering.py_docs.md)

### `s_answer`

Occurrences: 3

Context: ...cvqa><s_question>{input['question']}</s_question><s_answer>"             # Adapted from https://huggingface....

[View in documentation](document_question_answering.py_docs.md)

### `s_docvqa`

Occurrences: 1

Context: ...isionEncoderDecoder:             task_prompt = f"<s_docvqa><s_question>{input['question']}</s_question><s_an...

[View in documentation](document_question_answering.py_docs.md)

### `s_question`

Occurrences: 2

Context: ...erDecoder:             task_prompt = f"<s_docvqa><s_question>{input['question']}</s_question><s_answer>"      ...

[View in documentation](document_question_answering.py_docs.md)

### `select_starts_ends`

Occurrences: 2

Context: ...ipeline_init_args from .question_answering import select_starts_ends   if is_vision_available():     from PIL import I...

[View in documentation](document_question_answering.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...                  elif input_id == self.tokenizer.sep_token_id:                             bbox.append([1000] *...

[View in documentation](document_question_answering.py_docs.md)

### `sequence_id`

Occurrences: 2

Context: ...      bbox = []                     for input_id, sequence_id, word_id in zip(                         encoding...

[View in documentation](document_question_answering.py_docs.md)

### `sequence_ids`

Occurrences: 2

Context: ...          p_mask = [[tok != 1 for tok in encoding.sequence_ids(span_id)] for span_id in range(num_spans)]       ...

[View in documentation](document_question_answering.py_docs.md)

### `span_encoding`

Occurrences: 4

Context: ...for span_idx in range(num_spans):                 span_encoding = {k: torch.tensor(v[span_idx : span_idx + 1]) fo...

[View in documentation](document_question_answering.py_docs.md)

### `span_id`

Occurrences: 2

Context: ...ask = [[tok != 1 for tok in encoding.sequence_ids(span_id)] for span_id in range(num_spans)]             fo...

[View in documentation](document_question_answering.py_docs.md)

### `span_idx`

Occurrences: 11

Context: ... for span_id in range(num_spans)]             for span_idx in range(num_spans):                 span_encodin...

[View in documentation](document_question_answering.py_docs.md)

### `start_logits`

Occurrences: 4

Context: ...  words = output["words"]              if output["start_logits"].dtype in (torch.bfloat16, torch.float16):      ...

[View in documentation](document_question_answering.py_docs.md)

### `task_prompt`

Occurrences: 2

Context: ...pe == ModelType.VisionEncoderDecoder:             task_prompt = f"<s_docvqa><s_question>{input['question']}</s_...

[View in documentation](document_question_answering.py_docs.md)

### `task_summary`

Occurrences: 1

Context: ...weringPipeline(ChunkPipeline):     # TODO: Update task_summary docs to include an example with document QA and t...

[View in documentation](document_question_answering.py_docs.md)

### `tesseract_config`

Occurrences: 10

Context: ...tesseract(image: "Image.Image", lang: str | None, tesseract_config: str | None):     """Applies Tesseract OCR on a d...

[View in documentation](document_question_answering.py_docs.md)

### `text_pair`

Occurrences: 2

Context: ...stion"].split()                 tokenizer_kwargs["text_pair"] = words                 tokenizer_kwargs["is_sp...

[View in documentation](document_question_answering.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 9

Context: ...t": True,             }         else:             tokenizer_kwargs = {}             if self.model_type == ModelType....

[View in documentation](document_question_answering.py_docs.md)

### `top_k`

Occurrences: 16

Context: ...nswer_len=None,         max_seq_len=None,         top_k=None,         handle_impossible_answer=None,     ...

[View in documentation](document_question_answering.py_docs.md)

### `torch`

Occurrences: 7

Context: ...t load_image  if is_torch_available():     import torch      from ..models.auto.modeling_auto import MODE...

[View in documentation](document_question_answering.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ns: 256      Example:      ```python     >>> from transformers import pipeline      >>> document_qa = pipeline(m...

[View in documentation](document_question_answering.py_docs.md)

### `typing`

Occurrences: 1

Context: ... # limitations under the License.  import re from typing import Any, Union, overload  import numpy as np  ...

[View in documentation](document_question_answering.py_docs.md)

### `vision_encoder_decoder`

Occurrences: 1

Context: ...3 = "layoutlmv2andv3"     VisionEncoderDecoder = "vision_encoder_decoder"   @add_end_docstrings(build_pipeline_init_args(h...

[View in documentation](document_question_answering.py_docs.md)

### `what`

Occurrences: 1

Context: .... # However, because the pipeline may evolve from what layoutlmv3 currently does, it's copied (vs. impor...

[View in documentation](document_question_answering.py_docs.md)

### `word_boxes`

Occurrences: 19

Context: ...mage.Image", str],         question: str,         word_boxes: tuple[str, list[float]] | None = None,         *...

[View in documentation](document_question_answering.py_docs.md)

### `word_end`

Occurrences: 4

Context: ...tarts, ends, scores):                 word_start, word_end = word_ids[start], word_ids[end]                 ...

[View in documentation](document_question_answering.py_docs.md)

### `word_id`

Occurrences: 2

Context: ...[]                     for input_id, sequence_id, word_id in zip(                         encoding.input_id...

[View in documentation](document_question_answering.py_docs.md)

### `word_ids`

Occurrences: 12

Context: ...                 "p_mask": None,                 "word_ids": None,                 "words": None,           ...

[View in documentation](document_question_answering.py_docs.md)

### `word_start`

Occurrences: 4

Context: ...ore in zip(starts, ends, scores):                 word_start, word_end = word_ids[start], word_ids[end]       ...

[View in documentation](document_question_answering.py_docs.md)

