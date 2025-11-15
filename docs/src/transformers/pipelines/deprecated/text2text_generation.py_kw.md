# Keywords: text2text_generation.py

**File**: `src/transformers/pipelines/deprecated/text2text_generation.py`
**Keywords extracted**: 85

---

## Keyword Index

### `GenerationConfig`

Occurrences: 2

Context: ...from typing import Any  from ...generation import GenerationConfig from ...tokenization_utils import TruncationStrat...

[View in documentation](text2text_generation.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...n_classes/text_generation#transformers.generation.GenerationMixin.generate)      Usage:      ```python     text2tex...

[View in documentation](text2text_generation.py_docs.md)

### `ImageTextToTextPipeline`

Occurrences: 3

Context: ...e "                 "`TextGenerationPipeline` or `ImageTextToTextPipeline`."             )         super().__init__(*args, ...

[View in documentation](text2text_generation.py_docs.md)

### `MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING_NAMES`

Occurrences: 2

Context: ...e():     from ...models.auto.modeling_auto import MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING_NAMES  logger = logging.get_logger(__name__)   class Re...

[View in documentation](text2text_generation.py_docs.md)

### `Pipeline`

Occurrences: 3

Context: ...s, is_torch_available, logging from ..base import Pipeline, build_pipeline_init_args   if is_torch_available...

[View in documentation](text2text_generation.py_docs.md)

### `ReturnType`

Occurrences: 6

Context: ...ES  logger = logging.get_logger(__name__)   class ReturnType(enum.Enum):     TENSORS = 0     TEXT = 1   @add_e...

[View in documentation](text2text_generation.py_docs.md)

### `SummarizationPipeline`

Occurrences: 2

Context: ...ild_pipeline_init_args(has_tokenizer=True)) class SummarizationPipeline(Text2TextGenerationPipeline):     """     Summari...

[View in documentation](text2text_generation.py_docs.md)

### `Text2TextGenerationPipeline`

Occurrences: 5

Context: ...ild_pipeline_init_args(has_tokenizer=True)) class Text2TextGenerationPipeline(Pipeline):     """     Pipeline for text to text ...

[View in documentation](text2text_generation.py_docs.md)

### `TextGenerationPipeline`

Occurrences: 3

Context: ...ls with causal pipelines like "                 "`TextGenerationPipeline` or `ImageTextToTextPipeline`."             )    ...

[View in documentation](text2text_generation.py_docs.md)

### `TranslationPipeline`

Occurrences: 2

Context: ...ild_pipeline_init_args(has_tokenizer=True)) class TranslationPipeline(Text2TextGenerationPipeline):     """     Transla...

[View in documentation](text2text_generation.py_docs.md)

### `TruncationStrategy`

Occurrences: 6

Context: ...enerationConfig from ...tokenization_utils import TruncationStrategy from ...utils import add_end_docstrings, is_torch...

[View in documentation](text2text_generation.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...  padding = False         else:             raise TypeError(                 f" `args[0]`: {args[0]} have the...

[View in documentation](text2text_generation.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...nizer.pad_token_id is None:                 raise ValueError("Please make sure that the tokenizer has a pad_to...

[View in documentation](text2text_generation.py_docs.md)

### `__call__`

Occurrences: 6

Context: ...["token_type_ids"]         return inputs      def __call__(self, *args: str | list[str], **kwargs: Any) -> l...

[View in documentation](text2text_generation.py_docs.md)

### `__init__`

Occurrences: 6

Context: ... pipeline.     return_name = "generated"      def __init__(self, *args, **kwargs):         if self.return_na...

[View in documentation](text2text_generation.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...ncation, **kwargs)         return inputs      def _forward(self, model_inputs, **generate_kwargs):         i...

[View in documentation](text2text_generation.py_docs.md)

### `_parse_and_tokenize`

Occurrences: 3

Context: ...e model.         """         return True      def _parse_and_tokenize(self, *args, truncation):         prefix = self.p...

[View in documentation](text2text_generation.py_docs.md)

### `_sanitize_parameters`

Occurrences: 3

