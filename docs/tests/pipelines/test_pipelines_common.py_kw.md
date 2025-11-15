# Keywords: test_pipelines_common.py

**File**: `tests/pipelines/test_pipelines_common.py`
**Keywords extracted**: 224

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 6

Context: ...   import torch          from transformers import AutoModelForCausalLM          tokenizer = AutoTokenizer.from_pretraine...

[View in documentation](test_pipelines_common.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 8

Context: ...ort (     AutomaticSpeechRecognitionPipeline,     AutoModelForSequenceClassification,     AutoTokenizer,     DistilBertForSequenceClas...

[View in documentation](test_pipelines_common.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...line,     AutoModelForSequenceClassification,     AutoTokenizer,     DistilBertForSequenceClassification,     Mas...

[View in documentation](test_pipelines_common.py_docs.md)

### `AutomaticSpeechRecognitionPipeline`

Occurrences: 2

Context: ...rt HfHubHTTPError  from transformers import (     AutomaticSpeechRecognitionPipeline,     AutoModelForSequenceClassification,     Auto...

[View in documentation](test_pipelines_common.py_docs.md)

### `BertConfig`

Occurrences: 2

Context: ..._pipeline(self):         from transformers import BertConfig, BertForSequenceClassification, BertTokenizer    ...

[View in documentation](test_pipelines_common.py_docs.md)

### `BertForSequenceClassification`

Occurrences: 2

Context: ...lf):         from transformers import BertConfig, BertForSequenceClassification, BertTokenizer          PIPELINE_REGISTRY.registe...

[View in documentation](test_pipelines_common.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...import BertConfig, BertForSequenceClassification, BertTokenizer          PIPELINE_REGISTRY.register_pipeline(    ...

[View in documentation](test_pipelines_common.py_docs.md)

### `CaptureLogger`

Occurrences: 2

Context: ...s.testing_utils import (     TOKEN,     USER,     CaptureLogger,     RequestCounter,     backend_empty_cache,    ...

[View in documentation](test_pipelines_common.py_docs.md)

### `CommonPipelineTest`

Occurrences: 1

Context: ...type in self._types)})"   @is_pipeline_test class CommonPipelineTest(unittest.TestCase):     @require_torch     def te...

[View in documentation](test_pipelines_common.py_docs.md)

### `CustomPipeline`

Occurrences: 1

Context: ... = False          return models_are_equal   class CustomPipeline(Pipeline):     def _sanitize_parameters(self, **k...

[View in documentation](test_pipelines_common.py_docs.md)

### `CustomPipelineTest`

Occurrences: 1

Context: ...s"].softmax(-1).numpy()   @is_pipeline_test class CustomPipelineTest(unittest.TestCase):     def test_warning_logs(sel...

[View in documentation](test_pipelines_common.py_docs.md)

### `Dataset`

Occurrences: 2

Context: ...ation(self):         from torch.utils.data import Dataset          class MyDataset(Dataset):             da...

[View in documentation](test_pipelines_common.py_docs.md)

### `DistilBertForSequenceClassification`

Occurrences: 2

Context: ...ForSequenceClassification,     AutoTokenizer,     DistilBertForSequenceClassification,     MaskGenerationPipeline,     T5ForConditional...

[View in documentation](test_pipelines_common.py_docs.md)

### `DynamicPipelineTester`

Occurrences: 1

Context: ...l loading   @require_torch @is_staging_test class DynamicPipelineTester(unittest.TestCase):     vocab_tokens = ["[UNK]", ...

[View in documentation](test_pipelines_common.py_docs.md)

### `HfHubHTTPError`

Occurrences: 2

Context: ...pshot_download from huggingface_hub.errors import HfHubHTTPError  from transformers import (     AutomaticSpeechRe...

[View in documentation](test_pipelines_common.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_pipelines_common.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...el": "label1",                 "input_ids": torch.LongTensor([[1, 23, 24, 2]]),                 "attention_mas...

[View in documentation](test_pipelines_common.py_docs.md)

### `MaskGenerationPipeline`

Occurrences: 2

Context: ...zer,     DistilBertForSequenceClassification,     MaskGenerationPipeline,     T5ForConditionalGeneration,     TextClassifi...

[View in documentation](test_pipelines_common.py_docs.md)

### `MyDataset`

Occurrences: 2

Context: ...om torch.utils.data import Dataset          class MyDataset(Dataset):             data = [                 "T...

[View in documentation](test_pipelines_common.py_docs.md)

### `MyPipeline`

Occurrences: 3

Context: ...  def test_pipeline_override(self):         class MyPipeline(TextClassificationPipeline):             pass    ...

[View in documentation](test_pipelines_common.py_docs.md)

### `PIPELINE_REGISTRY`

Occurrences: 12

Context: ...   pipeline, ) from transformers.pipelines import PIPELINE_REGISTRY, get_task from transformers.pipelines.base import...

[View in documentation](test_pipelines_common.py_docs.md)

### `PairClassificationPipeline`

Occurrences: 13

Context: ...utils"))  from test_module.custom_pipeline import PairClassificationPipeline  # noqa E402   logger = logging.getLogger(__name_...

[View in documentation](test_pipelines_common.py_docs.md)

### `Path`

Occurrences: 4

Context: ...port tempfile import unittest from pathlib import Path  import datasets from huggingface_hub import dele...

[View in documentation](test_pipelines_common.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ... get_task from transformers.pipelines.base import Pipeline, _pad from transformers.testing_utils import (   ...

[View in documentation](test_pipelines_common.py_docs.md)

### `PipelineChunkIterator`

Occurrences: 2

Context: ...      from transformers.pipelines.pt_utils import PipelineChunkIterator          def preprocess_chunk(n: int):           ...

[View in documentation](test_pipelines_common.py_docs.md)

### `PipelineDataset`

Occurrences: 2

Context: ...      from transformers.pipelines.pt_utils import PipelineDataset          dummy_dataset = [0, 1, 2, 3]          de...

[View in documentation](test_pipelines_common.py_docs.md)

### `PipelineIterator`

Occurrences: 8

Context: ...      from transformers.pipelines.pt_utils import PipelineIterator          dummy_dataset = [0, 1, 2, 3]          de...

[View in documentation](test_pipelines_common.py_docs.md)

### `PipelinePackIterator`

Occurrences: 5

Context: ...      from transformers.pipelines.pt_utils import PipelinePackIterator          def pack(item):             return {"id"...

[View in documentation](test_pipelines_common.py_docs.md)

### `PipelinePadTest`

Occurrences: 1

Context: ..._output, actual_output)   @is_pipeline_test class PipelinePadTest(unittest.TestCase):     @require_torch     def te...

[View in documentation](test_pipelines_common.py_docs.md)

### `PipelineScikitCompatTest`

Occurrences: 1

Context: ...beams=1)   @is_pipeline_test @require_torch class PipelineScikitCompatTest(unittest.TestCase):     def test_pipeline_predict...

[View in documentation](test_pipelines_common.py_docs.md)

### `PipelineUtilsTest`

Occurrences: 1

Context: ...           ),         )   @is_pipeline_test class PipelineUtilsTest(unittest.TestCase):     @require_torch     def te...

[View in documentation](test_pipelines_common.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ean-up as much as possible GPU memory occupied by PyTorch             gc.collect()             backend_empt...

[View in documentation](test_pipelines_common.py_docs.md)

### `RequestCounter`

Occurrences: 2

Context: ...ort (     TOKEN,     USER,     CaptureLogger,     RequestCounter,     backend_empty_cache,     is_pipeline_test,  ...

[View in documentation](test_pipelines_common.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...text-generation")          with self.assertRaises(RuntimeError):             # Wrong framework             get_t...

[View in documentation](test_pipelines_common.py_docs.md)

### `SUPPORTED_TASKS`

Occurrences: 4

Context: ...torch          from transformers.pipelines import SUPPORTED_TASKS          set_seed_fn = lambda: torch.manual_seed(...

[View in documentation](test_pipelines_common.py_docs.md)

### `TemporaryDirectory`

Occurrences: 4

Context: ...ng/tiny-random-distilbert")         with tempfile.TemporaryDirectory() as d:             pipe.save_pretrained(d)      ...

[View in documentation](test_pipelines_common.py_docs.md)

### `TestCase`

Occurrences: 6

Context: ...s_pipeline_test class CommonPipelineTest(unittest.TestCase):     @require_torch     def test_pipeline_iterat...

[View in documentation](test_pipelines_common.py_docs.md)

### `TextClassificationPipeline`

Occurrences: 7

Context: ...tionPipeline,     T5ForConditionalGeneration,     TextClassificationPipeline,     TextGenerationPipeline,     pipeline, ) from...

[View in documentation](test_pipelines_common.py_docs.md)

### `TextClassificationPipelineTests`

Occurrences: 1

Context: ...         # (otherwise the subsequential tests in `TextClassificationPipelineTests` will fail)         _, original_task, _ = PIPELIN...

[View in documentation](test_pipelines_common.py_docs.md)

### `TextGenerationPipeline`

Occurrences: 3

Context: ...alGeneration,     TextClassificationPipeline,     TextGenerationPipeline,     pipeline, ) from transformers.pipelines impo...

[View in documentation](test_pipelines_common.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...add, {"extra": 2})         with self.assertRaises(TypeError):             len(dataset)          outputs = lis...

[View in documentation](test_pipelines_common.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...eturn_sequences=4)         with self.assertRaises(ValueError):             pipe("Hugging Face doesn't sell hug...

[View in documentation](test_pipelines_common.py_docs.md)

### `__eq__`

Occurrences: 1

Context: ..., *_types):         self._types = _types      def __eq__(self, other):         return isinstance(other, se...

[View in documentation](test_pipelines_common.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...(self):                 return 3              def __getitem__(self, i):                 return self.data[i]    ...

[View in documentation](test_pipelines_common.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...import(PATH_TO_TRANSFORMERS)   class ANY:     def __init__(self, *_types):         self._types = _types     ...

[View in documentation](test_pipelines_common.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...taurant is awful",             ]              def __len__(self):                 return 3              def ...

[View in documentation](test_pipelines_common.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...   return isinstance(other, self._types)      def __repr__(self):         return f"ANY({', '.join(_type.__na...

[View in documentation](test_pipelines_common.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...n_tensors="pt")         return input_ids      def _forward(self, model_inputs):         outputs = self.model...

[View in documentation](test_pipelines_common.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...e_equal   class CustomPipeline(Pipeline):     def _sanitize_parameters(self, **kwargs):         preprocess_kwargs = {}  ...

[View in documentation](test_pipelines_common.py_docs.md)

### `actual_output`

Occurrences: 6

Context: ...{"label": ANY(str), "score": ANY(float)}]         actual_output = text_classifier.predict(data)         self.asse...

[View in documentation](test_pipelines_common.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...ch.LongTensor([[1, 23, 24, 2]]),                 "attention_mask": torch.LongTensor([[0, 1, 1, 0]]),             }...

[View in documentation](test_pipelines_common.py_docs.md)

### `auto_model_cls`

Occurrences: 4

Context: ...t")          # by default use first class         auto_model_cls = relevant_auto_classes[0]          # retrieve co...

[View in documentation](test_pipelines_common.py_docs.md)

### `backend_empty_cache`

Occurrences: 3

Context: ... USER,     CaptureLogger,     RequestCounter,     backend_empty_cache,     is_pipeline_test,     is_staging_test,     n...

[View in documentation](test_pipelines_common.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...del="hf-internal-testing/tiny-random-distilbert", batch_size=2, num_workers=1)         self.assertEqual(pipe._...

[View in documentation](test_pipelines_common.py_docs.md)

### `check_default_pipeline`

Occurrences: 3

Context: ...encies                 continue              self.check_default_pipeline(task, set_seed_fn, self.check_models_equal_pt)   ...

[View in documentation](test_pipelines_common.py_docs.md)

### `check_models_equal_fn`

Occurrences: 2

Context: ...f check_default_pipeline(self, task, set_seed_fn, check_models_equal_fn):         from transformers.pipelines import SUPP...

[View in documentation](test_pipelines_common.py_docs.md)

### `check_models_equal_pt`

Occurrences: 3

Context: ...lf.check_default_pipeline(task, set_seed_fn, self.check_models_equal_pt)              # clean-up as much as possible GPU ...

[View in documentation](test_pipelines_common.py_docs.md)

### `check_task`

Occurrences: 2

Context: ...)         _, original_task, _ = PIPELINE_REGISTRY.check_task(alias)          try:             with CaptureLogg...

[View in documentation](test_pipelines_common.py_docs.md)

### `chunk_length_s`

Occurrences: 1

Context: ... for out in pipe(audio, return_timestamps="char", chunk_length_s=3, stride_length_s=[1, 1], batch_size=1024):     ...

[View in documentation](test_pipelines_common.py_docs.md)

### `custom_pipeline`

Occurrences: 4

Context: ...arent.parent.parent / "utils"))  from test_module.custom_pipeline import PairClassificationPipeline  # noqa E402   ...

[View in documentation](test_pipelines_common.py_docs.md)

### `custom_pipelines`

Occurrences: 3

Context: ...ictEqual(                 classifier.model.config.custom_pipelines,                 {                     "pair-clas...

[View in documentation](test_pipelines_common.py_docs.md)

### `data`

Occurrences: 13

Context: ...ipeline_iteration(self):         from torch.utils.data import Dataset          class MyDataset(Dataset):...

[View in documentation](test_pipelines_common.py_docs.md)

### `datasets`

Occurrences: 2

Context: ... import unittest from pathlib import Path  import datasets from huggingface_hub import delete_repo, snapshot...

[View in documentation](test_pipelines_common.py_docs.md)

### `default_pipeline`

Occurrences: 2

Context: ...lt pipeline             set_seed_fn()             default_pipeline = pipeline(task)              # compare pipeline ...

[View in documentation](test_pipelines_common.py_docs.md)

### `delete_repo`

Occurrences: 2

Context: ...Path  import datasets from huggingface_hub import delete_repo, snapshot_download from huggingface_hub.errors im...

[View in documentation](test_pipelines_common.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...          "hf-internal-testing/tiny-random-bert", device_map=torch_device, dtype=torch.float16         )      ...

[View in documentation](test_pipelines_common.py_docs.md)

### `direct_transformers_import`

Occurrences: 2

Context: ...   torch_device, ) from transformers.utils import direct_transformers_import, is_torch_available from transformers.utils impor...

[View in documentation](test_pipelines_common.py_docs.md)

### `dummy_dataset`

Occurrences: 14

Context: ...ipelines.pt_utils import PipelineDataset          dummy_dataset = [0, 1, 2, 3]          def add(number, extra=0):...

[View in documentation](test_pipelines_common.py_docs.md)

### `expected_output`

Occurrences: 6

Context: ...nternal-testing/tiny-random-distilbert")          expected_output = [{"label": ANY(str), "score": ANY(float)}]     ...

[View in documentation](test_pipelines_common.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...ternal-testing/fake-custom-wav2vec2",             feature_extractor="hf-internal-testing/fake-custom-wav2vec2",      ...

[View in documentation](test_pipelines_common.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...      model = DistilBertForSequenceClassification.from_pretrained(             "hf-internal-testing/tiny-random-dis...

[View in documentation](test_pipelines_common.py_docs.md)

### `generated_text`

Occurrences: 1

Context: ...m-bert", device=-1)          expected_output = [{"generated_text": ANY(str)}]         actual_output = classifier("...

[View in documentation](test_pipelines_common.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...fig.num_beams == 1)         self.assertTrue(model.generation_config.num_beams == 1)          # Under the hood: we now...

[View in documentation](test_pipelines_common.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ty_debug()         logger_ = transformers_logging.get_logger("transformers.pipelines.base")          alias = "...

[View in documentation](test_pipelines_common.py_docs.md)

### `get_supported_tasks`

Occurrences: 3

Context: ...torch          from transformers.pipelines import get_supported_tasks          for task in get_supported_tasks():      ...

[View in documentation](test_pipelines_common.py_docs.md)

### `get_task`

Occurrences: 3

Context: ... transformers.pipelines import PIPELINE_REGISTRY, get_task from transformers.pipelines.base import Pipeline,...

[View in documentation](test_pipelines_common.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...  config = BertConfig(             vocab_size=99, hidden_size=32, num_hidden_layers=5, num_attention_heads=4, i...

[View in documentation](test_pipelines_common.py_docs.md)

### `hidden_states`

Occurrences: 1

Context: ...nizer)          # Used to throw an error because `hidden_states` are a tuple of tensors         # instead of the ...

[View in documentation](test_pipelines_common.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...st from pathlib import Path  import datasets from huggingface_hub import delete_repo, snapshot_download from huggin...

[View in documentation](test_pipelines_common.py_docs.md)

### `huggingface_hub.errors`

Occurrences: 1

Context: ...ce_hub import delete_repo, snapshot_download from huggingface_hub.errors import HfHubHTTPError  from transformers import (...

[View in documentation](test_pipelines_common.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...              "label": "label1",                 "input_ids": torch.LongTensor([[1, 23, 24, 2]]),            ...

[View in documentation](test_pipelines_common.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...e=32, num_hidden_layers=5, num_attention_heads=4, intermediate_size=37         )         model = BertForSequenceClass...

[View in documentation](test_pipelines_common.py_docs.md)

### `is_false`

Occurrences: 1

Context: ..., {"id": 3}], [{"id": 4}, {"id": 5}]])          # is_false Across batch         dummy_dataset = [{"id": [0, ...

[View in documentation](test_pipelines_common.py_docs.md)

### `is_last`

Occurrences: 15

Context: ...item):             return {"id": item["id"] + 1, "is_last": item["is_last"]}          dataset = [          ...

[View in documentation](test_pipelines_common.py_docs.md)

### `is_pipeline_test`

Occurrences: 6

Context: ...     RequestCounter,     backend_empty_cache,     is_pipeline_test,     is_staging_test,     nested_simplify,     re...

[View in documentation](test_pipelines_common.py_docs.md)

### `is_staging_test`

Occurrences: 2

Context: ...   backend_empty_cache,     is_pipeline_test,     is_staging_test,     nested_simplify,     require_torch,     requ...

[View in documentation](test_pipelines_common.py_docs.md)

### `is_torch_available`

Occurrences: 5

Context: ...sformers.utils import direct_transformers_import, is_torch_available from transformers.utils import logging as transfo...

[View in documentation](test_pipelines_common.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...  ds = datasets.load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation").sort("id")        ...

[View in documentation](test_pipelines_common.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ...iny-random-Wav2Vec2ForCTC")         ds = datasets.load_dataset("hf-internal-testing/librispeech_asr_dummy", "cle...

[View in documentation](test_pipelines_common.py_docs.md)

### `loader_batch_size`

Occurrences: 5

Context: ...ipelineIterator(dummy_dataset, add, {"extra": 2}, loader_batch_size=3)          outputs = list(dataset)         self....

[View in documentation](test_pipelines_common.py_docs.md)

### `local_dir`

Occurrences: 1

Context: ...nternal-testing/tiny-random-custom-architecture", local_dir=tmp_dir)             pipe = pipeline("text-genera...

[View in documentation](test_pipelines_common.py_docs.md)

### `logging`

Occurrences: 3

Context: ... limitations under the License.  import gc import logging import os import sys import tempfile import unitt...

[View in documentation](test_pipelines_common.py_docs.md)

### `manual_seed`

Occurrences: 2

Context: ...PORTED_TASKS          set_seed_fn = lambda: torch.manual_seed(0)  # noqa: E731         for task in SUPPORTED_TA...

[View in documentation](test_pipelines_common.py_docs.md)

### `mask_generator`

Occurrences: 2

Context: ...stom_code_with_string_preprocessor(self):         mask_generator = pipeline(             "mask-generation",       ...

[View in documentation](test_pipelines_common.py_docs.md)

### `maybe_arg`

Occurrences: 4

Context: ...args):         preprocess_kwargs = {}         if "maybe_arg" in kwargs:             preprocess_kwargs["maybe_...

[View in documentation](test_pipelines_common.py_docs.md)

### `model_device`

Occurrences: 7

Context: ...6).to(             torch_device         )         model_device = model.device         pipe = pipeline("text-gene...

[View in documentation](test_pipelines_common.py_docs.md)

### `model_id`

Occurrences: 10

Context: ...ype_property(self):         import torch          model_id = "hf-internal-testing/tiny-random-distilbert"   ...

[View in documentation](test_pipelines_common.py_docs.md)

### `model_ids`

Occurrences: 4

Context: ...pipeline which has multiple languages             model_ids = []             revisions = []             tasks...

[View in documentation](test_pipelines_common.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...         return input_ids      def _forward(self, model_inputs):         outputs = self.model(**model_inputs)   ...

[View in documentation](test_pipelines_common.py_docs.md)

### `model_kwargs`

Occurrences: 2

Context: ...                pipe_torch_dtype = pipeline(task, model_kwargs={"torch_dtype": dtype})                 pipe_dtyp...

[View in documentation](test_pipelines_common.py_docs.md)

### `model_outputs`

Occurrences: 2

Context: ...        return outputs      def postprocess(self, model_outputs):         return model_outputs["logits"].softmax(...

[View in documentation](test_pipelines_common.py_docs.md)

### `models_are_equal`

Occurrences: 5

Context: ...are pipeline model with default model             models_are_equal = check_models_equal_fn(default_pipeline.model, m...

[View in documentation](test_pipelines_common.py_docs.md)

### `named_parameters`

Occurrences: 4

Context: ...n zip(                     pipe_torch_dtype.model.named_parameters(), pipe_dtype.model.named_parameters()           ...

[View in documentation](test_pipelines_common.py_docs.md)

### `nested_simplify`

Occurrences: 10

Context: ...e,     is_pipeline_test,     is_staging_test,     nested_simplify,     require_torch,     require_torch_accelerator...

[View in documentation](test_pipelines_common.py_docs.md)

### `new_classifier`

Occurrences: 13

Context: ...         _ = pipeline(model=tmp_dir)              new_classifier = pipeline(model=tmp_dir, trust_remote_code=True)...

[View in documentation](test_pipelines_common.py_docs.md)

### `new_forward`

Occurrences: 2

Context: ...        forward = pipe.model.forward          def new_forward(*args, **kwargs):             self.COUNT += 1    ...

[View in documentation](test_pipelines_common.py_docs.md)

### `new_results`

Occurrences: 4

Context: ...r("I hate you", second_text="I love you")         new_results = new_classifier("I hate you", second_text="I lov...

[View in documentation](test_pipelines_common.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...cab_size=99, hidden_size=32, num_hidden_layers=5, num_attention_heads=4, intermediate_size=37         )         model =...

[View in documentation](test_pipelines_common.py_docs.md)

### `num_beams`

Occurrences: 6

Context: ...("t5-small")         self.assertTrue(model.config.num_beams == 1)          # The task-specific parameters use...

[View in documentation](test_pipelines_common.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...onfig(             vocab_size=99, hidden_size=32, num_hidden_layers=5, num_attention_heads=4, intermediate_size=37   ...

[View in documentation](test_pipelines_common.py_docs.md)

### `num_return_sequences`

Occurrences: 3

Context: ... `num_beams=1`,         # which would crash when `num_return_sequences=4` is passed.)         pipe("Hugging Face doesn't...

[View in documentation](test_pipelines_common.py_docs.md)

### `num_workers`

Occurrences: 3

Context: ...al-testing/tiny-random-distilbert", batch_size=2, num_workers=1)         self.assertEqual(pipe._batch_size, 2) ...

[View in documentation](test_pipelines_common.py_docs.md)

### `offset_mappings`

Occurrences: 3

Context: ...         items = [             {                 "offset_mappings": torch.zeros([1, 11, 2], dtype=torch.long),     ...

[View in documentation](test_pipelines_common.py_docs.md)

### `old_classifier`

Occurrences: 8

Context: ...e forces the traditional pipeline tag             old_classifier = pipeline("text-classification", model=tmp_dir, ...

[View in documentation](test_pipelines_common.py_docs.md)

### `original_task`

Occurrences: 2

Context: ...lassificationPipelineTests` will fail)         _, original_task, _ = PIPELINE_REGISTRY.check_task(alias)         ...

[View in documentation](test_pipelines_common.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...ny-random-distilbert", output_hidden_states=True, output_attentions=True         )         tokenizer = AutoTokenizer....

[View in documentation](test_pipelines_common.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...    "hf-internal-testing/tiny-random-distilbert", output_hidden_states=True, output_attentions=True         )         to...

[View in documentation](test_pipelines_common.py_docs.md)

### `pack`

Occurrences: 2

Context: ...pt_utils import PipelinePackIterator          def pack(item):             return {"id": item["id"] + 1, ...

[View in documentation](test_pipelines_common.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...s import sys import tempfile import unittest from pathlib import Path  import datasets from huggingface_hub...

[View in documentation](test_pipelines_common.py_docs.md)

### `pipe_dtype`

Occurrences: 4

Context: ...pipeline(task, torch_dtype=dtype)                 pipe_dtype = pipeline(task, dtype=dtype)                 # M...

[View in documentation](test_pipelines_common.py_docs.md)

### `pipe_torch_dtype`

Occurrences: 4

Context: ..., torch.bfloat16, torch.float32]:                 pipe_torch_dtype = pipeline(task, torch_dtype=dtype)              ...

[View in documentation](test_pipelines_common.py_docs.md)

### `pipeline_class`

Occurrences: 4

Context: ...del="hf-internal-testing/tiny-random-distilbert", pipeline_class=MyPipeline)          self.assertIsInstance(text_c...

[View in documentation](test_pipelines_common.py_docs.md)

### `pixel_values`

Occurrences: 3

Context: ...              "label": "label1",                 "pixel_values": torch.zeros((1, 3, 10, 10)),             },    ...

[View in documentation](test_pipelines_common.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...l(**model_inputs)         return outputs      def postprocess(self, model_outputs):         return model_output...

[View in documentation](test_pipelines_common.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...        return preprocess_kwargs, {}, {}      def preprocess(self, text, maybe_arg=2):         input_ids = sel...

[View in documentation](test_pipelines_common.py_docs.md)

### `preprocess_chunk`

Occurrences: 2

Context: ...t_utils import PipelineChunkIterator          def preprocess_chunk(n: int):             yield from range(n)         ...

[View in documentation](test_pipelines_common.py_docs.md)

### `preprocess_kwargs`

Occurrences: 3

Context: ...def _sanitize_parameters(self, **kwargs):         preprocess_kwargs = {}         if "maybe_arg" in kwargs:           ...

[View in documentation](test_pipelines_common.py_docs.md)

### `pt_model`

Occurrences: 3

Context: ...ine_class=PairClassificationPipeline,             pt_model=AutoModelForSequenceClassification if is_torch_av...

[View in documentation](test_pipelines_common.py_docs.md)

### `pt_utils`

Occurrences: 8

Context: ...ataset(self):         from transformers.pipelines.pt_utils import PipelineDataset          dummy_dataset = [...

[View in documentation](test_pipelines_common.py_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...               },             )             # use push_to_hub method to push the pipeline             classifie...

[View in documentation](test_pipelines_common.py_docs.md)

### `range`

Occurrences: 4

Context: ...):         def data(n: int):             for _ in range(n):                 yield "This is a test"       ...

[View in documentation](test_pipelines_common.py_docs.md)

### `register_pipeline`

Occurrences: 4

Context: ...logger_) as cm:                 PIPELINE_REGISTRY.register_pipeline(alias, PairClassificationPipeline)             se...

[View in documentation](test_pipelines_common.py_docs.md)

### `relevant_auto_classes`

Occurrences: 4

Context: ...the respective model         model = None         relevant_auto_classes = task_dict["pt"]          if len(relevant_auto_c...

[View in documentation](test_pipelines_common.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...   try:             delete_repo(token=cls._token, repo_id="test-dynamic-pipeline")         except HfHubHTTP...

[View in documentation](test_pipelines_common.py_docs.md)

### `repo_name`

Occurrences: 1

Context: ...used for         new_classifier.model.push_to_hub(repo_name=f"{USER}/test-pipeline-for-a-finetuned-model", to...

[View in documentation](test_pipelines_common.py_docs.md)

### `require_torch`

Occurrences: 35

Context: ...st,     is_staging_test,     nested_simplify,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_pipelines_common.py_docs.md)

### `require_torch_accelerator`

Occurrences: 4

Context: ...test,     nested_simplify,     require_torch,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,  ...

[View in documentation](test_pipelines_common.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 2

Context: ...require_torch,     require_torch_accelerator,     require_torch_multi_accelerator,     slow,     torch_device, ) from transformers....

[View in documentation](test_pipelines_common.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ..._arg=2):         input_ids = self.tokenizer(text, return_tensors="pt")         return input_ids      def _forward(...

[View in documentation](test_pipelines_common.py_docs.md)

### `return_timestamps`

Occurrences: 1

Context: ...ard = new_forward          for out in pipe(audio, return_timestamps="char", chunk_length_s=3, stride_length_s=[1, 1],...

[View in documentation](test_pipelines_common.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...pfile.TemporaryDirectory() as d:             pipe.save_pretrained(d)             path = Path(d)             newpipe...

[View in documentation](test_pipelines_common.py_docs.md)

### `second_text`

Occurrences: 3

Context: ...")         results = new_classifier("I hate you", second_text="I love you")         self.assertDictEqual(      ...

[View in documentation](test_pipelines_common.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ... "love", "hate", "you"]      @classmethod     def setUpClass(cls):         cls._token = TOKEN      @classmetho...

[View in documentation](test_pipelines_common.py_docs.md)

### `set_seed_fn`

Occurrences: 8

Context: ...formers.pipelines import SUPPORTED_TASKS          set_seed_fn = lambda: torch.manual_seed(0)  # noqa: E731     ...

[View in documentation](test_pipelines_common.py_docs.md)

### `set_verbosity_debug`

Occurrences: 1

Context: ..._warning_logs(self):         transformers_logging.set_verbosity_debug()         logger_ = transformers_logging.get_logg...

[View in documentation](test_pipelines_common.py_docs.md)

### `siddhana_slurp_entity_asr_train_asr_conformer_raw_en_word_valid`

Occurrences: 1

Context: ...   # Wrong framework             get_task("espnet/siddhana_slurp_entity_asr_train_asr_conformer_raw_en_word_valid.acc.ave_10best")      @require_torch     def test...

[View in documentation](test_pipelines_common.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...datasets from huggingface_hub import delete_repo, snapshot_download from huggingface_hub.errors import HfHubHTTPError...

[View in documentation](test_pipelines_common.py_docs.md)

### `speech_recognizer`

Occurrences: 2

Context: ...code_with_string_feature_extractor(self):         speech_recognizer = pipeline(             "automatic-speech-recogni...

[View in documentation](test_pipelines_common.py_docs.md)

### `stride_length_s`

Occurrences: 1

Context: ...udio, return_timestamps="char", chunk_length_s=3, stride_length_s=[1, 1], batch_size=1024):             pass       ...

[View in documentation](test_pipelines_common.py_docs.md)

### `supported_tasks`

Occurrences: 4

Context: ...          # restore             PIPELINE_REGISTRY.supported_tasks[alias] = original_task      def test_register_pip...

[View in documentation](test_pipelines_common.py_docs.md)

### `target_device`

Occurrences: 4

Context: ...6).to(             model_device         )         target_device = f"{torch_device}:0"         self.assertNotEqual...

[View in documentation](test_pipelines_common.py_docs.md)

### `task_def`

Occurrences: 5

Context: ...PELINE_REGISTRY.get_supported_tasks()          _, task_def, _ = PIPELINE_REGISTRY.check_task("custom-text-cl...

[View in documentation](test_pipelines_common.py_docs.md)

### `task_dict`

Occurrences: 5

Context: ...pelines import SUPPORTED_TASKS, pipeline          task_dict = SUPPORTED_TASKS[task]         # test to compare...

[View in documentation](test_pipelines_common.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...     cls._token = TOKEN      @classmethod     def tearDownClass(cls):         try:             delete_repo(token=...

[View in documentation](test_pipelines_common.py_docs.md)

### `tempfile`

Occurrences: 5

Context: ...ort gc import logging import os import sys import tempfile import unittest from pathlib import Path  import ...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_auto_model_pipeline_registration_from_local_dir`

Occurrences: 1

Context: ...ertIsNone(pipe.dtype)      @require_torch     def test_auto_model_pipeline_registration_from_local_dir(self):         with tempfile.TemporaryDirectory()...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_bc_torch_device`

Occurrences: 1

Context: ...pe("Hello")      @slow     @require_torch     def test_bc_torch_device(self):         import torch          from transfo...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_cached_pipeline_has_minimum_calls_to_head`

Occurrences: 1

Context: ...": 0.505}],         )      @require_torch     def test_cached_pipeline_has_minimum_calls_to_head(self):         # Make sure we have cached the pip...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_check_task`

Occurrences: 1

Context: ...tIsInstance(text_classifier, MyPipeline)      def test_check_task(self):         task = get_task("openai-community/...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_check_task_auto_inference`

Occurrences: 1

Context: ..."score": ANY(float)})      @require_torch     def test_check_task_auto_inference(self):         pipe = pipeline(model="hf-internal...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_chunk_pipeline_batching_single_file`

Occurrences: 1

Context: ...unter.total_calls, 1)      @require_torch     def test_chunk_pipeline_batching_single_file(self):         # Make sure we have cached the pip...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_custom_code_with_string_feature_extractor`

Occurrences: 1

Context: ...rt successful loading      @require_torch     def test_custom_code_with_string_feature_extractor(self):         speech_recognizer = pipeline(     ...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_custom_code_with_string_preprocessor`

Occurrences: 1

Context: ...rt successful loading      @require_torch     def test_custom_code_with_string_preprocessor(self):         mask_generator = pipeline(        ...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_custom_code_with_string_tokenizer`

Occurrences: 1

Context: ...tEqual(self.COUNT, 1)      @require_torch     def test_custom_code_with_string_tokenizer(self):         # This test checks for an edge cas...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_dtype_property`

Occurrences: 1

Context: ...ual(len(outputs), 20)      @require_torch     def test_dtype_property(self):         import torch          model_id = "...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_dynamic_pipeline`

Occurrences: 1

Context: ...text-classification"]      @require_torch     def test_dynamic_pipeline(self):         PIPELINE_REGISTRY.register_pipelin...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_iterator_data`

Occurrences: 1

Context: ...alid.acc.ave_10best")      @require_torch     def test_iterator_data(self):         def data(n: int):             for ...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_load_default_pipelines_pt`

Occurrences: 1

Context: ...et_device))      @slow     @require_torch     def test_load_default_pipelines_pt(self):         import torch          from transfo...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_load_default_pipelines_pt_table_qa`

Occurrences: 1

Context: ...rch_device)      @slow     @require_torch     def test_load_default_pipelines_pt_table_qa(self):         import torch          set_seed_fn ...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_module`

Occurrences: 1

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_pipeline import PairClassificationPipeline...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_module.custom_pipeline`

Occurrences: 1

Context: ...(__file__).parent.parent.parent / "utils"))  from test_module.custom_pipeline import PairClassificationPipeline  # noqa E402   ...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_accelerator`

Occurrences: 1

Context: ...uire_torch     @require_torch_accelerator     def test_pipeline_accelerator(self):         pipe = pipeline("text-generation",...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_accelerator_indexed`

Occurrences: 1

Context: ...uire_torch     @require_torch_accelerator     def test_pipeline_accelerator_indexed(self):         pipe = pipeline("text-generation",...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_batch_size_global`

Occurrences: 1

Context: ...assificationPipeline)      @require_torch     def test_pipeline_batch_size_global(self):         pipe = pipeline(model="hf-internal...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_batch_unbatch_iterator`

Occurrences: 1

Context: ...utputs, [2, 3, 4, 5])      @require_torch     def test_pipeline_batch_unbatch_iterator(self):         from transformers.pipelines.pt_uti...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_batch_unbatch_iterator_tensors`

Occurrences: 1

Context: ..."id": 4}, {"id": 5}])      @require_torch     def test_pipeline_batch_unbatch_iterator_tensors(self):         import torch          from transfo...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_chunk_iterator`

Occurrences: 1

Context: ...d": [[5]]}]         )      @require_torch     def test_pipeline_chunk_iterator(self):         from transformers.pipelines.pt_uti...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_dataset`

Occurrences: 1

Context: ...st(unittest.TestCase):     @require_torch     def test_pipeline_dataset(self):         from transformers.pipelines.pt_uti...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_device_not_equal_model_device`

Occurrences: 1

Context: ...er)      @require_torch_multi_accelerator     def test_pipeline_device_not_equal_model_device(self):         # Test when device ids are differe...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_image_padding`

Occurrences: 1

Context: ...          )         )      @require_torch     def test_pipeline_image_padding(self):         import torch          items = [   ...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_iteration`

Occurrences: 1

Context: ...st(unittest.TestCase):     @require_torch     def test_pipeline_iteration(self):         from torch.utils.data import Datas...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_iterator`

Occurrences: 1

Context: ...utputs, [2, 3, 4, 5])      @require_torch     def test_pipeline_iterator(self):         from transformers.pipelines.pt_uti...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_iterator_no_len`

Occurrences: 1

Context: ...utputs, [2, 3, 4, 5])      @require_torch     def test_pipeline_iterator_no_len(self):         from transformers.pipelines.pt_uti...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_negative_device`

Occurrences: 1

Context: ...: 2}, {"id": 3}, {"id": 4}, {"id": 5}]])      def test_pipeline_negative_device(self):         # To avoid regressing, pipeline us...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_no_device`

Occurrences: 1

Context: ...l_output)      @require_torch_accelerator     def test_pipeline_no_device(self):         # Test when no device is passed to...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_offset_mapping`

Occurrences: 1

Context: ...          )         )      @require_torch     def test_pipeline_offset_mapping(self):         import torch          items = [   ...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_override`

Occurrences: 1

Context: ...assificationPipeline)      @require_torch     def test_pipeline_override(self):         class MyPipeline(TextClassificatio...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_pack_iterator`

Occurrences: 1

Context: ...uts, [0, 1, 0, 1, 2])      @require_torch     def test_pipeline_pack_iterator(self):         from transformers.pipelines.pt_uti...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_pack_unbatch_iterator`

Occurrences: 1

Context: ...         ],         )      @require_torch     def test_pipeline_pack_unbatch_iterator(self):         from transformers.pipelines.pt_uti...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_padding`

Occurrences: 1

Context: ...st(unittest.TestCase):     @require_torch     def test_pipeline_padding(self):         import torch          items = [   ...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_pathlike`

Occurrences: 1

Context: ...pipe._num_workers, 1)      @require_torch     def test_pipeline_pathlike(self):         pipe = pipeline(model="hf-internal...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_predict`

Occurrences: 1

Context: ...elineScikitCompatTest(unittest.TestCase):     def test_pipeline_predict(self):         data = ["This is a test"]         ...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_transform`

Occurrences: 1

Context: ...ertEqual(expected_output, actual_output)      def test_pipeline_transform(self):         data = ["This is a test"]         ...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_pipeline_with_task_parameters_no_side_effects`

Occurrences: 1

Context: ...ssert successful load      @require_torch     def test_pipeline_with_task_parameters_no_side_effects(self):         """         Regression test: certa...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_push_to_hub_dynamic_pipeline`

Occurrences: 1

Context: ...  @unittest.skip("Broken, TODO @Yih-Dar")     def test_push_to_hub_dynamic_pipeline(self):         from transformers import BertConfi...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_register_pipeline`

Occurrences: 1

Context: ...Y.supported_tasks[alias] = original_task      def test_register_pipeline(self):         PIPELINE_REGISTRY.register_pipelin...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_unbatch_attentions_hidden_states`

Occurrences: 1

Context: ...ual(len(results), 10)      @require_torch     def test_unbatch_attentions_hidden_states(self):         model = DistilBertForSequenceClass...

[View in documentation](test_pipelines_common.py_docs.md)

### `test_warning_logs`

Occurrences: 1

Context: ...ss CustomPipelineTest(unittest.TestCase):     def test_warning_logs(self):         transformers_logging.set_verbosity...

[View in documentation](test_pipelines_common.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ines.base import Pipeline, _pad from transformers.testing_utils import (     TOKEN,     USER,     CaptureLogger, ...

[View in documentation](test_pipelines_common.py_docs.md)

### `text_classifier`

Occurrences: 10

Context: ... i):                 return self.data[i]          text_classifier = pipeline(task="text-classification", model="hf-...

[View in documentation](test_pipelines_common.py_docs.md)

### `text_generator`

Occurrences: 2

Context: ...com/huggingface/transformers/issues/31669         text_generator = pipeline(             "text-generation",       ...

[View in documentation](test_pipelines_common.py_docs.md)

### `text_pair`

Occurrences: 2

Context: ...")         results = old_classifier("I hate you", text_pair="I love you")         self.assertListEqual(      ...

[View in documentation](test_pipelines_common.py_docs.md)

### `tmp_dir`

Occurrences: 11

Context: ...f):         with tempfile.TemporaryDirectory() as tmp_dir:             snapshot_download("hf-internal-testi...

[View in documentation](test_pipelines_common.py_docs.md)

### `torch`

Occurrences: 49

Context: ...  def test_pipeline_iteration(self):         from torch.utils.data import Dataset          class MyDatase...

[View in documentation](test_pipelines_common.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...  def test_pipeline_iteration(self):         from torch.utils.data import Dataset          class MyDataset(Dataset):...

[View in documentation](test_pipelines_common.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...   require_torch_multi_accelerator,     slow,     torch_device, ) from transformers.utils import direct_transfor...

[View in documentation](test_pipelines_common.py_docs.md)

### `torch_dtype`

Occurrences: 2

Context: ...                pipe_torch_dtype = pipeline(task, torch_dtype=dtype)                 pipe_dtype = pipeline(task...

[View in documentation](test_pipelines_common.py_docs.md)

### `total_calls`

Occurrences: 1

Context: ...nter["HEAD"], 1)         self.assertEqual(counter.total_calls, 1)      @require_torch     def test_chunk_pipeli...

[View in documentation](test_pipelines_common.py_docs.md)

### `transformers`

Occurrences: 23

Context: ...uggingface_hub.errors import HfHubHTTPError  from transformers import (     AutomaticSpeechRecognitionPipeline, ...

[View in documentation](test_pipelines_common.py_docs.md)

### `transformers.pipelines`

Occurrences: 14

Context: ...     TextGenerationPipeline,     pipeline, ) from transformers.pipelines import PIPELINE_REGISTRY, get_task from transform...

[View in documentation](test_pipelines_common.py_docs.md)

### `transformers.pipelines.base`

Occurrences: 2

Context: ...pipelines import PIPELINE_REGISTRY, get_task from transformers.pipelines.base import Pipeline, _pad from transformers.testing_u...

[View in documentation](test_pipelines_common.py_docs.md)

### `transformers.pipelines.pt_utils`

Occurrences: 8

Context: ...    def test_pipeline_dataset(self):         from transformers.pipelines.pt_utils import PipelineDataset          dummy_dataset = [...

[View in documentation](test_pipelines_common.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...formers.pipelines.base import Pipeline, _pad from transformers.testing_utils import (     TOKEN,     USER,     CaptureLogger, ...

[View in documentation](test_pipelines_common.py_docs.md)

### `transformers.utils`

Occurrences: 2

Context: ...i_accelerator,     slow,     torch_device, ) from transformers.utils import direct_transformers_import, is_torch_avail...

[View in documentation](test_pipelines_common.py_docs.md)

### `transformers_logging`

Occurrences: 3

Context: ...ailable from transformers.utils import logging as transformers_logging   sys.path.append(str(Path(__file__).parent.paren...

[View in documentation](test_pipelines_common.py_docs.md)

### `transformers_module`

Occurrences: 1

Context: ...ribute classes of the processor form their names. transformers_module = direct_transformers_import(PATH_TO_TRANSFORMERS...

[View in documentation](test_pipelines_common.py_docs.md)

### `translation_en_to_de`

Occurrences: 1

Context: ...=AutoTokenizer.from_pretrained("t5-small"), task="translation_en_to_de")         self.assertTrue(model.config.num_beams ...

[View in documentation](test_pipelines_common.py_docs.md)

### `translation_pair`

Occurrences: 3

Context: ...sions = []             tasks = []             for translation_pair in task_dict["default"]:                 model_id...

[View in documentation](test_pipelines_common.py_docs.md)

### `trust_remote_code`

Occurrences: 13

Context: ...      pipe = pipeline("text-generation", tmp_dir, trust_remote_code=True)              self.assertIsInstance(pipe, Te...

[View in documentation](test_pipelines_common.py_docs.md)

### `unittest`

Occurrences: 8

Context: ...gging import os import sys import tempfile import unittest from pathlib import Path  import datasets from hu...

[View in documentation](test_pipelines_common.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...file.TemporaryDirectory() as tmp_dir:             vocab_file = os.path.join(tmp_dir, "vocab.txt")             ...

[View in documentation](test_pipelines_common.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...      )          config = BertConfig(             vocab_size=99, hidden_size=32, num_hidden_layers=5, num_atte...

[View in documentation](test_pipelines_common.py_docs.md)

### `vocab_tokens`

Occurrences: 2

Context: ...ass DynamicPipelineTester(unittest.TestCase):     vocab_tokens = ["[UNK]", "[CLS]", "[SEP]", "[PAD]", "[MASK]", ...

[View in documentation](test_pipelines_common.py_docs.md)

### `vocab_writer`

Occurrences: 2

Context: ...  with open(vocab_file, "w", encoding="utf-8") as vocab_writer:                 vocab_writer.write("".join([x + ...

[View in documentation](test_pipelines_common.py_docs.md)

