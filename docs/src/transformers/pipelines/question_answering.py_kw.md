# Keywords: question_answering.py

**File**: `src/transformers/pipelines/question_answering.py`
**Keywords extracted**: 158

---

## Keyword Index

### `ArgumentHandler`

Occurrences: 2

Context: ...torch_available,     logging, ) from .base import ArgumentHandler, ChunkPipeline, build_pipeline_init_args   logger...

[View in documentation](question_answering.py_docs.md)

### `ChunkPipeline`

Occurrences: 2

Context: ...    logging, ) from .base import ArgumentHandler, ChunkPipeline, build_pipeline_init_args   logger = logging.get_...

[View in documentation](question_answering.py_docs.md)

### `Dataset`

Occurrences: 3

Context: ...    import torch     from torch.utils.data import Dataset      from ..models.auto.modeling_auto import MODE...

[View in documentation](question_answering.py_docs.md)

### `FutureWarning`

Occurrences: 3

Context: ...ext` keyword arguments instead.",                 FutureWarning,             )             inputs = kwargs["X"]  ...

[View in documentation](question_answering.py_docs.md)

### `GeneratorType`

Occurrences: 2

Context: ... a valid example         generator_types = (types.GeneratorType, Dataset) if Dataset is not None else (types.Gene...

[View in documentation](question_answering.py_docs.md)

### `Iterable`

Occurrences: 2

Context: ...types import warnings from collections.abc import Iterable from typing import TYPE_CHECKING  import numpy as...

[View in documentation](question_answering.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...      if k not in item:                     raise KeyError("You need to provide a dictionary with keys {ques...

[View in documentation](question_answering.py_docs.md)

### `MODEL_FOR_QUESTION_ANSWERING_MAPPING_NAMES`

Occurrences: 2

Context: ...aset      from ..models.auto.modeling_auto import MODEL_FOR_QUESTION_ANSWERING_MAPPING_NAMES   def decode_spans(     start: np.ndarray, end: n...

[View in documentation](question_answering.py_docs.md)

### `ModelCard`

Occurrences: 2

Context: ...vert_examples_to_features from ..modelcard import ModelCard from ..tokenization_utils import PreTrainedTokeni...

[View in documentation](question_answering.py_docs.md)

### `ModelForQuestionAnswering`

Occurrences: 3

Context: ...y ) -> tuple:     """     Take the output of any `ModelForQuestionAnswering` and will generate probabilities for each span to...

[View in documentation](question_answering.py_docs.md)

### `PaddingStrategy`

Occurrences: 2

Context: ...ort PreTrainedTokenizer from ..utils import (     PaddingStrategy,     add_end_docstrings,     is_tokenizers_availa...

[View in documentation](question_answering.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...f TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel      if is_tokenizers_available():         import...

[View in documentation](question_answering.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...import ModelCard from ..tokenization_utils import PreTrainedTokenizer from ..utils import (     PaddingStrategy,     ad...

[View in documentation](question_answering.py_docs.md)

### `QuestionAnsweringArgumentHandler`

Occurrences: 3

Context: ...turn starts, ends, scores, min_null_score   class QuestionAnsweringArgumentHandler(ArgumentHandler):     """     QuestionAnsweringPi...

[View in documentation](question_answering.py_docs.md)

### `QuestionAnsweringPipeline`

Occurrences: 4

Context: ...ringArgumentHandler(ArgumentHandler):     """     QuestionAnsweringPipeline requires the user to provide multiple arguments (...

[View in documentation](question_answering.py_docs.md)

### `SquadExample`

Occurrences: 16

Context: ..._CHECKING  import numpy as np  from ..data import SquadExample, SquadFeatures, squad_convert_examples_to_feature...

[View in documentation](question_answering.py_docs.md)

### `SquadFeatures`

Occurrences: 3

Context: ...ort numpy as np  from ..data import SquadExample, SquadFeatures, squad_convert_examples_to_features from ..modelc...

[View in documentation](question_answering.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...ollections.abc import Iterable from typing import TYPE_CHECKING  import numpy as np  from ..data import SquadExam...

[View in documentation](question_answering.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...topk parameter is deprecated, use top_k instead", UserWarning)             top_k = topk         if top_k is not...

[View in documentation](question_answering.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...  elif item[k] is None:                     raise ValueError(f"`{k}` cannot be None")                 elif isi...

[View in documentation](question_answering.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...eds to be of type (SquadExample, dict)")      def __call__(self, *args, **kwargs):         # Detect where th...

[View in documentation](question_answering.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...xt"     handle_impossible_answer = False      def __init__(         self,         model: "PreTrainedModel", ...

[View in documentation](question_answering.py_docs.md)

### `_forward`

Occurrences: 1

Context: ..."is_last": is_last, **fw_args, **others}      def _forward(self, inputs):         example = inputs["example"...

[View in documentation](question_answering.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...ne, question, context, None, None, None)      def _sanitize_parameters(         self,         padding=None,         topk...

[View in documentation](question_answering.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...er from ..utils import (     PaddingStrategy,     add_end_docstrings,     is_tokenizers_available,     is_torch_availa...

[View in documentation](question_answering.py_docs.md)

### `align_to_words`

Occurrences: 10

Context: ...e,         handle_impossible_answer=None,         align_to_words=None,         **kwargs,     ):         # Set defa...

[View in documentation](question_answering.py_docs.md)

### `args_parser`

Occurrences: 1

Context: ...ax_seq_len=None):         # XXX: This is special, args_parser will not handle anything generator or dataset lik...

[View in documentation](question_answering.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...     end: np.ndarray,     p_mask: np.ndarray,     attention_mask: np.ndarray,     min_null_score=1000000,     top_...

[View in documentation](question_answering.py_docs.md)

### `attention_mask_span_idx`

Occurrences: 2

Context: ...ded_inputs["input_ids"][span_idx]                 attention_mask_span_idx = (                     encoded_inputs["attention...

[View in documentation](question_answering.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...from .base import ArgumentHandler, ChunkPipeline, build_pipeline_init_args   logger = logging.get_logger(__name__)  if TYPE_...

[View in documentation](question_answering.py_docs.md)

### `char_end_idx`

Occurrences: 3

Context: ...  words = []         token_idx = char_start_idx = char_end_idx = chars_idx = 0          for word in text.split("...

[View in documentation](question_answering.py_docs.md)

### `char_start_idx`

Occurrences: 3

Context: ...       """         words = []         token_idx = char_start_idx = char_end_idx = chars_idx = 0          for word ...

[View in documentation](question_answering.py_docs.md)

### `char_to_word`

Occurrences: 3

Context: ...   if not self.tokenizer.is_fast:                 char_to_word = np.array(example.char_to_word_offset)          ...

[View in documentation](question_answering.py_docs.md)

### `char_to_word_offset`

Occurrences: 1

Context: ...:                 char_to_word = np.array(example.char_to_word_offset)                  # Convert the answer (tokens) b...

[View in documentation](question_answering.py_docs.md)

### `chars_idx`

Occurrences: 4

Context: ...      token_idx = char_start_idx = char_end_idx = chars_idx = 0          for word in text.split(" "):        ...

[View in documentation](question_answering.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...= QuestionAnsweringArgumentHandler()         self.check_model_type(MODEL_FOR_QUESTION_ANSWERING_MAPPING_NAMES)      ...

[View in documentation](question_answering.py_docs.md)

### `cls_index`

Occurrences: 3

Context: ...okenizer.cls_token_id)[0]                     for cls_index in cls_indices:                         p_mask[sp...

[View in documentation](question_answering.py_docs.md)

### `cls_indices`

Occurrences: 2

Context: ...zer.cls_token_id is not None:                     cls_indices = np.nonzero(np.array(input_ids_span_idx) == self...

[View in documentation](question_answering.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...None                 )                 # keep the cls_token unmasked (some models use it to indicate unanswer...

[View in documentation](question_answering.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...able questions)                 if self.tokenizer.cls_token_id is not None:                     cls_indices = np...

[View in documentation](question_answering.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...import inspect import types import warnings from collections.abc import Iterable from typing import TYPE_CHECKING ...

[View in documentation](question_answering.py_docs.md)

### `context_text`

Occurrences: 4

Context: ...mple.question_text if question_first else example.context_text,                 text_pair=example.context_text i...

[View in documentation](question_answering.py_docs.md)

### `create_sample`

Occurrences: 2

Context: ...y")              return QuestionAnsweringPipeline.create_sample(**item)         raise ValueError(f"{item} argumen...

[View in documentation](question_answering.py_docs.md)

### `decode_spans`

Occurrences: 3

Context: ... MODEL_FOR_QUESTION_ANSWERING_MAPPING_NAMES   def decode_spans(     start: np.ndarray, end: np.ndarray, topk: in...

[View in documentation](question_answering.py_docs.md)

### `default_input_names`

Occurrences: 1

Context: ...o/models?filter=question-answering).     """      default_input_names = "question,context"     handle_impossible_answer...

[View in documentation](question_answering.py_docs.md)

### `desired_spans`

Occurrences: 3

Context: ...unravel_index(idx_sort, candidates.shape)[1:]     desired_spans = np.isin(starts, undesired_tokens.nonzero()) & n...

[View in documentation](question_answering.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...args)      def preprocess(self, example, padding="do_not_pad", doc_stride=None, max_question_len=64, max_seq_l...

[View in documentation](question_answering.py_docs.md)

### `doc_stride`

Occurrences: 15

Context: ...e,         topk=None,         top_k=None,         doc_stride=None,         max_answer_len=None,         max_se...

[View in documentation](question_answering.py_docs.md)

### `doc_tokens`

Occurrences: 1

Context: ...                       "answer": " ".join(example.doc_tokens[token_to_orig_map[s] : token_to_orig_map[e] + 1])...

[View in documentation](question_answering.py_docs.md)

### `encoded_inputs`

Occurrences: 9

Context: ...lf.tokenizer.padding_side == "right"              encoded_inputs = self.tokenizer(                 text=example.qu...

[View in documentation](question_answering.py_docs.md)

### `end_index`

Occurrences: 8

Context: ... e = e - offset                      start_index, end_index = self.get_indices(enc, s, e, sequence_index, ali...

[View in documentation](question_answering.py_docs.md)

### `end_logits`

Occurrences: 1

Context: ... {"start": output["start_logits"], "end": output["end_logits"], "example": example, **inputs}         else:   ...

[View in documentation](question_answering.py_docs.md)

### `end_position`

Occurrences: 1

Context: ...        start_position=0,                         end_position=0,                         is_impossible=False,  ...

[View in documentation](question_answering.py_docs.md)

### `end_word`

Occurrences: 2

Context: ...start_word = enc.token_to_word(s)                 end_word = enc.token_to_word(e)                 start_inde...

[View in documentation](question_answering.py_docs.md)

### `example_index`

Occurrences: 1

Context: ...    token_to_orig_map={},                         example_index=0,                         unique_id=0,          ...

[View in documentation](question_answering.py_docs.md)

### `expand_dims`

Occurrences: 2

Context: ...d) to be the real answer     outer = np.matmul(np.expand_dims(start, -1), np.expand_dims(end, 1))      # Remove...

[View in documentation](question_answering.py_docs.md)

### `fw_args`

Occurrences: 3

Context: ...or i, feature in enumerate(features):             fw_args = {}             others = {}             model_in...

[View in documentation](question_answering.py_docs.md)

### `generator_types`

Occurrences: 2

Context: ...tor we need to trust it's a valid example         generator_types = (types.GeneratorType, Dataset) if Dataset is no...

[View in documentation](question_answering.py_docs.md)

### `get_answer`

Occurrences: 2

Context: ...ndex:end_index]                     answer = self.get_answer(answers, target_answer)                      if a...

[View in documentation](question_answering.py_docs.md)

### `get_indices`

Occurrences: 2

Context: ...                    start_index, end_index = self.get_indices(enc, s, e, sequence_index, align_to_words)       ...

[View in documentation](question_answering.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...line, build_pipeline_init_args   logger = logging.get_logger(__name__)  if TYPE_CHECKING:     from ..modeling_...

[View in documentation](question_answering.py_docs.md)

### `handle_impossible_answer`

Occurrences: 12

Context: ...ray,     min_null_score=1000000,     top_k=1,     handle_impossible_answer=False,     max_answer_len=15, ):     """     Take...

[View in documentation](question_answering.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ...ts   @add_end_docstrings(build_pipeline_init_args(has_tokenizer=True)) class QuestionAnsweringPipeline(ChunkPipel...

[View in documentation](question_answering.py_docs.md)

### `idx_sort`

Occurrences: 4

Context: ... = candidates.flatten()     if topk == 1:         idx_sort = [np.argmax(scores_flat)]     elif len(scores_fl...

[View in documentation](question_answering.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...kens.             num_spans = len(encoded_inputs["input_ids"])              # p_mask: mask with 1 for token t...

[View in documentation](question_answering.py_docs.md)

### `input_ids_span_idx`

Occurrences: 3

Context: ...for span_idx in range(num_spans):                 input_ids_span_idx = encoded_inputs["input_ids"][span_idx]          ...

[View in documentation](question_answering.py_docs.md)

### `inspect`

Occurrences: 2

Context: ...import inspect import types import warnings from collections.abc...

[View in documentation](question_answering.py_docs.md)

### `is_fast`

Occurrences: 2

Context: ... ({max_seq_len})")          if not self.tokenizer.is_fast:             features = squad_convert_examples_to...

[View in documentation](question_answering.py_docs.md)

### `is_impossible`

Occurrences: 1

Context: ...          end_position=0,                         is_impossible=False,                         qas_id=None,      ...

[View in documentation](question_answering.py_docs.md)

### `is_last`

Occurrences: 3

Context: ...e:                     others[k] = v              is_last = i == len(features) - 1             yield {"exam...

[View in documentation](question_answering.py_docs.md)

### `is_tokenizers_available`

Occurrences: 2

Context: ...     PaddingStrategy,     add_end_docstrings,     is_tokenizers_available,     is_torch_available,     logging, ) from .bas...

[View in documentation](question_answering.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..._end_docstrings,     is_tokenizers_available,     is_torch_available,     logging, ) from .base import ArgumentHandler...

[View in documentation](question_answering.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...ategy=PaddingStrategy.MAX_LENGTH,                 is_training=False,                 tqdm_enabled=False,       ...

[View in documentation](question_answering.py_docs.md)

### `max_answer_len`

Occurrences: 18

Context: ...   start: np.ndarray, end: np.ndarray, topk: int, max_answer_len: int, undesired_tokens: np.ndarray ) -> tuple:   ...

[View in documentation](question_answering.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...question_first else "only_first",                 max_length=max_seq_len,                 stride=doc_stride,  ...

[View in documentation](question_answering.py_docs.md)

### `max_query_length`

Occurrences: 1

Context: ...           doc_stride=doc_stride,                 max_query_length=max_question_len,                 padding_strateg...

[View in documentation](question_answering.py_docs.md)

### `max_question_len`

Occurrences: 7

Context: ...nswer_len=None,         max_seq_len=None,         max_question_len=None,         handle_impossible_answer=None,     ...

[View in documentation](question_answering.py_docs.md)

### `max_seq_len`

Occurrences: 14

Context: ...stride=None,         max_answer_len=None,         max_seq_len=None,         max_question_len=None,         hand...

[View in documentation](question_answering.py_docs.md)

### `max_seq_length`

Occurrences: 1

Context: ...        tokenizer=self.tokenizer,                 max_seq_length=max_seq_len,                 doc_stride=doc_strid...

[View in documentation](question_answering.py_docs.md)

### `min_null_score`

Occurrences: 9

Context: ...: np.ndarray,     attention_mask: np.ndarray,     min_null_score=1000000,     top_k=1,     handle_impossible_answe...

[View in documentation](question_answering.py_docs.md)

### `model_forward`

Occurrences: 2

Context: ...e `use_cache=True` even if it's supported         model_forward = self.model.forward         if "use_cache" in in...

[View in documentation](question_answering.py_docs.md)

### `model_input_names`

Occurrences: 4

Context: ... fw_args = {}             others = {}             model_input_names = self.tokenizer.model_input_names + ["p_mask", "...

[View in documentation](question_answering.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...uts):         example = inputs["example"]         model_inputs = {k: inputs[k] for k in self.tokenizer.model_inp...

[View in documentation](question_answering.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...one:             max_seq_len = min(self.tokenizer.model_max_length, 384)         if doc_stride is None:             ...

[View in documentation](question_answering.py_docs.md)

### `model_outputs`

Occurrences: 2

Context: ...puts}      def postprocess(         self,         model_outputs,         top_k=1,         handle_impossible_answe...

[View in documentation](question_answering.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...utils.data import Dataset      from ..models.auto.modeling_auto import MODEL_FOR_QUESTION_ANSWERING_MAPPING_NAMES...

[View in documentation](question_answering.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...et_logger(__name__)  if TYPE_CHECKING:     from ..modeling_utils import PreTrainedModel      if is_tokenizers_avai...

[View in documentation](question_answering.py_docs.md)

### `normalize`

Occurrences: 2

Context: ...actor = False     _load_tokenizer = True      def normalize(self, item):         if isinstance(item, SquadExa...

[View in documentation](question_answering.py_docs.md)

### `num_span`

Occurrences: 1

Context: ... use "overflow_to_sample_mapping".             # "num_span" is the number of output samples generated from t...

[View in documentation](question_answering.py_docs.md)

### `num_spans`

Occurrences: 3

Context: ...enerated from the overflowing tokens.             num_spans = len(encoded_inputs["input_ids"])              #...

[View in documentation](question_answering.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...Iterable from typing import TYPE_CHECKING  import numpy as np  from ..data import SquadExample, SquadFeat...

[View in documentation](question_answering.py_docs.md)

### `only_first`

Occurrences: 1

Context: ... truncation="only_second" if question_first else "only_first",                 max_length=max_seq_len,        ...

[View in documentation](question_answering.py_docs.md)

### `only_second`

Occurrences: 1

Context: ...     padding=padding,                 truncation="only_second" if question_first else "only_first",            ...

[View in documentation](question_answering.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 2

Context: ... inputs is given, a special output             # "overflow_to_sample_mapping" indicate which member of the encoded batch belon...

[View in documentation](question_answering.py_docs.md)

### `p_mask`

Occurrences: 12

Context: ...(     start: np.ndarray,     end: np.ndarray,     p_mask: np.ndarray,     attention_mask: np.ndarray,     ...

[View in documentation](question_answering.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...  offset = (output["input_ids"] == self.tokenizer.pad_token_id).numpy().sum()                 else:             ...

[View in documentation](question_answering.py_docs.md)

### `padding_side`

Occurrences: 3

Context: ...rting             question_first = self.tokenizer.padding_side == "right"              encoded_inputs = self.tok...

[View in documentation](question_answering.py_docs.md)

### `padding_strategy`

Occurrences: 1

Context: ...ax_query_length=max_question_len,                 padding_strategy=PaddingStrategy.MAX_LENGTH,                 is_tr...

[View in documentation](question_answering.py_docs.md)

### `paragraph_len`

Occurrences: 1

Context: ...             unique_id=0,                         paragraph_len=0,                         token_is_max_context=0...

[View in documentation](question_answering.py_docs.md)

### `pipeline`

Occurrences: 11

Context: ...                 "Passing the `X` argument to the pipeline is deprecated and will be removed in v5. Inputs s...

[View in documentation](question_answering.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This question answering pipeline can curren...

[View in documentation](question_answering.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...end": end, "example": example, **inputs}      def postprocess(         self,         model_outputs,         top...

[View in documentation](question_answering.py_docs.md)

### `postprocess_params`

Occurrences: 6

Context: ...cess_params["max_seq_len"] = max_seq_len          postprocess_params = {}         if topk is not None and top_k is Non...

[View in documentation](question_answering.py_docs.md)

### `pre_topk`

Occurrences: 2

Context: ... is not None else None             )              pre_topk = (                 top_k * 2 + 10 if align_to_wo...

[View in documentation](question_answering.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...urn super().__call__(examples, **kwargs)      def preprocess(self, example, padding="do_not_pad", doc_stride=N...

[View in documentation](question_answering.py_docs.md)

### `preprocess_params`

Occurrences: 6

Context: ...rgs,     ):         # Set defaults values         preprocess_params = {}         if padding is not None:             ...

[View in documentation](question_answering.py_docs.md)

### `qas_id`

Occurrences: 1

Context: ...     is_impossible=False,                         qas_id=None,                     )                 )    ...

[View in documentation](question_answering.py_docs.md)

### `question_first`

Occurrences: 7

Context: ...ncate / pad and the text/pair sorting             question_first = self.tokenizer.padding_side == "right"         ...

[View in documentation](question_answering.py_docs.md)

### `question_text`

Occurrences: 2

Context: ...ts = self.tokenizer(                 text=example.question_text if question_first else example.context_text,     ...

[View in documentation](question_answering.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ...  return_overflowing_tokens=True,                 return_offsets_mapping=True,                 return_special_tokens_mask=...

[View in documentation](question_answering.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...      return_token_type_ids=True,                 return_overflowing_tokens=True,                 return_offsets_mapping=True...

[View in documentation](question_answering.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ...     return_offsets_mapping=True,                 return_special_tokens_mask=True,             )             # When the input ...

[View in documentation](question_answering.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...               stride=doc_stride,                 return_token_type_ids=True,                 return_overflowing_tokens=T...

[View in documentation](question_answering.py_docs.md)

### `scores_flat`

Occurrences: 6

Context: ...l. (https://github.com/facebookresearch/DrQA)     scores_flat = candidates.flatten()     if topk == 1:         ...

[View in documentation](question_answering.py_docs.md)

### `select_starts_ends`

Occurrences: 2

Context: ...rts, ends]      return starts, ends, scores   def select_starts_ends(     start: np.ndarray,     end: np.ndarray,     ...

[View in documentation](question_answering.py_docs.md)

### `sequence_ids`

Occurrences: 1

Context: ...f question_first else 0 for tok in encoded_inputs.sequence_ids(span_id)]                 for span_id in range(nu...

[View in documentation](question_answering.py_docs.md)

### `sequence_index`

Occurrences: 7

Context: ...aracter span with `word_to_chars`                 sequence_index = 1 if question_first else 0                  for...

[View in documentation](question_answering.py_docs.md)

### `span_id`

Occurrences: 2

Context: ...rst else 0 for tok in encoded_inputs.sequence_ids(span_id)]                 for span_id in range(num_spans)...

[View in documentation](question_answering.py_docs.md)

### `span_idx`

Occurrences: 7

Context: ...     ]              features = []             for span_idx in range(num_spans):                 input_ids_sp...

[View in documentation](question_answering.py_docs.md)

### `span_to_answer`

Occurrences: 1

Context: ...1]         return start_index, end_index      def span_to_answer(self, text: str, start: int, end: int) -> dict[st...

[View in documentation](question_answering.py_docs.md)

### `squad_convert_examples_to_features`

Occurrences: 2

Context: ...  from ..data import SquadExample, SquadFeatures, squad_convert_examples_to_features from ..modelcard import ModelCard from ..tokeniza...

[View in documentation](question_answering.py_docs.md)

### `start_index`

Occurrences: 8

Context: ...              e = e - offset                      start_index, end_index = self.get_indices(enc, s, e, sequence...

[View in documentation](question_answering.py_docs.md)

### `start_logits`

Occurrences: 1

Context: ...tput, dict):             return {"start": output["start_logits"], "end": output["end_logits"], "example": exampl...

[View in documentation](question_answering.py_docs.md)

### `start_position`

Occurrences: 1

Context: ...               tokens=[],                         start_position=0,                         end_position=0,       ...

[View in documentation](question_answering.py_docs.md)

### `start_word`

Occurrences: 2

Context: ... align_to_words:             try:                 start_word = enc.token_to_word(s)                 end_word =...

[View in documentation](question_answering.py_docs.md)

### `target_answer`

Occurrences: 2

Context: ...uence_index, align_to_words)                      target_answer = example.context_text[start_index:end_index]    ...

[View in documentation](question_answering.py_docs.md)

### `task_summary`

Occurrences: 1

Context: ...ng`. See the [question answering     examples](../task_summary#question-answering) for more information.      Ex...

[View in documentation](question_answering.py_docs.md)

### `text_pair`

Occurrences: 1

Context: ..._first else example.context_text,                 text_pair=example.context_text if question_first else examp...

[View in documentation](question_answering.py_docs.md)

### `token`

Occurrences: 14

Context: ...darray`): Individual start probabilities for each token.         end (`np.ndarray`): Individual end proba...

[View in documentation](question_answering.py_docs.md)

### `token_idx`

Occurrences: 6

Context: ...nd': int}`         """         words = []         token_idx = char_start_idx = char_end_idx = chars_idx = 0  ...

[View in documentation](question_answering.py_docs.md)

### `token_is_max_context`

Occurrences: 1

Context: ...         paragraph_len=0,                         token_is_max_context=0,                         tokens=[],            ...

[View in documentation](question_answering.py_docs.md)

### `token_to_orig_map`

Occurrences: 7

Context: ...          cls_index=None,                         token_to_orig_map={},                         example_index=0,     ...

[View in documentation](question_answering.py_docs.md)

### `token_to_word`

Occurrences: 3

Context: ...finding the right word containing the token with `token_to_word`                 # - then we convert this word in...

[View in documentation](question_answering.py_docs.md)

### `token_type_ids`

Occurrences: 4

Context: ..._span_idx = (                     encoded_inputs["token_type_ids"][span_idx] if "token_type_ids" in encoded_inputs...

[View in documentation](question_answering.py_docs.md)

### `token_type_ids_span_idx`

Occurrences: 2

Context: ...nputs else None                 )                 token_type_ids_span_idx = (                     encoded_inputs["token_typ...

[View in documentation](question_answering.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...features from ..modelcard import ModelCard from ..tokenization_utils import PreTrainedTokenizer from ..utils import ( ...

[View in documentation](question_answering.py_docs.md)

### `tokenizers`

Occurrences: 3

Context: ...     if is_tokenizers_available():         import tokenizers   if is_torch_available():     import torch     f...

[View in documentation](question_answering.py_docs.md)

### `top_k`

Occurrences: 18

Context: ...mask: np.ndarray,     min_null_score=1000000,     top_k=1,     handle_impossible_answer=False,     max_an...

[View in documentation](question_answering.py_docs.md)

### `torch`

Occurrences: 7

Context: ... tokenizers   if is_torch_available():     import torch     from torch.utils.data import Dataset      fro...

[View in documentation](question_answering.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...f is_torch_available():     import torch     from torch.utils.data import Dataset      from ..models.auto.modeling_a...

[View in documentation](question_answering.py_docs.md)

### `tqdm_enabled`

Occurrences: 1

Context: ...               is_training=False,                 tqdm_enabled=False,             )         else:             # ...

[View in documentation](question_answering.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...mation.      Example:      ```python     >>> from transformers import pipeline      >>> oracle = pipeline(model=...

[View in documentation](question_answering.py_docs.md)

### `types`

Occurrences: 3

Context: ...import inspect import types import warnings from collections.abc import Itera...

[View in documentation](question_answering.py_docs.md)

### `typing`

Occurrences: 1

Context: ...arnings from collections.abc import Iterable from typing import TYPE_CHECKING  import numpy as np  from .....

[View in documentation](question_answering.py_docs.md)

### `undesired_tokens`

Occurrences: 9

Context: ... end: np.ndarray, topk: int, max_answer_len: int, undesired_tokens: np.ndarray ) -> tuple:     """     Take the outp...

[View in documentation](question_answering.py_docs.md)

### `undesired_tokens_mask`

Occurrences: 3

Context: ..._tokens & attention_mask      # Generate mask     undesired_tokens_mask = undesired_tokens == 0.0      # Make sure non-co...

[View in documentation](question_answering.py_docs.md)

### `unique_id`

Occurrences: 1

Context: ...         example_index=0,                         unique_id=0,                         paragraph_len=0,      ...

[View in documentation](question_answering.py_docs.md)

### `unravel_index`

Occurrences: 1

Context: ...rgsort(-scores_flat[idx])]      starts, ends = np.unravel_index(idx_sort, candidates.shape)[1:]     desired_spans...

[View in documentation](question_answering.py_docs.md)

### `use_cache`

Occurrences: 3

Context: ...ForSequenceClassification` models should not use `use_cache=True` even if it's supported         model_forwar...

[View in documentation](question_answering.py_docs.md)

### `warnings`

Occurrences: 5

Context: ...import inspect import types import warnings from collections.abc import Iterable from typing ...

[View in documentation](question_answering.py_docs.md)

### `word_to_chars`

Occurrences: 3

Context: ...en we convert this word in a character span with `word_to_chars`                 sequence_index = 1 if question_f...

[View in documentation](question_answering.py_docs.md)