Context: ..._FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING_NAMES)      def _sanitize_parameters(         self,         return_tensors=None,      ...

[View in documentation](text2text_generation.py_docs.md)

### `add_end_docstrings`

Occurrences: 4

Context: ...ls import TruncationStrategy from ...utils import add_end_docstrings, is_torch_available, logging from ..base import P...

[View in documentation](text2text_generation.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...quence_ids = self.tokenizer.encode(stop_sequence, add_special_tokens=False)             if len(stop_sequence_ids) > 1:...

[View in documentation](text2text_generation.py_docs.md)

### `assistant_model`

Occurrences: 3

Context: ...oken_id"] = stop_sequence_ids[0]          if self.assistant_model is not None:             forward_params["assistan...

[View in documentation](text2text_generation.py_docs.md)

### `assistant_tokenizer`

Occurrences: 3

Context: ...nt_model"] = self.assistant_model         if self.assistant_tokenizer is not None:             forward_params["tokenize...

[View in documentation](text2text_generation.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 4

Context: ...h_available, logging from ..base import Pipeline, build_pipeline_init_args   if is_torch_available():     from ...models.aut...

[View in documentation](text2text_generation.py_docs.md)

### `check_inputs`

Occurrences: 4

Context: ...rams, forward_params, postprocess_params      def check_inputs(self, input_length: int, min_length: int, max_new...

[View in documentation](text2text_generation.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...  super().__init__(*args, **kwargs)          self.check_model_type(MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING_NAMES)    ...

[View in documentation](text2text_generation.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 10

Context: ...turn_text=None,         return_type=None,         clean_up_tokenization_spaces=None,         truncation=None,         stop_seque...

[View in documentation](text2text_generation.py_docs.md)

### `en_fr_translator`

Occurrences: 2

Context: ...    - num_beams: 4      Usage:      ```python     en_fr_translator = pipeline("translation_en_to_fr")     en_fr_tran...

[View in documentation](text2text_generation.py_docs.md)

### `enum`

Occurrences: 2

Context: ...import enum import warnings from typing import Any  from ...g...

[View in documentation](text2text_generation.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...."                 )             generate_kwargs["eos_token_id"] = stop_sequence_ids[0]          if self.assista...

[View in documentation](text2text_generation.py_docs.md)

### `forward_params`

Occurrences: 7

Context: ...rocess_params["truncation"] = truncation          forward_params = generate_kwargs          postprocess_params = {...

[View in documentation](text2text_generation.py_docs.md)

### `generate_kwargs`

Occurrences: 14

Context: ...ation=None,         stop_sequence=None,         **generate_kwargs,     ):         preprocess_params = {}         if...

[View in documentation](text2text_generation.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...t of HF-Transformers and Google"     ... )     [{'generated_text': 'question: Who created the RuPERTa-base?'}]    ...

[View in documentation](text2text_generation.py_docs.md)

### `generated_token_ids`

Occurrences: 1

Context: ...ext=True`) -- The generated text.             - **generated_token_ids** (`torch.Tensor`, present when `return_tensors=T...

[View in documentation](text2text_generation.py_docs.md)

### `generation_config`

Occurrences: 9

Context: ...ation parameters in its configuration files     (`generation_config.json`), the following default values will be used...

[View in documentation](text2text_generation.py_docs.md)

### `generation_strategies`

Occurrences: 1

Context: ...ion parameters in [Text generation strategies](../generation_strategies) and [Text     generation](text_generation).     ...

[View in documentation](text2text_generation.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._TO_SEQ_CAUSAL_LM_MAPPING_NAMES  logger = logging.get_logger(__name__)   class ReturnType(enum.Enum):     TENS...

[View in documentation](text2text_generation.py_docs.md)

### `has_tokenizer`

Occurrences: 3

Context: ... 1   @add_end_docstrings(build_pipeline_init_args(has_tokenizer=True)) class Text2TextGenerationPipeline(Pipeline...

[View in documentation](text2text_generation.py_docs.md)

### `in_b`

Occurrences: 3

Context: ...d(self, model_inputs, **generate_kwargs):         in_b, input_length = model_inputs["input_ids"].shape  ...

[View in documentation](text2text_generation.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...args):         in_b, input_length = model_inputs["input_ids"].shape         # User-defined `generation_config...

[View in documentation](text2text_generation.py_docs.md)

### `input_length`

Occurrences: 9

Context: ...s, postprocess_params      def check_inputs(self, input_length: int, min_length: int, max_new_tokens: int):     ...

[View in documentation](text2text_generation.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...Strategy from ...utils import add_end_docstrings, is_torch_available, logging from ..base import Pipeline, build_pipel...

[View in documentation](text2text_generation.py_docs.md)

### `main_classes`

Occurrences: 3

Context: ...tion](https://huggingface.co/docs/transformers/en/main_classes/text_generation#transformers.generation.Generatio...

[View in documentation](text2text_generation.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...cate the input to fit the model's                 max_length instead of throwing an error down the line.      ...

[View in documentation](text2text_generation.py_docs.md)

### `max_new_tokens`

Occurrences: 20

Context: ... the following default values will be used:     - max_new_tokens: 256     - num_beams: 4      Example:      ```pyt...

[View in documentation](text2text_generation.py_docs.md)

### `min_length`

Occurrences: 11

Context: ...ms      def check_inputs(self, input_length: int, min_length: int, max_new_tokens: int):         """         C...

[View in documentation](text2text_generation.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...gs)         return inputs      def _forward(self, model_inputs, **generate_kwargs):         in_b, input_length =...

[View in documentation](text2text_generation.py_docs.md)

### `model_outputs`

Occurrences: 2

Context: ...tput_ids": output_ids}      def postprocess(self, model_outputs, return_type=ReturnType.TEXT, clean_up_tokenizati...

[View in documentation](text2text_generation.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ... if is_torch_available():     from ...models.auto.modeling_auto import MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_MAPPING_NAM...

[View in documentation](text2text_generation.py_docs.md)

### `num_beams`

Occurrences: 4

Context: ...ues will be used:     - max_new_tokens: 256     - num_beams: 4      Example:      ```python     >>> from tran...

[View in documentation](text2text_generation.py_docs.md)

### `out_b`

Occurrences: 2

Context: ...nerate(**model_inputs, **generate_kwargs)         out_b = output_ids.shape[0]         output_ids = output...

[View in documentation](text2text_generation.py_docs.md)

### `output_ids`

Occurrences: 11

Context: ...input_length, min_length, max_new_tokens)         output_ids = self.model.generate(**model_inputs, **generate_...

[View in documentation](text2text_generation.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...nce(args[0], list):             if self.tokenizer.pad_token_id is None:                 raise ValueError("Please...

[View in documentation](text2text_generation.py_docs.md)

### `pipeline`

Occurrences: 22

Context: ...:      ```python     >>> from transformers import pipeline      >>> generator = pipeline(model="mrm8488/t5-b...

[View in documentation](text2text_generation.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial). You can pass text     generation parameters to ...

[View in documentation](text2text_generation.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...       return {"output_ids": output_ids}      def postprocess(self, model_outputs, return_type=ReturnType.TEXT,...

[View in documentation](text2text_generation.py_docs.md)

### `postprocess_params`

Occurrences: 6

Context: ...        forward_params = generate_kwargs          postprocess_params = {}         if return_tensors is not None and re...

[View in documentation](text2text_generation.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...for res in result]         return result      def preprocess(self, inputs, truncation=TruncationStrategy.DO_NO...

[View in documentation](text2text_generation.py_docs.md)

### `preprocess_params`

Occurrences: 9

Context: ...e=None,         **generate_kwargs,     ):         preprocess_params = {}         if truncation is not None:          ...

[View in documentation](text2text_generation.py_docs.md)

### `return_name`

Occurrences: 6

Context: ...    # Used in the return key of the pipeline.     return_name = "generated"      def __init__(self, *args, **kw...

[View in documentation](text2text_generation.py_docs.md)

### `return_tensors`

Occurrences: 11

Context: ...  def _sanitize_parameters(         self,         return_tensors=None,         return_text=None,         return_ty...

[View in documentation](text2text_generation.py_docs.md)

### `return_text`

Occurrences: 7

Context: ...       self,         return_tensors=None,         return_text=None,         return_type=None,         clean_up_...

[View in documentation](text2text_generation.py_docs.md)

### `return_type`

Occurrences: 9

Context: ...n_tensors=None,         return_text=None,         return_type=None,         clean_up_tokenization_spaces=None, ...

[View in documentation](text2text_generation.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...              output_ids,                         skip_special_tokens=True,                         clean_up_tokenizati...

[View in documentation](text2text_generation.py_docs.md)

### `src_lang`

Occurrences: 10

Context: ...s, truncation=TruncationStrategy.DO_NOT_TRUNCATE, src_lang=None, tgt_lang=None):         if getattr(self.tok...

[View in documentation](text2text_generation.py_docs.md)

### `stop_sequence`

Occurrences: 3

Context: ...ion_spaces=None,         truncation=None,         stop_sequence=None,         **generate_kwargs,     ):         p...

[View in documentation](text2text_generation.py_docs.md)

### `stop_sequence_ids`

Occurrences: 3

Context: ...        if stop_sequence is not None:             stop_sequence_ids = self.tokenizer.encode(stop_sequence, add_specia...

[View in documentation](text2text_generation.py_docs.md)

### `summary_text`

Occurrences: 1

Context: ...tionary with the following keys:              - **summary_text** (`str`, present when `return_text=True`) -- The...

[View in documentation](text2text_generation.py_docs.md)

### `summary_token_ids`

Occurrences: 1

Context: ...mmary of the corresponding input.             - **summary_token_ids** (`torch.Tensor`, present when `return_tensors=T...

[View in documentation](text2text_generation.py_docs.md)

### `text_generation`

Occurrences: 7

Context: .../generation_strategies) and [Text     generation](text_generation).      This Text2TextGenerationPipeline pipeline ...

[View in documentation](text2text_generation.py_docs.md)

### `tgt_lang`

Occurrences: 10

Context: ...runcationStrategy.DO_NOT_TRUNCATE, src_lang=None, tgt_lang=None):         if getattr(self.tokenizer, "_build...

[View in documentation](text2text_generation.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...ers but is an invalid generate kwargs         if "token_type_ids" in inputs:             del inputs["token_type_id...

[View in documentation](text2text_generation.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...rom ...generation import GenerationConfig from ...tokenization_utils import TruncationStrategy from ...utils import ad...

[View in documentation](text2text_generation.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...eams: 4      Example:      ```python     >>> from transformers import pipeline      >>> generator = pipeline(mod...

[View in documentation](text2text_generation.py_docs.md)

### `translation_en_to_fr`

Occurrences: 1

Context: ...:      ```python     en_fr_translator = pipeline("translation_en_to_fr")     en_fr_translator("How old are you?")     ``...

[View in documentation](text2text_generation.py_docs.md)

### `translation_text`

Occurrences: 1

Context: ...tionary with the following keys:              - **translation_text** (`str`, present when `return_text=True`) -- The...

[View in documentation](text2text_generation.py_docs.md)

### `translation_token_ids`

Occurrences: 1

Context: ...n_text=True`) -- The translation.             - **translation_token_ids** (`torch.Tensor`, present when `return_tensors=T...

[View in documentation](text2text_generation.py_docs.md)

### `translation_xx_to_yy`

Occurrences: 1

Context: ...line`] using the following task identifier:     `"translation_xx_to_yy"`.      The models that this pipeline can use are...

[View in documentation](text2text_generation.py_docs.md)

### `typing`

Occurrences: 1

Context: ...import enum import warnings from typing import Any  from ...generation import GenerationC...

[View in documentation](text2text_generation.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...marization/translation instead             logger.warning_once(                 "The `Text2TextGenerationPipelin...

[View in documentation](text2text_generation.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...import enum import warnings from typing import Any  from ...generation import...

[View in documentation](text2text_generation.py_docs.md)

