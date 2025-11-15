# Keywords: test_trainer_fsdp.py

**File**: `tests/trainer/test_trainer_fsdp.py`
**Keywords extracted**: 61

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...rs import (         AutoModelForCausalLM,         AutoTokenizer,         DataCollatorForSeq2Seq,         EvalPred...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `DummyTextDataset`

Occurrences: 2

Context: ...       Seq2SeqTrainingArguments,     )      class DummyTextDataset(torch.utils.data.Dataset[str]):         def __ini...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `EvalPrediction`

Occurrences: 2

Context: ...okenizer,         DataCollatorForSeq2Seq,         EvalPrediction,         GenerationConfig,         HfArgumentPars...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...llatorForSeq2Seq,         EvalPrediction,         GenerationConfig,         HfArgumentParser,         PreTrainedToke...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...EvalPrediction,         GenerationConfig,         HfArgumentParser,         PreTrainedTokenizerBase,         Seq2Seq...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 2

Context: ...nerationConfig,         HfArgumentParser,         PreTrainedTokenizerBase,         Seq2SeqTrainer,         Seq2SeqTrainingA...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `TestCasePlus`

Occurrences: 5

Context: ...able from transformers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `TestFSDPTrainer`

Occurrences: 1

Context: ...) -> str:             return self.data[i]   class TestFSDPTrainer(TestCasePlus):     @require_torch_multi_accelerat...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `TestFSDPTrainerFP8`

Occurrences: 1

Context: ...ould have caused an error in the sub-call   class TestFSDPTrainerFP8(TestCasePlus):     @require_torch_multi_accelerat...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `TestFSDPTrainerTorchCompile`

Occurrences: 1

Context: ...ould have caused an error in the sub-call   class TestFSDPTrainerTorchCompile(TestCasePlus):     @require_torch_multi_accelerat...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `TestFSDPTrainerWrap`

Occurrences: 1

Context: ...ould have caused an error in the sub-call   class TestFSDPTrainerWrap(TestCasePlus):     @require_torch_multi_accelerat...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...t:             return len(self.data)          def __getitem__(self, i: int) -> str:             return self.dat...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...taset(torch.utils.data.Dataset[str]):         def __init__(self, tokenizer: PreTrainedTokenizerBase) -> None...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...  item["labels"] = item["input_ids"]          def __len__(self) -> int:             return len(self.data)  ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `auto_find_batch_size`

Occurrences: 1

Context: ..."--report_to",             "none",             "--auto_find_batch_size",             "True",         ]         execute_s...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `backend_device_count`

Occurrences: 5

