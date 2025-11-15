# Keywords: test_pytorch_examples.py

**File**: `examples/pytorch/test_pytorch_examples.py`
**Keywords extracted**: 128

---

## Keyword Index

### `CaptureLogger`

Occurrences: 2

Context: ...ning from transformers.testing_utils import (     CaptureLogger,     TestCasePlus,     backend_device_count,     ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `ExamplesTests`

Occurrences: 1

Context: ...stdout) logger.addHandler(stream_handler)   class ExamplesTests(TestCasePlus):     def test_run_glue(self):      ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 HuggingFace Inc.. # # Licensed under the Apache License, Vers...

[View in documentation](test_pytorch_examples.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...}")     return results   stream_handler = logging.StreamHandler(sys.stdout) logger.addHandler(stream_handler)   c...

[View in documentation](test_pytorch_examples.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...ers.testing_utils import (     CaptureLogger,     TestCasePlus,     backend_device_count,     is_torch_fp16_avai...

[View in documentation](test_pytorch_examples.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...   results = json.load(f)     else:         raise ValueError(f"can't find {path}")     return results   stream...

[View in documentation](test_pytorch_examples.py_docs.md)

### `ViTMAEForPreTraining`

Occurrences: 2

Context: ...ttest.mock import patch  from transformers import ViTMAEForPreTraining, Wav2Vec2ForPreTraining from transformers.testing...

[View in documentation](test_pytorch_examples.py_docs.md)

### `all_results`

Occurrences: 1

Context: ...results = {}     path = os.path.join(output_dir, "all_results.json")     if os.path.exists(path):         with ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `answer_column`

Occurrences: 1

Context: ...         --question_column question             --answer_column answers             --version_2_with_negative    ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `audio_column_name`

Occurrences: 1

Context: ...             --eval_split_name test             --audio_column_name audio             --label_column_name label      ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `backend_device_count`

Occurrences: 3

Context: ...import (     CaptureLogger,     TestCasePlus,     backend_device_count,     is_torch_fp16_available_on_device,     slow,...

[View in documentation](test_pytorch_examples.py_docs.md)

### `block_size`

Occurrences: 1

Context: ...   --do_train             --do_eval             --block_size 128             --per_device_train_batch_size 5  ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `cats_vs_dogs_sample`

Occurrences: 2

Context: ...1k             --dataset_name hf-internal-testing/cats_vs_dogs_sample             --do_train             --do_eval     ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `config_overrides`

Occurrences: 2

Context: ...n_clm_config_overrides(self):         # test that config_overrides works, despite the misleading dumps of default un...

[View in documentation](test_pytorch_examples.py_docs.md)

### `context_column`

Occurrences: 1

Context: ...del_name_or_path google-t5/t5-small             --context_column context             --question_column question   ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `dataloader_num_workers`

Occurrences: 2

Context: ...      --remove_unused_columns False             --dataloader_num_workers 16             --metric_for_best_model accuracy  ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `dataset_config_name`

Occurrences: 4

Context: ...ernal-testing/librispeech_asr_dummy             --dataset_config_name clean             --train_split_name validation  ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `dataset_config_names`

Occurrences: 1

Context: ...ernal-testing/librispeech_asr_dummy             --dataset_config_names clean             --dataset_split_names validatio...

[View in documentation](test_pytorch_examples.py_docs.md)

### `dataset_name`

Occurrences: 10

Context: ...h google/vit-base-patch16-224-in21k             --dataset_name hf-internal-testing/cats_vs_dogs_sample          ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `dataset_split_names`

Occurrences: 1

Context: ...       --dataset_config_names clean             --dataset_split_names validation             --learning_rate 1e-4      ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `do_eval`

Occurrences: 18

Context: ...MRPC/dev.csv             --do_train             --do_eval             --per_device_train_batch_size=2      ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `do_reduce_labels`

Occurrences: 1

Context: ...-dataset_name qubvel-hf/ade20k-nano             --do_reduce_labels             --image_height 256             --imag...

[View in documentation](test_pytorch_examples.py_docs.md)

### `do_train`

Occurrences: 18

Context: ...fixtures/tests_samples/MRPC/dev.csv             --do_train             --do_eval             --per_device_tr...

[View in documentation](test_pytorch_examples.py_docs.md)

### `drop_last`

Occurrences: 1

Context: ... enough batches to train the model + would need a drop_last to work.             return          if torch_dev...

[View in documentation](test_pytorch_examples.py_docs.md)

### `eval_accuracy`

Occurrences: 4

Context: ..._dir)             self.assertGreaterEqual(result["eval_accuracy"], 0.75)      def test_run_clm(self):         tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `eval_bleu`

Occurrences: 1

Context: ..._dir)             self.assertGreaterEqual(result["eval_bleu"], 30)      @slow     def test_run_image_classifi...

[View in documentation](test_pytorch_examples.py_docs.md)

### `eval_do_concat_batches`

Occurrences: 1

Context: ...      --remove_unused_columns False             --eval_do_concat_batches False             --max_steps 10             --le...

[View in documentation](test_pytorch_examples.py_docs.md)

### `eval_exact`

Occurrences: 2

Context: ..., 30)             self.assertGreaterEqual(result["eval_exact"], 30)      def test_run_squad_seq2seq(self):    ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `eval_loss`

Occurrences: 5

Context: ...racy"], 0.75)             self.assertLess(result["eval_loss"], 0.5)      def test_run_squad(self):         tm...

[View in documentation](test_pytorch_examples.py_docs.md)

### `eval_overall_accuracy`

Occurrences: 1

Context: ..._dir)             self.assertGreaterEqual(result["eval_overall_accuracy"], 0.1)      @slow     @patch.dict(os.environ, {"...

[View in documentation](test_pytorch_examples.py_docs.md)

### `eval_split_name`

Occurrences: 4

Context: ...      --train_split_name validation             --eval_split_name validation             --do_train             --d...

[View in documentation](test_pytorch_examples.py_docs.md)

### `eval_strategy`

Occurrences: 1

Context: ..._batch_size 1             --do_eval             --eval_strategy epoch             --seed 32         """.split()  ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...main()             model = Wav2Vec2ForPreTraining.from_pretrained(tmp_dir)             self.assertIsNotNone(model) ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 20

Context: ...  def test_run_glue(self):         tmp_dir = self.get_auto_remove_tmp_dir()         testargs = f"""             run_glue.py...

[View in documentation](test_pytorch_examples.py_docs.md)

### `get_results`

Occurrences: 18

Context: ...ogging.DEBUG)  logger = logging.getLogger()   def get_results(output_dir):     results = {}     path = os.path....

[View in documentation](test_pytorch_examples.py_docs.md)

### `image_height`

Occurrences: 1

Context: ...nano             --do_reduce_labels             --image_height 256             --image_width 256             --d...

[View in documentation](test_pytorch_examples.py_docs.md)

### `image_width`

Occurrences: 1

Context: ...bels             --image_height 256             --image_width 256             --do_train             --num_trai...

[View in documentation](test_pytorch_examples.py_docs.md)

### `json`

Occurrences: 15

Context: ...ons and # limitations under the License.   import json import logging import os import sys from unittest...

[View in documentation](test_pytorch_examples.py_docs.md)

### `label_column_name`

Occurrences: 2

Context: ...val_split 0.1             --seed 42             --label_column_name labels         """.split()          if is_torch_f...

[View in documentation](test_pytorch_examples.py_docs.md)

### `learning_rate`

Occurrences: 17

Context: ...     --per_device_eval_batch_size=1             --learning_rate=1e-4             --max_steps=10             --war...

[View in documentation](test_pytorch_examples.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 4

Context: ...c2             --dataset_name hf-internal-testing/librispeech_asr_dummy             --dataset_config_name clean          ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `logging`

Occurrences: 5

Context: ...mitations under the License.   import json import logging import os import sys from unittest.mock import pa...

[View in documentation](test_pytorch_examples.py_docs.md)

### `lr_scheduler_type`

Occurrences: 1

Context: ... 1             --learning_rate 1e-5             --lr_scheduler_type constant             --per_device_train_batch_siz...

[View in documentation](test_pytorch_examples.py_docs.md)

### `max_seq_length`

Occurrences: 1

Context: ...armup_steps=2             --seed=42             --max_seq_length=128             """.split()          if is_torch_...

[View in documentation](test_pytorch_examples.py_docs.md)

### `max_source_length`

Occurrences: 1

Context: ..._XX             --target_lang ro_RO             --max_source_length 512         """.split()          with patch.objec...

[View in documentation](test_pytorch_examples.py_docs.md)

### `max_steps`

Occurrences: 14

Context: ...=1             --learning_rate=1e-4             --max_steps=10             --warmup_steps=2             --see...

[View in documentation](test_pytorch_examples.py_docs.md)

### `max_train_steps`

Occurrences: 1

Context: ...     --preprocessing_num_workers 16             --max_train_steps 2             --validation_split_percentage 5    ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `metric_for_best_model`

Occurrences: 2

Context: ...        --dataloader_num_workers 16             --metric_for_best_model accuracy             --max_steps 10             -...

[View in documentation](test_pytorch_examples.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...   testargs.append("--fp16")          model_type, model_name = (             "--model_type=gpt2",             ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `model_name_or_path`

Occurrences: 18

Context: ...args = f"""             run_glue.py             --model_name_or_path distilbert/distilbert-base-uncased             --...

[View in documentation](test_pytorch_examples.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...targs = f"""             run_clm.py             --model_type gpt2             --tokenizer_name openai-communit...

[View in documentation](test_pytorch_examples.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...tput_dir {tmp_dir}             --config_overrides n_embd=10,n_head=2             """.split()          if t...

[View in documentation](test_pytorch_examples.py_docs.md)

### `n_head`

Occurrences: 2

Context: ...tmp_dir}             --config_overrides n_embd=10,n_head=2             """.split()          if torch_devic...

[View in documentation](test_pytorch_examples.py_docs.md)

### `num_train_epochs`

Occurrences: 5

Context: ...     --per_device_eval_batch_size 5             --num_train_epochs 2             --output_dir {tmp_dir}             ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `output_dir`

Occurrences: 22

Context: ...)  logger = logging.getLogger()   def get_results(output_dir):     results = {}     path = os.path.join(output...

[View in documentation](test_pytorch_examples.py_docs.md)

### `patch`

Occurrences: 24

Context: ...ng import os import sys from unittest.mock import patch  from transformers import ViTMAEForPreTraining, W...

[View in documentation](test_pytorch_examples.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 18

Context: ...    --per_device_train_batch_size=2             --per_device_eval_batch_size=1             --learning_rate=1e-4             --...

[View in documentation](test_pytorch_examples.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 18

Context: ...   --do_train             --do_eval             --per_device_train_batch_size=2             --per_device_eval_batch_size=1     ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `predict_with_generate`

Occurrences: 3

Context: ...     --per_device_eval_batch_size=1             --predict_with_generate         """.split()          with patch.object(sy...

[View in documentation](test_pytorch_examples.py_docs.md)

### `prediction_loss_only`

Occurrences: 1

Context: ...   --do_train             --do_eval             --prediction_loss_only             --num_train_epochs=1         """.spli...

[View in documentation](test_pytorch_examples.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 4

Context: ...      --remove_unused_columns False             --preprocessing_num_workers 16             --max_steps 10             --seed ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `question_column`

Occurrences: 1

Context: ...           --context_column context             --question_column question             --answer_column answers     ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `remove_unused_columns`

Occurrences: 8

Context: ...     --per_device_eval_batch_size 1             --remove_unused_columns False             --dataloader_num_workers 16    ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_audio_classification`

Occurrences: 3

Context: ...d(SRC_DIRS)   if SRC_DIRS is not None:     import run_audio_classification     import run_clm     import run_generation     ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_clm`

Occurrences: 6

Context: ...e:     import run_audio_classification     import run_clm     import run_generation     import run_glue    ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_generation`

Occurrences: 3

Context: ...udio_classification     import run_clm     import run_generation     import run_glue     import run_image_classifi...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_glue`

Occurrences: 3

Context: ...port run_clm     import run_generation     import run_glue     import run_image_classification     import ru...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_image_classification`

Occurrences: 3

Context: ...ort run_generation     import run_glue     import run_image_classification     import run_instance_segmentation     import r...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_instance_segmentation`

Occurrences: 3

Context: ...ue     import run_image_classification     import run_instance_segmentation     import run_mae     import run_mlm     import ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_mae`

Occurrences: 3

Context: ...n     import run_instance_segmentation     import run_mae     import run_mlm     import run_ner     import ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_mlm`

Occurrences: 3

Context: ...stance_segmentation     import run_mae     import run_mlm     import run_ner     import run_object_detectio...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_ner`

Occurrences: 3

Context: ...     import run_mae     import run_mlm     import run_ner     import run_object_detection     import run_qa...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_object_detection`

Occurrences: 3

Context: ...     import run_mlm     import run_ner     import run_object_detection     import run_qa as run_squad     import run_sem...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_qa`

Occurrences: 2

Context: ...un_ner     import run_object_detection     import run_qa as run_squad     import run_semantic_segmentation...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_semantic_segmentation`

Occurrences: 3

Context: ...tection     import run_qa as run_squad     import run_semantic_segmentation     import run_seq2seq_qa as run_squad_seq2seq   ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_seq2seq_qa`

Occurrences: 2

Context: ...d     import run_semantic_segmentation     import run_seq2seq_qa as run_squad_seq2seq     import run_speech_recogn...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_speech_recognition_ctc`

Occurrences: 3

Context: ...rt run_seq2seq_qa as run_squad_seq2seq     import run_speech_recognition_ctc     import run_speech_recognition_ctc_adapter    ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_speech_recognition_ctc_adapter`

Occurrences: 3

Context: ...     import run_speech_recognition_ctc     import run_speech_recognition_ctc_adapter     import run_speech_recognition_seq2seq     imp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_speech_recognition_seq2seq`

Occurrences: 3

Context: ...ort run_speech_recognition_ctc_adapter     import run_speech_recognition_seq2seq     import run_summarization     import run_swag ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_squad`

Occurrences: 2

Context: ... import run_object_detection     import run_qa as run_squad     import run_semantic_segmentation     import r...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_summarization`

Occurrences: 3

Context: ... import run_speech_recognition_seq2seq     import run_summarization     import run_swag     import run_translation   ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_swag`

Occurrences: 3

Context: ...n_seq2seq     import run_summarization     import run_swag     import run_translation     import run_wav2vec...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_translation`

Occurrences: 3

Context: ... run_summarization     import run_swag     import run_translation     import run_wav2vec2_pretraining_no_trainer   ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `run_wav2vec2_pretraining_no_trainer`

Occurrences: 3

Context: ...rt run_swag     import run_translation     import run_wav2vec2_pretraining_no_trainer   logging.basicConfig(level=logging.DEBUG)  logge...

[View in documentation](test_pytorch_examples.py_docs.md)

### `sample_text`

Occurrences: 5

Context: ...tilgpt2             --train_file ./tests/fixtures/sample_text.txt             --validation_file ./tests/fixture...

[View in documentation](test_pytorch_examples.py_docs.md)

### `source_lang`

Occurrences: 2

Context: ... sshleifer/student_marian_en_ro_6_1             --source_lang en             --target_lang ro             --tra...

[View in documentation](test_pytorch_examples.py_docs.md)

### `stream_handler`

Occurrences: 2

Context: ...eError(f"can't find {path}")     return results   stream_handler = logging.StreamHandler(sys.stdout) logger.addHan...

[View in documentation](test_pytorch_examples.py_docs.md)

### `superb_demo`

Occurrences: 1

Context: ...andom-wav2vec2             --dataset_name anton-l/superb_demo             --dataset_config_name ks             ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `target_lang`

Occurrences: 2

Context: ...ro_6_1             --source_lang en             --target_lang ro             --train_file tests/fixtures/tests_...

[View in documentation](test_pytorch_examples.py_docs.md)

### `target_language`

Occurrences: 1

Context: ...rkers 16             --max_steps 10             --target_language tur             --seed 42         """.split()    ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_generation`

Occurrences: 1

Context: ...eaterEqual(result["eval_accuracy"], 0.8)      def test_generation(self):         testargs = ["run_generation.py", "...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_map`

Occurrences: 2

Context: ..._dir)             self.assertGreaterEqual(result["test_map"], 0.1)      @slow     @patch.dict(os.environ, {"...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_audio_classification`

Occurrences: 1

Context: ...sult["eval_loss"], result["train_loss"])      def test_run_audio_classification(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_clm`

Occurrences: 1

Context: ...aterEqual(result["eval_accuracy"], 0.75)      def test_run_clm(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_clm_config_overrides`

Occurrences: 1

Context: ...lf.assertLess(result["perplexity"], 100)      def test_run_clm_config_overrides(self):         # test that config_overrides works...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_glue`

Occurrences: 1

Context: ...ler)   class ExamplesTests(TestCasePlus):     def test_run_glue(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_image_classification`

Occurrences: 1

Context: ...Equal(result["eval_bleu"], 30)      @slow     def test_run_image_classification(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_instance_segmentation`

Occurrences: 1

Context: ...t(os.environ, {"WANDB_DISABLED": "true"})     def test_run_instance_segmentation(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_mlm`

Occurrences: 1

Context: ...    self.assertIn('"n_head": 2', cl.out)      def test_run_mlm(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_ner`

Occurrences: 1

Context: ...elf.assertLess(result["perplexity"], 42)      def test_run_ner(self):         # with so little data distributed ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_object_detection`

Occurrences: 1

Context: ...t(os.environ, {"WANDB_DISABLED": "true"})     def test_run_object_detection(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_semantic_segmentation`

Occurrences: 1

Context: ...   self.assertIsNotNone(model)      @slow     def test_run_semantic_segmentation(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_speech_recognition_ctc`

Occurrences: 1

Context: ...(result["eval_accuracy"], 0.8)      @slow     def test_run_speech_recognition_ctc(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_speech_recognition_ctc_adapter`

Occurrences: 1

Context: ...sult["eval_loss"], result["train_loss"])      def test_run_speech_recognition_ctc_adapter(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_speech_recognition_seq2seq`

Occurrences: 1

Context: ...sult["eval_loss"], result["train_loss"])      def test_run_speech_recognition_seq2seq(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_squad`

Occurrences: 1

Context: ...elf.assertLess(result["eval_loss"], 0.5)      def test_run_squad(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_squad_seq2seq`

Occurrences: 1

Context: ...rtGreaterEqual(result["eval_exact"], 30)      def test_run_squad_seq2seq(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_summarization`

Occurrences: 1

Context: ...eaterEqual(len(result[0]), 10)      @slow     def test_run_summarization(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_swag`

Occurrences: 1

Context: ...rtGreaterEqual(result["eval_exact"], 30)      def test_run_swag(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_translation`

Occurrences: 1

Context: ...l(result["eval_rougeLsum"], 7)      @slow     def test_run_translation(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_vit_mae_pretraining`

Occurrences: 1

Context: ...             self.assertIsNotNone(model)      def test_run_vit_mae_pretraining(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `test_run_wav2vec2_pretraining`

Occurrences: 1

Context: ...sult["eval_loss"], result["train_loss"])      def test_run_wav2vec2_pretraining(self):         tmp_dir = self.get_auto_remove_tmp...

[View in documentation](test_pytorch_examples.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...raining, Wav2Vec2ForPreTraining from transformers.testing_utils import (     CaptureLogger,     TestCasePlus,    ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `tests_samples`

Occurrences: 14

Context: ...mp_dir}             --train_file ./tests/fixtures/tests_samples/MRPC/train.csv             --validation_file ./te...

[View in documentation](test_pytorch_examples.py_docs.md)

### `tmp_dir`

Occurrences: 60

Context: ...stCasePlus):     def test_run_glue(self):         tmp_dir = self.get_auto_remove_tmp_dir()         testargs...

[View in documentation](test_pytorch_examples.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...lm.py             --model_type gpt2             --tokenizer_name openai-community/gpt2             --train_file ./...

[View in documentation](test_pytorch_examples.py_docs.md)

### `torch_device`

Occurrences: 18

Context: ... is_torch_fp16_available_on_device,     slow,     torch_device, )   SRC_DIRS = [     os.path.join(os.path.dirnam...

[View in documentation](test_pytorch_examples.py_docs.md)

### `train_file`

Occurrences: 10

Context: ...             --output_dir {tmp_dir}             --train_file ./tests/fixtures/tests_samples/MRPC/train.csv    ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `train_loss`

Occurrences: 4

Context: ...     self.assertLess(result["eval_loss"], result["train_loss"])      def test_run_speech_recognition_ctc_adapt...

[View in documentation](test_pytorch_examples.py_docs.md)

### `train_split_name`

Occurrences: 4

Context: ...        --dataset_config_name clean             --train_split_name validation             --eval_split_name validati...

[View in documentation](test_pytorch_examples.py_docs.md)

### `train_val_split`

Occurrences: 2

Context: ...accuracy             --max_steps 10             --train_val_split 0.1             --seed 42             --label_col...

[View in documentation](test_pytorch_examples.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... import sys from unittest.mock import patch  from transformers import ViTMAEForPreTraining, Wav2Vec2ForPreTraini...

[View in documentation](test_pytorch_examples.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ViTMAEForPreTraining, Wav2Vec2ForPreTraining from transformers.testing_utils import (     CaptureLogger,     TestCasePlus,    ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...ort json import logging import os import sys from unittest.mock import patch  from transformers import ViTMAEForP...

[View in documentation](test_pytorch_examples.py_docs.md)

### `use_cpu`

Occurrences: 4

Context: ...h_device == "cpu":             testargs.append("--use_cpu")          with patch.object(sys, "argv", testarg...

[View in documentation](test_pytorch_examples.py_docs.md)

### `validation_file`

Occurrences: 9

Context: ...xtures/tests_samples/MRPC/train.csv             --validation_file ./tests/fixtures/tests_samples/MRPC/dev.csv      ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `validation_split_percentage`

Occurrences: 1

Context: ... 16             --max_train_steps 2             --validation_split_percentage 5             --seed 42         """.split()      ...

[View in documentation](test_pytorch_examples.py_docs.md)

### `warmup_steps`

Occurrences: 7

Context: ...ate=1e-4             --max_steps=10             --warmup_steps=2             --seed=42             --max_seq_len...

[View in documentation](test_pytorch_examples.py_docs.md)

