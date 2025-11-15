# Keywords: table_question_answering.py

**File**: `src/transformers/pipelines/table_question_answering.py`
**Keywords extracted**: 96

---

## Keyword Index

### `ArgumentHandler`

Occurrences: 2

Context: ...lable,     requires_backends, ) from .base import ArgumentHandler, Dataset, Pipeline, PipelineException, build_pipe...

[View in documentation](table_question_answering.py_docs.md)

### `DataFrame`

Occurrences: 10

Context: ...ts of shape:         # [         #   {"table": pd.DataFrame, "query": list[str]},         #   ...,         # ...

[View in documentation](table_question_answering.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...pes  import numpy as np  from ..generation import GenerationConfig from ..utils import (     add_end_docstrings,    ...

[View in documentation](table_question_answering.py_docs.md)

### `GeneratorType`

Occurrences: 1

Context: ...stance(table, Dataset) or isinstance(table, types.GeneratorType):                 return table             else: ...

[View in documentation](table_question_answering.py_docs.md)

### `ModelForTableQuestionAnswering`

Occurrences: 1

Context: ...""     Table Question Answering pipeline using a `ModelForTableQuestionAnswering`. This pipeline is only available in     PyTorch....

[View in documentation](table_question_answering.py_docs.md)

### `PaddingStrategy`

Occurrences: 1

Context: ...e.             padding (`bool`, `str` or [`~utils.PaddingStrategy`], *optional*, defaults to `False`):             ...

[View in documentation](table_question_answering.py_docs.md)

### `PipelineException`

Occurrences: 2

Context: ... .base import ArgumentHandler, Dataset, Pipeline, PipelineException, build_pipeline_init_args   if is_torch_available...

[View in documentation](table_question_answering.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...nswering`. This pipeline is only available in     PyTorch.      Unless the model you're using explicitly se...

[View in documentation](table_question_answering.py_docs.md)

### `TableQuestionAnsweringArgumentHandler`

Occurrences: 2

Context: ...E_QUESTION_ANSWERING_MAPPING_NAMES,     )   class TableQuestionAnsweringArgumentHandler(ArgumentHandler):     """     Handles arguments f...

[View in documentation](table_question_answering.py_docs.md)

### `TableQuestionAnsweringPipeline`

Occurrences: 2

Context: ...ntHandler):     """     Handles arguments for the TableQuestionAnsweringPipeline     """      def __call__(self, table=None, query...

[View in documentation](table_question_answering.py_docs.md)

### `TapasTruncationStrategy`

Occurrences: 1

Context: ...ths).              truncation (`bool`, `str` or [`TapasTruncationStrategy`], *optional*, defaults to `False`):             ...

[View in documentation](table_question_answering.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...s pd          if table is None:             raise ValueError("Keyword argument `table` cannot be None.")      ...

[View in documentation](table_question_answering.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...e TableQuestionAnsweringPipeline     """      def __call__(self, table=None, query=None, **kwargs):         ...

[View in documentation](table_question_answering.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfig(         max_new_tokens=256,     )      def __init__(self, args_parser=TableQuestionAnsweringArgumentH...

[View in documentation](table_question_answering.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...s["table"] = table         return inputs      def _forward(self, model_inputs, sequential=False, **generate_...

[View in documentation](table_question_answering.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...return results[0]         return results      def _sanitize_parameters(self, sequential=None, padding=None, truncation=N...

[View in documentation](table_question_answering.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...import GenerationConfig from ..utils import (     add_end_docstrings,     is_torch_available,     requires_backends, )...

[View in documentation](table_question_answering.py_docs.md)

### `agg_predictions`

Occurrences: 3

Context: ...ts_agg)                 answer_coordinates_batch, agg_predictions = predictions                 aggregators = {i: s...

[View in documentation](table_question_answering.py_docs.md)

### `aggregation_labels`

Occurrences: 3

Context: ...     self.aggregate = getattr(self.model.config, "aggregation_labels", None) and getattr(             self.model.confi...

[View in documentation](table_question_answering.py_docs.md)

### `aggregator_prefix`

Occurrences: 2

Context: ...ator = aggregators.get(index, "")                 aggregator_prefix = aggregators_prefix.get(index, "")              ...

[View in documentation](table_question_answering.py_docs.md)

### `aggregators_prefix`

Occurrences: 3

Context: ...config.no_aggregation_label_index                 aggregators_prefix = {                     i: aggregators[i] + " > "...

[View in documentation](table_question_answering.py_docs.md)

### `all_aggregations`

Occurrences: 3

Context: ...able.         """         all_logits = []         all_aggregations = []         prev_answers = None         batch_si...

[View in documentation](table_question_answering.py_docs.md)

### `all_logits`

Occurrences: 3

Context: ...nal query related to a table.         """         all_logits = []         all_aggregations = []         prev_a...

[View in documentation](table_question_answering.py_docs.md)

### `answer_coordinates_batch`

Occurrences: 3

Context: ...tions(inputs, logits, logits_agg)                 answer_coordinates_batch, agg_predictions = predictions                 ag...

[View in documentation](table_question_answering.py_docs.md)

### `args_parser`

Occurrences: 2

Context: ...max_new_tokens=256,     )      def __init__(self, args_parser=TableQuestionAnsweringArgumentHandler(), **kwargs...

[View in documentation](table_question_answering.py_docs.md)

### `assistant_model`

Occurrences: 3

Context: ...uential"] = sequential          if getattr(self, "assistant_model", None) is not None:             forward_params["...

[View in documentation](table_question_answering.py_docs.md)

### `assistant_tokenizer`

Occurrences: 3

Context: ... = self.assistant_model         if getattr(self, "assistant_tokenizer", None) is not None:             forward_params["...

[View in documentation](table_question_answering.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...ids = inputs["input_ids"].to(self.device)         attention_mask = inputs["attention_mask"].to(self.device)       ...

[View in documentation](table_question_answering.py_docs.md)

### `attention_mask_example`

Occurrences: 3

Context: ... input_ids_example = input_ids[index]             attention_mask_example = attention_mask[index]  # shape (seq_len,)      ...

[View in documentation](table_question_answering.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ... [{"answer": answer} for answer in self.tokenizer.batch_decode(outputs, skip_special_tokens=True)]          retu...

[View in documentation](table_question_answering.py_docs.md)

### `batch_inference`

Occurrences: 2

Context: ....config, "aggregation_labels") else None      def batch_inference(self, **inputs):         return self.model(**inpu...

[View in documentation](table_question_answering.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...egations = []         prev_answers = None         batch_size = inputs["input_ids"].shape[0]          input_ids...

[View in documentation](table_question_answering.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...entHandler, Dataset, Pipeline, PipelineException, build_pipeline_init_args   if is_torch_available():     import torch      ...

[View in documentation](table_question_answering.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ..._SEQ_TO_SEQ_CAUSAL_LM_MAPPING_NAMES)         self.check_model_type(mapping)          self.aggregate = getattr(self.m...

[View in documentation](table_question_answering.py_docs.md)

### `col_id`

Occurrences: 3

Context: ...ids_example[:, 0].tolist()[i]                     col_id = token_type_ids_example[:, 1].tolist()[i] - 1   ...

[View in documentation](table_question_answering.py_docs.md)

### `collections`

Occurrences: 2

Context: ...import collections import types  import numpy as np  from ..generati...

[View in documentation](table_question_answering.py_docs.md)

### `convert_logits_to_predictions`

Occurrences: 2

Context: ...[:2]                 predictions = self.tokenizer.convert_logits_to_predictions(inputs, logits, logits_agg)                 answe...

[View in documentation](table_question_answering.py_docs.md)

### `coords_to_probs`

Occurrences: 4

Context: ...per_token.probs.device             )              coords_to_probs = collections.defaultdict(list)             for i...

[View in documentation](table_question_answering.py_docs.md)

### `default_input_names`

Occurrences: 1

Context: ...ls?filter=table-question-answering).     """      default_input_names = "table,query"      _pipeline_calls_generate = T...

[View in documentation](table_question_answering.py_docs.md)

### `dist_per_token`

Occurrences: 3

Context: ...           all_logits.append(logits)              dist_per_token = torch.distributions.Bernoulli(logits=logits)   ...

[View in documentation](table_question_answering.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](table_question_answering.py_docs.md)

### `do_not_truncate`

Occurrences: 2

Context: ...ws from the table.                 - `False` or `'do_not_truncate'` (default): No truncation (i.e., can output batc...

[View in documentation](table_question_answering.py_docs.md)

### `drop_rows_to_fit`

Occurrences: 2

Context: ... following values:                  - `True` or `'drop_rows_to_fit'`: Truncate to a maximum length specified with th...

[View in documentation](table_question_answering.py_docs.md)

### `forward_params`

Occurrences: 6

Context: ...rocess_params["truncation"] = truncation          forward_params = {}         if sequential is not None:          ...

[View in documentation](table_question_answering.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...import pandas as pd          table = pd.DataFrame.from_dict(data)         ```          Args:             tabl...

[View in documentation](table_question_answering.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...             token_type_ids_example[:, 3] = torch.from_numpy(model_labels).type(torch.long).to(self.device)   ...

[View in documentation](table_question_answering.py_docs.md)

### `generate_kwargs`

Occurrences: 4

Context: ... _forward(self, model_inputs, sequential=False, **generate_kwargs):         table = model_inputs.pop("table")      ...

[View in documentation](table_question_answering.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ...ation parameters in its configuration files     (`generation_config.json`), the following default values will be used...

[View in documentation](table_question_answering.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ...ts   @add_end_docstrings(build_pipeline_init_args(has_tokenizer=True)) class TableQuestionAnsweringPipeline(Pipel...

[View in documentation](table_question_answering.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ... prev_answers = None         batch_size = inputs["input_ids"].shape[0]          input_ids = inputs["input_ids...

[View in documentation](table_question_answering.py_docs.md)

### `input_ids_example`

Occurrences: 2

Context: ...ls).type(torch.long).to(self.device)              input_ids_example = input_ids[index]             attention_mask_exa...

[View in documentation](table_question_answering.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...from ..utils import (     add_end_docstrings,     is_torch_available,     requires_backends, ) from .base import Argum...

[View in documentation](table_question_answering.py_docs.md)

### `logits_agg`

Occurrences: 2

Context: ...       if self.aggregate:                 logits, logits_agg = outputs[:2]                 predictions = self....

[View in documentation](table_question_answering.py_docs.md)

### `logits_aggregation`

Occurrences: 1

Context: ...:                 all_aggregations.append(outputs.logits_aggregation)              all_logits.append(logits)          ...

[View in documentation](table_question_answering.py_docs.md)

### `logits_batch`

Occurrences: 3

Context: ...mean() > 0.5 for key in coords_to_probs}          logits_batch = torch.cat(tuple(all_logits), 0)          return...

[View in documentation](table_question_answering.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...       sequence if provided).                 - `'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](table_question_answering.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ... the following default values will be used:     - max_new_tokens: 256      Example:      ```python     >>> from tr...

[View in documentation](table_question_answering.py_docs.md)

### `model_inputs`

Occurrences: 8

Context: ...ble         return inputs      def _forward(self, model_inputs, sequential=False, **generate_kwargs):         ta...

[View in documentation](table_question_answering.py_docs.md)

### `model_labels`

Occurrences: 4

Context: ...example[:, 3]  # shape (seq_len,)                 model_labels = np.zeros_like(prev_labels_example.cpu().numpy()...

[View in documentation](table_question_answering.py_docs.md)

### `model_outputs`

Occurrences: 6

Context: ...nerate(**model_inputs, **generate_kwargs)         model_outputs = {"model_inputs": model_inputs, "table": table, ...

[View in documentation](table_question_answering.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...lable():     import torch      from ..models.auto.modeling_auto import (         MODEL_FOR_SEQ_TO_SEQ_CAUSAL_LM_M...

[View in documentation](table_question_answering.py_docs.md)

### `name_or_path`

Occurrences: 1

Context: ...eException("Table question answering", self.model.name_or_path, "Empty answer")         else:             answer...

[View in documentation](table_question_answering.py_docs.md)

### `no_agg_label_index`

Occurrences: 2

Context: ...d in enumerate(agg_predictions)}                  no_agg_label_index = self.model.config.no_aggregation_label_index   ...

[View in documentation](table_question_answering.py_docs.md)

### `no_aggregation_label_index`

Occurrences: 1

Context: ...           no_agg_label_index = self.model.config.no_aggregation_label_index                 aggregators_prefix = {           ...

[View in documentation](table_question_answering.py_docs.md)

### `num_aggregation_labels`

Occurrences: 1

Context: ...one) and getattr(             self.model.config, "num_aggregation_labels", None         )         self.type = "tapas" if h...

[View in documentation](table_question_answering.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...import collections import types  import numpy as np  from ..generation import GenerationConfig ...

[View in documentation](table_question_answering.py_docs.md)

### `pandas`

Occurrences: 4

Context: ...tr]}         # ]         requires_backends(self, "pandas")         import pandas as pd          if table i...

[View in documentation](table_question_answering.py_docs.md)

### `pipeline`

Occurrences: 18

Context: ...e(Pipeline):     """     Table Question Answering pipeline using a `ModelForTableQuestionAnswering`. This pi...

[View in documentation](table_question_answering.py_docs.md)

### `pipeline_input`

Occurrences: 3

Context: ...ams, forward_params, {}      def preprocess(self, pipeline_input, padding=True, truncation=None):         if trunc...

[View in documentation](table_question_answering.py_docs.md)

### `pipeline_inputs`

Occurrences: 2

Context: ... this returns the aggregator.         """         pipeline_inputs = self._args_parser(*args, **kwargs)          res...

[View in documentation](table_question_answering.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This tabular question answering pipeline ca...

[View in documentation](table_question_answering.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...": outputs}         return model_outputs      def postprocess(self, model_outputs):         inputs = model_outp...

[View in documentation](table_question_answering.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...rn preprocess_params, forward_params, {}      def preprocess(self, pipeline_input, padding=True, truncation=No...

[View in documentation](table_question_answering.py_docs.md)

### `preprocess_params`

Occurrences: 4

Context: ...padding=None, truncation=None, **kwargs):         preprocess_params = {}         if padding is not None:             ...

[View in documentation](table_question_answering.py_docs.md)

### `prev_answers`

Occurrences: 4

Context: ...logits = []         all_aggregations = []         prev_answers = None         batch_size = inputs["input_ids"].s...

[View in documentation](table_question_answering.py_docs.md)

### `prev_labels_example`

Occurrences: 2

Context: ...     if prev_answers is not None:                 prev_labels_example = token_type_ids_example[:, 3]  # shape (seq_len,...

[View in documentation](table_question_answering.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...  add_end_docstrings,     is_torch_available,     requires_backends, ) from .base import ArgumentHandler, Dataset, Pi...

[View in documentation](table_question_answering.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...y")         inputs = self.tokenizer(table, query, return_tensors="pt", truncation=truncation, padding=padding)    ...

[View in documentation](table_question_answering.py_docs.md)

### `row_id`

Occurrences: 3

Context: ...example[:, 1].tolist()[i] - 1                     row_id = token_type_ids_example[:, 2].tolist()[i] - 1   ...

[View in documentation](table_question_answering.py_docs.md)

### `segment_id`

Occurrences: 4

Context: ...range(model_labels.shape[0]):                     segment_id = token_type_ids_example[:, 0].tolist()[i]       ...

[View in documentation](table_question_answering.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ..._example = token_type_ids_example[:, 3]  # shape (seq_len,)                 model_labels = np.zeros_like(pr...

[View in documentation](table_question_answering.py_docs.md)

### `sequential_inference`

Occurrences: 2

Context: ...ts):         return self.model(**inputs)      def sequential_inference(self, **inputs):         """         Inference us...

[View in documentation](table_question_answering.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...or answer in self.tokenizer.batch_decode(outputs, skip_special_tokens=True)]          return answers if len(answers) > ...

[View in documentation](table_question_answering.py_docs.md)

### `that`

Occurrences: 8

Context: ...er: `"table-question-answering"`.      The models that this pipeline can use are models that have been f...

[View in documentation](table_question_answering.py_docs.md)

### `token_type_ids`

Occurrences: 5

Context: ... inputs["attention_mask"].to(self.device)         token_type_ids = inputs["token_type_ids"].to(self.device)       ...

[View in documentation](table_question_answering.py_docs.md)

### `token_type_ids_example`

Occurrences: 12

Context: ... inputs["token_type_ids"].to(self.device)         token_type_ids_example = None          for index in range(batch_size):  ...

[View in documentation](table_question_answering.py_docs.md)

### `torch`

Occurrences: 7

Context: ...e_init_args   if is_torch_available():     import torch      from ..models.auto.modeling_auto import (   ...

[View in documentation](table_question_answering.py_docs.md)

### `tqa_pipeline_input`

Occurrences: 5

Context: ...= [{"table": table, "query": query}]          for tqa_pipeline_input in tqa_pipeline_inputs:             if not isinst...

[View in documentation](table_question_answering.py_docs.md)

### `tqa_pipeline_inputs`

Occurrences: 6

Context: ...le=None, query=None, **kwargs):         # Returns tqa_pipeline_inputs of shape:         # [         #   {"table": pd.Da...

[View in documentation](table_question_answering.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ns: 256      Example:      ```python     >>> from transformers import pipeline      >>> oracle = pipeline(model=...

[View in documentation](table_question_answering.py_docs.md)

### `types`

Occurrences: 3

Context: ...import collections import types  import numpy as np  from ..generation import Gen...

[View in documentation](table_question_answering.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...hape (seq_len,)                 model_labels = np.zeros_like(prev_labels_example.cpu().numpy())  # shape (seq_...

[View in documentation](table_question_answering.py_docs.md)