Context: ...mers.testing_utils import (     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_torch_dist...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...rained(pretrained_model_name).to(device)      def compute_metrics(p: EvalPrediction) -> dict[str, bool]:         re...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `data_collator`

Occurrences: 1

Context: ... model=model,         args=training_args,         data_collator=DataCollatorForSeq2Seq(tokenizer, model),        ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...d_model_name)     tokenizer.pad_token = tokenizer.eos_token     device = torch.device(torch.distributed.get_r...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `eval_dataset`

Occurrences: 1

Context: ...DataCollatorForSeq2Seq(tokenizer, model),         eval_dataset=DummyTextDataset(tokenizer),         compute_metr...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `execute_subprocess_async`

Occurrences: 5

Context: ...(     TestCasePlus,     backend_device_count,     execute_subprocess_async,     get_torch_dist_unique_port,     require_acce...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...g/tiny-random-gpt2"     tokenizer = AutoTokenizer.from_pretrained(pretrained_model_name)     tokenizer.pad_token = ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `fsdp_transformer_layer_cls_to_wrap`

Occurrences: 4

Context: ...kend_device_count(torch_device)}",             "--fsdp_transformer_layer_cls_to_wrap",             "GPT2Block",             f"{self.te...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...gs.predict_with_generate = True     training_args.generation_config = GenerationConfig(max_length=30)      pretrained...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 4

Context: ...def test_trainer(self):         output_dir = self.get_auto_remove_tmp_dir()         cmd = [             "accelerate",      ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `get_env`

Occurrences: 4

Context: ... ]         execute_subprocess_async(cmd, env=self.get_env())         # successful return here == success - ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `get_rank`

Occurrences: 1

Context: ...token     device = torch.device(torch.distributed.get_rank())     model = AutoModelForCausalLM.from_pretrain...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `get_torch_dist_unique_port`

Occurrences: 5

Context: ...d_device_count,     execute_subprocess_async,     get_torch_dist_unique_port,     require_accelerate,     require_fp8,     req...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...self.data:                 item["labels"] = item["input_ids"]          def __len__(self) -> int:             ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ons under the License.   from transformers import is_torch_available from transformers.testing_utils import (     Test...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `label_ids`

Occurrences: 1

Context: ...:         return {"accuracy": (p.predictions == p.label_ids).mean()}      trainer = Seq2SeqTrainer(         m...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `main_process_port`

Occurrences: 4

Context: ...launch",             "--use_fsdp",             "--main_process_port",             f"{get_torch_dist_unique_port()}", ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...raining_args.generation_config = GenerationConfig(max_length=30)      pretrained_model_name = "hf-internal-tes...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `mixed_precision`

Occurrences: 1

Context: ...kend_device_count(torch_device)}",             "--mixed_precision",             "fp8",             "--fsdp_transfor...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `num_processes`

Occurrences: 4

Context: ...f"{get_torch_dist_unique_port()}",             "--num_processes",             f"{backend_device_count(torch_devic...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `output_dir`

Occurrences: 12

Context: ...   @run_first     def test_trainer(self):         output_dir = self.get_auto_remove_tmp_dir()         cmd = [ ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...m_pretrained(pretrained_model_name)     tokenizer.pad_token = tokenizer.eos_token     device = torch.device(t...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...eqTrainingArguments,))     training_args = parser.parse_args_into_dataclasses()[0]     training_args.per_device_eval_batch_size...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 1

Context: ...arse_args_into_dataclasses()[0]     training_args.per_device_eval_batch_size = 1     training_args.predict_with_generate = Tru...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `predict_with_generate`

Occurrences: 1

Context: ....per_device_eval_batch_size = 1     training_args.predict_with_generate = True     training_args.generation_config = Gene...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `pretrained_model_name`

Occurrences: 3

Context: ...ion_config = GenerationConfig(max_length=30)      pretrained_model_name = "hf-internal-testing/tiny-random-gpt2"     toke...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `report_to`

Occurrences: 4

Context: ...dir",             f"{output_dir}",             "--report_to",             "none",         ]         execute_s...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `require_accelerate`

Occurrences: 5

Context: ...rocess_async,     get_torch_dist_unique_port,     require_accelerate,     require_fp8,     require_torch_multi_acceler...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `require_torch_multi_accelerator`

Occurrences: 5

Context: ...ort,     require_accelerate,     require_fp8,     require_torch_multi_accelerator,     run_first,     torch_device, )   if is_torch...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... for k, v in tokenizer(item, return_tensors="pt", return_attention_mask=True).items()}                 for item in data  ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     {k: v.squeeze(0) for k, v in tokenizer(item, return_tensors="pt", return_attention_mask=True).items()}       ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `run_first`

Occurrences: 5

Context: ...ire_fp8,     require_torch_multi_accelerator,     run_first,     torch_device, )   if is_torch_available():  ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `test_file_dir`

Occurrences: 4

Context: ...ap",             "GPT2Block",             f"{self.test_file_dir}/test_trainer_fsdp.py",             "--output_dir...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `test_trainer`

Occurrences: 4

Context: ...or     @require_accelerate     @run_first     def test_trainer(self):         output_dir = self.get_auto_remove_...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `test_trainer_fsdp`

Occurrences: 4

Context: ...  "GPT2Block",             f"{self.test_file_dir}/test_trainer_fsdp.py",             "--output_dir",             f"{o...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `torch`

Occurrences: 6

Context: ...h_device, )   if is_torch_available():     import torch     import torch.distributed     import torch.uti...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `torch.distributed`

Occurrences: 2

Context: ...is_torch_available():     import torch     import torch.distributed     import torch.utils.data      from transformer...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `torch.utils.data`

Occurrences: 2

Context: ...ort torch     import torch.distributed     import torch.utils.data      from transformers import (         AutoModel...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `torch_compile_mode`

Occurrences: 1

Context: ...t_file_dir}/test_trainer_fsdp.py",             "--torch_compile_mode",             "default",             "--output_di...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...quire_torch_multi_accelerator,     run_first,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `training_args`

Occurrences: 5

Context: ...HfArgumentParser((Seq2SeqTrainingArguments,))     training_args = parser.parse_args_into_dataclasses()[0]     tra...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...sions and # limitations under the License.   from transformers import is_torch_available from transformers.testi...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     TestCasePlus,     backend_device_cou...

[View in documentation](test_trainer_fsdp.py_docs.md)

### `use_fsdp`

Occurrences: 4

Context: ...accelerate",             "launch",             "--use_fsdp",             "--main_process_port",             ...

[View in documentation](test_trainer_fsdp.py_docs.md)

