# Keywords: doc.py

**File**: `src/transformers/utils/doc.py`
**Keywords extracted**: 133

---

## Keyword Index

### `AudioClassification`

Occurrences: 3

Context: ...DEL_SAMPLE,     "CTC": PT_SPEECH_CTC_SAMPLE,     "AudioClassification": PT_SPEECH_SEQ_CLASS_SAMPLE,     "AudioFrameClas...

[View in documentation](doc.py_docs.md)

### `AudioFrameClassification`

Occurrences: 3

Context: ...Classification": PT_SPEECH_SEQ_CLASS_SAMPLE,     "AudioFrameClassification": PT_SPEECH_FRAME_CLASS_SAMPLE,     "AudioXVector...

[View in documentation](doc.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 6

Context: ...:      ```python     >>> from transformers import AutoFeatureExtractor, {model_class}     >>> from datasets import load_...

[View in documentation](doc.py_docs.md)

### `AutoImageProcessor`

Occurrences: 6

Context: ...:      ```python     >>> from transformers import AutoImageProcessor, {model_class}     >>> import torch     >>> from ...

[View in documentation](doc.py_docs.md)

### `AutoProcessor`

Occurrences: 12

Context: ...:      ```python     >>> from transformers import AutoProcessor, {model_class}     >>> import torch     >>> from ...

[View in documentation](doc.py_docs.md)

### `AutoTokenizer`

Occurrences: 16

Context: ...:      ```python     >>> from transformers import AutoTokenizer, {model_class}     >>> import torch      >>> toke...

[View in documentation](doc.py_docs.md)

### `BaseModel`

Occurrences: 2

Context: ...M_SAMPLE,     "LMHead": PT_CAUSAL_LM_SAMPLE,     "BaseModel": PT_BASE_MODEL_SAMPLE,     "SpeechBaseModel": PT...

[View in documentation](doc.py_docs.md)

### `CosineSimilarity`

Occurrences: 1

Context: ...ity-based retrieval     >>> cosine_sim = torch.nn.CosineSimilarity(dim=-1)     >>> similarity = cosine_sim(embedding...

[View in documentation](doc.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...s:         [`{full_output_type}`] or `tuple(torch.FloatTensor)`: A [`{full_output_type}`] or a tuple of        ...

[View in documentation](doc.py_docs.md)

### `FunctionType`

Occurrences: 1

Context: ...om/a/6528148/190597 (Glenn Maynard)     g = types.FunctionType(f.__code__, f.__globals__, name=f.__name__, argde...

[View in documentation](doc.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](doc.py_docs.md)

### `Image`

Occurrences: 5

Context: ...  Example:      ```python     >>> from PIL import Image     >>> import requests     >>> from transformers...

[View in documentation](doc.py_docs.md)

### `ImageClassification`

Occurrences: 3

Context: ...sionBaseModel": PT_VISION_BASE_MODEL_SAMPLE,     "ImageClassification": PT_VISION_SEQ_CLASS_SAMPLE, }   TEXT_TO_AUDIO_S...

[View in documentation](doc.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ....logits      >>> # model predicts one of the 1000 ImageNet classes     >>> predicted_label = logits.argmax(-...

[View in documentation](doc.py_docs.md)

### `MultipleChoice`

Occurrences: 3

Context: ...sification": PT_TOKEN_CLASSIFICATION_SAMPLE,     "MultipleChoice": PT_MULTIPLE_CHOICE_SAMPLE,     "MaskedLM": PT_M...

[View in documentation](doc.py_docs.md)

### `OrderedDict`

Occurrences: 3

Context: ...ort textwrap import types from collections import OrderedDict   def get_docstring_indentation_level(func):     ...

[View in documentation](doc.py_docs.md)

### `QuestionAnswering`

Occurrences: 3

Context: ...ication": PT_SEQUENCE_CLASSIFICATION_SAMPLE,     "QuestionAnswering": PT_QUESTION_ANSWERING_SAMPLE,     "TokenClassif...

[View in documentation](doc.py_docs.md)

### `SequenceClassification`

Occurrences: 4

Context: ...tput}     ``` """   PT_SAMPLE_DOCSTRINGS = {     "SequenceClassification": PT_SEQUENCE_CLASSIFICATION_SAMPLE,     "Questio...

[View in documentation](doc.py_docs.md)

### `SpeechBaseModel`

Occurrences: 2

Context: ...MPLE,     "BaseModel": PT_BASE_MODEL_SAMPLE,     "SpeechBaseModel": PT_SPEECH_BASE_MODEL_SAMPLE,     "CTC": PT_SPEE...

[View in documentation](doc.py_docs.md)

### `StopIteration`

Occurrences: 1

Context: ...y) - len(first_non_empty.lstrip())         except StopIteration:             doc_indentation = correct_indentatio...

[View in documentation](doc.py_docs.md)

### `TokenClassification`

Occurrences: 3

Context: ...ionAnswering": PT_QUESTION_ANSWERING_SAMPLE,     "TokenClassification": PT_TOKEN_CLASSIFICATION_SAMPLE,     "MultipleCh...

[View in documentation](doc.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...string)         elif add_intro:             raise ValueError(                 f"No `Args` or `Parameters` sect...

[View in documentation](doc.py_docs.md)

### `VisionBaseModel`

Occurrences: 2

Context: ...   "AudioXVector": PT_SPEECH_XVECTOR_SAMPLE,     "VisionBaseModel": PT_VISION_BASE_MODEL_SAMPLE,     "ImageClassifi...

[View in documentation](doc.py_docs.md)

### `_convert_output_args_doc`

Occurrences: 2

Context: ..." if search is None else search.groups()[0]   def _convert_output_args_doc(output_args_doc):     """Convert output_args_doc ...

[View in documentation](doc.py_docs.md)

### `_get_indent`

Occurrences: 5

Context: ...ation ([`{config_class}`]) and inputs.  """   def _get_indent(t):     """Returns the indentation in the first l...

[View in documentation](doc.py_docs.md)

### `_prepare_output_docstrings`

Occurrences: 3

Context: ...", blocks[i])      return "\n".join(blocks)   def _prepare_output_docstrings(output_type, config_class, min_indent=None, add_i...

[View in documentation](doc.py_docs.md)

### `add_code_sample_docstrings`

Occurrences: 1

Context: ...\n", "\n", docstring)      return docstring   def add_code_sample_docstrings(     *docstr,     processor_class=None,     check...

[View in documentation](doc.py_docs.md)

### `add_end_docstrings`

Occurrences: 1

Context: ...  return fn      return docstring_decorator   def add_end_docstrings(*docstr):     def docstring_decorator(fn):       ...

[View in documentation](doc.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...rue,     ...     return_tensors="pt",     ...     add_generation_prompt=True     ... )     >>> # Generate     >>> generat...

[View in documentation](doc.py_docs.md)

### `add_intro`

Occurrences: 3

Context: ...rings(output_type, config_class, min_indent=None, add_intro=True):     """     Prepares the return part of th...

[View in documentation](doc.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...ngFace is a company based in Paris and New York", add_special_tokens=False, return_tensors="pt"     ... )      >>> wit...

[View in documentation](doc.py_docs.md)

### `add_start_docstrings`

Occurrences: 1

Context: ...lstrip())     return 4 + function_def_level   def add_start_docstrings(*docstr):     def docstring_decorator(fn):       ...

[View in documentation](doc.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 1

Context: ...  return fn      return docstring_decorator   def add_start_docstrings_to_model_forward(*docstr):     def docstring_decorator(fn):       ...

[View in documentation](doc.py_docs.md)

### `answer_end_index`

Occurrences: 2

Context: ...art_index = outputs.start_logits.argmax()     >>> answer_end_index = outputs.end_logits.argmax()      >>> predict_an...

[View in documentation](doc.py_docs.md)

### `answer_start_index`

Occurrences: 2

Context: ...):     ...     outputs = model(**inputs)      >>> answer_start_index = outputs.start_logits.argmax()     >>> answer_en...

[View in documentation](doc.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ......     }},     ... ]      >>> inputs = processor.apply_chat_template(     ...     messages,     ...     tokenize=True,...

[View in documentation](doc.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ....input_ids == tokenizer.mask_token_id)[0].nonzero(as_tuple=True)[0]      >>> predicted_token_id = logits[0, ...

[View in documentation](doc.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...anscribe speech     >>> transcription = processor.batch_decode(predicted_ids)     >>> transcription[0]     {expe...

[View in documentation](doc.py_docs.md)

### `built_doc`

Occurrences: 4

Context: ...put_docstrings(output_type, config_class)         built_doc = code_sample.format(**doc_kwargs)         if rev...

[View in documentation](doc.py_docs.md)

### `class_name`

Occurrences: 2

Context: ...docstr):     def docstring_decorator(fn):         class_name = f"[`{fn.__qualname__.split('.')[0]}`]"         ...

[View in documentation](doc.py_docs.md)

### `code_sample`

Occurrences: 19

Context: ...model_class) and modality == "audio":             code_sample = sample_docstrings["AudioClassification"]       ...

[View in documentation](doc.py_docs.md)

### `collections`

Occurrences: 1

Context: ...spect import re import textwrap import types from collections import OrderedDict   def get_docstring_indentatio...

[View in documentation](doc.py_docs.md)

### `config_class`

Occurrences: 8

Context: ...      elements depending on the configuration ([`{config_class}`]) and inputs.  """   def _get_indent(t):     ""...

[View in documentation](doc.py_docs.md)

### `copy_func`

Occurrences: 1

Context: ...  return fn      return docstring_decorator   def copy_func(f):     """Returns a copy of a function f."""    ...

[View in documentation](doc.py_docs.md)

### `correct_indentation`

Occurrences: 5

Context: ...r silently ignores them.      </Tip> """          correct_indentation = get_docstring_indentation_level(fn)         cur...

[View in documentation](doc.py_docs.md)

### `cosine_sim`

Occurrences: 2

Context: ...sed for cosine similarity-based retrieval     >>> cosine_sim = torch.nn.CosineSimilarity(dim=-1)     >>> simil...

[View in documentation](doc.py_docs.md)

### `current_block`

Occurrences: 6

Context: ... _get_indent(output_args_doc)     blocks = []     current_block = ""     for line in output_args_doc.split("\n"):...

[View in documentation](doc.py_docs.md)

### `current_doc`

Occurrences: 3

Context: ...ion = get_docstring_indentation_level(fn)         current_doc = fn.__doc__ if fn.__doc__ is not None else ""   ...

[View in documentation](doc.py_docs.md)

### `datasets`

Occurrences: 8

Context: ..., {model_class}     >>> import torch     >>> from datasets import load_dataset      >>> dataset = load_datas...

[View in documentation](doc.py_docs.md)

### `defaults`

Occurrences: 1

Context: ...ef docstring_decorator(fn):         # model_class defaults to function's class if not specified otherwise   ...

[View in documentation](doc.py_docs.md)

### `device_map`

Occurrences: 1

Context: ... loading that checkpoint, you can try     adding `device_map="auto"` in the `from_pretrained` call.      </Tip...

[View in documentation](doc.py_docs.md)

### `doc_indentation`

Occurrences: 3

Context: ...c.splitlines() if line.strip() != "")             doc_indentation = len(first_non_empty) - len(first_non_empty.lstr...

[View in documentation](doc.py_docs.md)

### `doc_key`

Occurrences: 2

Context: ... value is not None:             continue          doc_key = "{" + key + "}"         docstring = re.sub(rf"\...

[View in documentation](doc.py_docs.md)

### `doc_kwargs`

Occurrences: 3

Context: ...n a dict to be used         # with the `.format(**doc_kwargs)`. Note that string might         # be formatted ...

[View in documentation](doc.py_docs.md)

### `docstring_decorator`

Occurrences: 10

Context: ...evel   def add_start_docstrings(*docstr):     def docstring_decorator(fn):         fn.__doc__ = "".join(docstr) + (fn._...

[View in documentation](doc.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ...ogits.argmax()     >>> answer_end_index = outputs.end_logits.argmax()      >>> predict_answer_tokens = inputs....

[View in documentation](doc.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...del(**inputs, start_positions=target_start_index, end_positions=target_end_index)     >>> loss = outputs.loss    ...

[View in documentation](doc.py_docs.md)

### `expected_loss`

Occurrences: 11

Context: ...s=labels).loss     >>> round(loss.item(), 2)     {expected_loss}     ``` """  PT_QUESTION_ANSWERING_SAMPLE = r"""...

[View in documentation](doc.py_docs.md)

### `expected_output`

Occurrences: 16

Context: ...ass_ids[0]]     >>> predicted_tokens_classes     {expected_output}      >>> labels = predicted_token_class_ids     ...

[View in documentation](doc.py_docs.md)

### `fake_checkpoint`

Occurrences: 2

Context: ... you should use     {real_checkpoint} instead of {fake_checkpoint}. If you get out-of-memory when loading that chec...

[View in documentation](doc.py_docs.md)

### `feature_extractor`

Occurrences: 6

Context: ... dataset.features["audio"].sampling_rate      >>> feature_extractor = AutoFeatureExtractor.from_pretrained("{checkpoi...

[View in documentation](doc.py_docs.md)

### `filter_outputs_from_example`

Occurrences: 2

Context: ...ING_MAPPING_NAMES", "pretraining"),     ] )   def filter_outputs_from_example(docstring, **kwargs):     """     Removes the lin...

[View in documentation](doc.py_docs.md)

### `first_line`

Occurrences: 3

Context: ...return 4     source = inspect.getsource(func)     first_line = source.splitlines()[0]     function_def_level =...

[View in documentation](doc.py_docs.md)

### `first_non_empty`

Occurrences: 3

Context: ...oc__ is not None else ""         try:             first_non_empty = next(line for line in current_doc.splitlines() ...

[View in documentation](doc.py_docs.md)

### `from_pretrained`

Occurrences: 48

Context: ...ou can try     adding `device_map="auto"` in the `from_pretrained` call.      </Tip> """   PT_TOKEN_CLASSIFICATION_...

[View in documentation](doc.py_docs.md)

### `full_output_type`

Occurrences: 7

Context: ...ETURN_INTRODUCTION = r"""     Returns:         [`{full_output_type}`] or `tuple(torch.FloatTensor)`: A [`{full_outpu...

[View in documentation](doc.py_docs.md)

### `func_doc`

Occurrences: 7

Context: ...ple = FAKE_MODEL_DISCLAIMER + code_sample         func_doc = (fn.__doc__ or "") + "".join(docstr)         ou...

[View in documentation](doc.py_docs.md)

### `function_def_level`

Occurrences: 2

Context: ...func)     first_line = source.splitlines()[0]     function_def_level = len(first_line) - len(first_line.lstrip())     ...

[View in documentation](doc.py_docs.md)

### `functools`

Occurrences: 2

Context: ...s: Utilities related to documentation """  import functools import inspect import re import textwrap import t...

[View in documentation](doc.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ..._prompt=True     ... )     >>> # Generate     >>> generate_ids = model.generate(**inputs)     >>> processor.batc...

[View in documentation](doc.py_docs.md)

### `get_docstring_indentation_level`

Occurrences: 2

Context: ...t types from collections import OrderedDict   def get_docstring_indentation_level(func):     """Return the indentation level of the...

[View in documentation](doc.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ... >>> image = dataset["test"]["image"][0]      >>> image_processor = AutoImageProcessor.from_pretrained("{checkpoint...

[View in documentation](doc.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ....argmax()      >>> predict_answer_tokens = inputs.input_ids[0, answer_start_index : answer_end_index + 1]    ...

[View in documentation](doc.py_docs.md)

### `inspect`

Occurrences: 3

Context: ...ted to documentation """  import functools import inspect import re import textwrap import types from colle...

[View in documentation](doc.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...   >>> device = torch.device("cuda" if torch.cuda.is_available() else "cpu")     >>> model.to(device)      >>> #...

[View in documentation](doc.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...l(**inputs)      >>> last_hidden_states = outputs.last_hidden_state     ``` """  PT_MULTIPLE_CHOICE_SAMPLE = r"""    ...

[View in documentation](doc.py_docs.md)

### `last_hidden_states`

Occurrences: 5

Context: ...="pt")     >>> outputs = model(**inputs)      >>> last_hidden_states = outputs.last_hidden_state     ``` """  PT_MULTI...

[View in documentation](doc.py_docs.md)

### `librispeech_asr_demo`

Occurrences: 5

Context: ...  >>> dataset = load_dataset("hf-internal-testing/librispeech_asr_demo", "clean", split="validation")     >>> dataset = ...

[View in documentation](doc.py_docs.md)

### `load_dataset`

Occurrences: 14

Context: ...    >>> import torch     >>> from datasets import load_dataset      >>> dataset = load_dataset("hf-internal-test...

[View in documentation](doc.py_docs.md)

### `mask_token_id`

Occurrences: 2

Context: ...mask_token_index = (inputs.input_ids == tokenizer.mask_token_id)[0].nonzero(as_tuple=True)[0]      >>> predicted_...

[View in documentation](doc.py_docs.md)

### `mask_token_index`

Occurrences: 2

Context: ...ogits      >>> # retrieve index of {mask}     >>> mask_token_index = (inputs.input_ids == tokenizer.mask_token_id)[0...

[View in documentation](doc.py_docs.md)

### `method`

Occurrences: 4

Context: ...start of the docstring of a class or function (or method)."""     # We assume classes are always defined i...

[View in documentation](doc.py_docs.md)

### `min_indent`

Occurrences: 5

Context: ...pare_output_docstrings(output_type, config_class, min_indent=None, add_intro=True):     """     Prepares the r...

[View in documentation](doc.py_docs.md)

### `model_class`

Occurrences: 65

Context: ...     >>> from transformers import AutoTokenizer, {model_class}     >>> import torch      >>> tokenizer = AutoTo...

[View in documentation](doc.py_docs.md)

### `model_cls`

Occurrences: 3

Context: ...t_start_index=14,     qa_target_end_index=15,     model_cls=None,     modality=None,     expected_output=None...

[View in documentation](doc.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...ss}.from_pretrained("{checkpoint}", problem_type="multi_label_classification")      >>> inputs = tokenizer("Hello, my dog is c...

[View in documentation](doc.py_docs.md)

### `no_grad`

Occurrences: 13

Context: ...return_tensors="pt"     ... )      >>> with torch.no_grad():     ...     logits = model(**inputs).logits   ...

[View in documentation](doc.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...nal.one_hot(predicted_class_ids[None, :].clone(), num_classes=num_labels), dim=1     ... ).to(torch.float)     ...

[View in documentation](doc.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...0])     >>> # labels is a one-hot array of shape (num_frames, num_speakers)     >>> labels = (probabilities > ...

[View in documentation](doc.py_docs.md)

### `num_labels`

Occurrences: 13

Context: ...{expected_output}      >>> # To train a model on `num_labels` classes, you can pass `num_labels=num_labels` to...

[View in documentation](doc.py_docs.md)

### `num_speakers`

Occurrences: 1

Context: ...# labels is a one-hot array of shape (num_frames, num_speakers)     >>> labels = (probabilities > 0.5).long()   ...

[View in documentation](doc.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...bels = torch.sum(     ...     torch.nn.functional.one_hot(predicted_class_ids[None, :].clone(), num_classes...

[View in documentation](doc.py_docs.md)

### `output_arg_doc`

Occurrences: 1

Context: ...tput_args_doc to display properly."""     # Split output_arg_doc in blocks argument/description     indent = _get_...

[View in documentation](doc.py_docs.md)

### `output_args_doc`

Occurrences: 4

Context: ...search.groups()[0]   def _convert_output_args_doc(output_args_doc):     """Convert output_args_doc to display prope...

[View in documentation](doc.py_docs.md)

### `output_doc`

Occurrences: 2

Context: ...oc = (fn.__doc__ or "") + "".join(docstr)         output_doc = "" if output_type is None else _prepare_output_...

[View in documentation](doc.py_docs.md)

### `output_docstring`

Occurrences: 3

Context: ...of the docstring using `output_type`.     """     output_docstring = output_type.__doc__     params_docstring = None...

[View in documentation](doc.py_docs.md)

### `output_type`

Occurrences: 12

Context: ...\n".join(blocks)   def _prepare_output_docstrings(output_type, config_class, min_indent=None, add_intro=True): ...

[View in documentation](doc.py_docs.md)

### `params_docstring`

Occurrences: 7

Context: ...""     output_docstring = output_type.__doc__     params_docstring = None     if output_docstring is not None:      ...

[View in documentation](doc.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ...al size     >>> post_processed_output = processor.post_process_depth_estimation(     ...     outputs, [(image.height, image.width...

[View in documentation](doc.py_docs.md)

### `post_processed_output`

Occurrences: 2

Context: ...)      >>> # interpolate to original size     >>> post_processed_output = processor.post_process_depth_estimation(     .....

[View in documentation](doc.py_docs.md)

### `predict_answer_tokens`

Occurrences: 2

Context: ..._end_index = outputs.end_logits.argmax()      >>> predict_answer_tokens = inputs.input_ids[0, answer_start_index : answer...

[View in documentation](doc.py_docs.md)

### `predicted_class_id`

Occurrences: 2

Context: ... ...     logits = model(**inputs).logits      >>> predicted_class_id = logits.argmax().item()     >>> model.config.id2...

[View in documentation](doc.py_docs.md)

### `predicted_class_ids`

Occurrences: 4

Context: ... ...     logits = model(**inputs).logits      >>> predicted_class_ids = torch.arange(0, logits.shape[-1])[torch.sigmoid...

[View in documentation](doc.py_docs.md)

### `predicted_depth`

Occurrences: 2

Context: ... [(image.height, image.width)],     ... )     >>> predicted_depth = post_processed_output[0]["predicted_depth"]    ...

[View in documentation](doc.py_docs.md)

### `predicted_ids`

Occurrences: 2

Context: ...  ...     logits = model(**inputs).logits     >>> predicted_ids = torch.argmax(logits, dim=-1)      >>> # transcr...

[View in documentation](doc.py_docs.md)

### `predicted_label`

Occurrences: 4

Context: ...ids = torch.argmax(logits, dim=-1).item()     >>> predicted_label = model.config.id2label[predicted_class_ids]     ...

[View in documentation](doc.py_docs.md)

### `predicted_token_class_ids`

Occurrences: 3

Context: ... ...     logits = model(**inputs).logits      >>> predicted_token_class_ids = logits.argmax(-1)      >>> # Note that tokens a...

[View in documentation](doc.py_docs.md)

### `predicted_token_id`

Occurrences: 2

Context: ...k_token_id)[0].nonzero(as_tuple=True)[0]      >>> predicted_token_id = logits[0, mask_token_index].argmax(axis=-1)    ...

[View in documentation](doc.py_docs.md)

### `predicted_tokens_classes`

Occurrences: 2

Context: ...n classes might account for the same word     >>> predicted_tokens_classes = [model.config.id2label[t.item()] for t in predi...

[View in documentation](doc.py_docs.md)

### `problem_type`

Occurrences: 2

Context: ...l = {model_class}.from_pretrained("{checkpoint}", problem_type="multi_label_classification")      >>> inputs = t...

[View in documentation](doc.py_docs.md)

### `processor_class`

Occurrences: 3

Context: ... def add_code_sample_docstrings(     *docstr,     processor_class=None,     checkpoint=None,     output_type=None, ...

[View in documentation](doc.py_docs.md)

### `qa_target_end_index`

Occurrences: 4

Context: ...ndex}])     >>> target_end_index = torch.tensor([{qa_target_end_index}])      >>> outputs = model(**inputs, start_posit...

[View in documentation](doc.py_docs.md)

### `qa_target_start_index`

Occurrences: 4

Context: ...ppet"     >>> target_start_index = torch.tensor([{qa_target_start_index}])     >>> target_end_index = torch.tensor([{qa_t...

[View in documentation](doc.py_docs.md)

### `real_checkpoint`

Occurrences: 5

Context: ...y big. To get proper results, you should use     {real_checkpoint} instead of {fake_checkpoint}. If you get out-of-...

[View in documentation](doc.py_docs.md)

### `replace_return_docstrings`

Occurrences: 1

Context: ...  return fn      return docstring_decorator   def replace_return_docstrings(output_type=None, config_class=None):     def doc...

[View in documentation](doc.py_docs.md)

### `requests`

Occurrences: 5

Context: ...thon     >>> from PIL import Image     >>> import requests     >>> from transformers import AutoProcessor, {...

[View in documentation](doc.py_docs.md)

### `return_dict`

Occurrences: 3

Context: ...`] or a tuple of         `torch.FloatTensor` (if `return_dict=False` is passed or when `config.return_dict=Fals...

[View in documentation](doc.py_docs.md)

### `return_tensors`

Occurrences: 22

Context: ...in Paris and New York", add_special_tokens=False, return_tensors="pt"     ... )      >>> with torch.no_grad():    ...

[View in documentation](doc.py_docs.md)

### `sample_docstrings`

Occurrences: 15

Context: ...)[0] if model_cls is None else model_cls          sample_docstrings = PT_SAMPLE_DOCSTRINGS          # putting all kwa...

[View in documentation](doc.py_docs.md)

### `sampling_rate`

Occurrences: 20

Context: ...on")     >>> dataset = dataset.sort("id")     >>> sampling_rate = dataset.features["audio"].sampling_rate      >>...

[View in documentation](doc.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...]     >>> tokenizer.decode(predict_answer_tokens, skip_special_tokens=True)     {expected_output}      >>> # target is ...

[View in documentation](doc.py_docs.md)

### `speaker_embeddings`

Occurrences: 2

Context: ... >>> speech = model.generate(inputs["input_ids"], speaker_embeddings=speaker_embeddings, vocoder=vocoder)     ``` """ ...

[View in documentation](doc.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...l(**inputs)      >>> answer_start_index = outputs.start_logits.argmax()     >>> answer_end_index = outputs.end_l...

[View in documentation](doc.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...t_end_index}])      >>> outputs = model(**inputs, start_positions=target_start_index, end_positions=target_end_inde...

[View in documentation](doc.py_docs.md)

### `target_end_index`

Occurrences: 2

Context: ...= torch.tensor([{qa_target_start_index}])     >>> target_end_index = torch.tensor([{qa_target_end_index}])      >>> ...

[View in documentation](doc.py_docs.md)

### `target_label`

Occurrences: 3

Context: ...l     {expected_output}      >>> # compute loss - target_label is e.g. "down"     >>> target_label = model.confi...

[View in documentation](doc.py_docs.md)

### `target_start_index`

Occurrences: 2

Context: ...utput}      >>> # target is "nice puppet"     >>> target_start_index = torch.tensor([{qa_target_start_index}])     >>>...

[View in documentation](doc.py_docs.md)

### `textwrap`

Occurrences: 5

Context: ... import functools import inspect import re import textwrap import types from collections import OrderedDict ...

[View in documentation](doc.py_docs.md)

### `to_add`

Occurrences: 2

Context: ...lines         if indent < min_indent:             to_add = " " * (min_indent - indent)             lines =...

[View in documentation](doc.py_docs.md)

### `torch`

Occurrences: 49

Context: ...Returns:         [`{full_output_type}`] or `tuple(torch.FloatTensor)`: A [`{full_output_type}`] or a tupl...

[View in documentation](doc.py_docs.md)

### `transformers`

Occurrences: 20

Context: ...E = r"""     Example:      ```python     >>> from transformers import AutoTokenizer, {model_class}     >>> impor...

[View in documentation](doc.py_docs.md)

### `types`

Occurrences: 2

Context: ...s import inspect import re import textwrap import types from collections import OrderedDict   def get_doc...

[View in documentation](doc.py_docs.md)

### `update_wrapper`

Occurrences: 1

Context: ...aults__, closure=f.__closure__)     g = functools.update_wrapper(g, f)     g.__kwdefaults__ = f.__kwdefaults__    ...

[View in documentation](doc.py_docs.md)

