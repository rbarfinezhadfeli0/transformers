# Keywords: test_trainer_seq2seq.py

**File**: `tests/trainer/test_trainer_seq2seq.py`
**Keywords extracted**: 81

---

## Keyword Index

### `BertTokenizer`

Occurrences: 2

Context: ...nsformers import (     AutoModelForSeq2SeqLM,     BertTokenizer,     DataCollatorForSeq2Seq,     EncoderDecoderMo...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 2

Context: ...   BertTokenizer,     DataCollatorForSeq2Seq,     EncoderDecoderModel,     GenerationConfig,     Seq2SeqTrainer,     Se...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `GenerationConfig`

Occurrences: 3

Context: ...aCollatorForSeq2Seq,     EncoderDecoderModel,     GenerationConfig,     Seq2SeqTrainer,     Seq2SeqTrainingArguments...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `Seq2seqTrainerTester`

Occurrences: 1

Context: ...   import datasets   @require_sentencepiece class Seq2seqTrainerTester(TestCasePlus):     @slow     @require_torch     d...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...kenizer, ) from transformers.testing_utils import TestCasePlus, require_sentencepiece, require_torch, slow from ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...o="none"         )         with self.assertRaises(ValueError) as exc:             _ = Seq2SeqTrainer(         ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `_compute_metrics`

Occurrences: 2

Context: ...input_ids)              return batch          def _compute_metrics(pred):             labels_ids = pred.label_ids   ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `_map_to_encoder_decoder_inputs`

Occurrences: 3

Context: ...t(range(16))          batch_size = 4          def _map_to_encoder_decoder_inputs(batch):             # Tokenizer will automaticall...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...input_ids"] = inputs.input_ids             batch["attention_mask"] = inputs.attention_mask              batch["dec...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...kens are removed             pred_str = tokenizer.batch_decode(pred_ids, skip_special_tokens=True)             l...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ..._dataset = val_dataset.select(range(16))          batch_size = 4          def _map_to_encoder_decoder_inputs(b...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ...eration_config.decoder_start_token_id = tokenizer.cls_token_id         bert2bert.config.max_length = 128        ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `cnn_dailymail`

Occurrences: 2

Context: ...    train_dataset = datasets.load_dataset("abisee/cnn_dailymail", "3.0.0", split="train[:1%]")         val_datase...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...bert,             args=training_args,             compute_metrics=_compute_metrics,             train_dataset=train...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `data_collator`

Occurrences: 6

Context: ...zer.from_pretrained("google-t5/t5-small")         data_collator = DataCollatorForSeq2Seq(tokenizer, model=model, ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `dataset_len`

Occurrences: 3

Context: ...ve_columns=[INPUT_COLUMN, TARGET_COLUMN])         dataset_len = len(prepared_dataset)  # 38          for num_re...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `datasets`

Occurrences: 4

Context: ...vailable   if is_datasets_available():     import datasets   @require_sentencepiece class Seq2seqTrainerTest...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `decoder_attention_mask`

Occurrences: 3

Context: ... batch["labels"]             ]             batch["decoder_attention_mask"] = outputs.attention_mask              assert al...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `decoder_input_ids`

Occurrences: 3

Context: ...ask"] = inputs.attention_mask              batch["decoder_input_ids"] = outputs.input_ids             batch["labels"]...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ....sep_token_id         bert2bert.generation_config.decoder_start_token_id = tokenizer.cls_token_id         bert2bert.config...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `do_eval`

Occurrences: 1

Context: ...y="steps",             do_train=True,             do_eval=True,             warmup_steps=0,             eva...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...="longest")         gen_config = GenerationConfig(do_sample=False, top_p=0.9)  # bad: top_p is not compatible...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `do_train`

Occurrences: 1

Context: ...e,             eval_strategy="steps",             do_train=True,             do_eval=True,             warmu...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...2bert.config.encoder.vocab_size         tokenizer.eos_token_id = tokenizer.sep_token_id         bert2bert.genera...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `eval_dataset`

Occurrences: 2

Context: ...         train_dataset=train_dataset,             eval_dataset=val_dataset,             processing_class=tokeniz...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `eval_samples`

Occurrences: 2

Context: ...on_config=gen_config)             assert metrics["eval_samples"] == dataset_len * num_return_sequences, (       ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `eval_steps`

Occurrences: 1

Context: ...val=True,             warmup_steps=0,             eval_steps=2,             logging_steps=2,             repor...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `eval_strategy`

Occurrences: 1

Context: ...          predict_with_generate=True,             eval_strategy="steps",             do_train=True,             d...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `from_encoder_decoder_pretrained`

Occurrences: 1

Context: ...rt(self):         bert2bert = EncoderDecoderModel.from_encoder_decoder_pretrained("prajjwal1/bert-tiny", "prajjwal1/bert-tiny")    ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...al1/bert-tiny")         tokenizer = BertTokenizer.from_pretrained("google-bert/bert-base-uncased")          bert2be...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `gather_for_metrics`

Occurrences: 1

Context: ...g that `accelerator.gather()` is used instead of `gather_for_metrics`         INPUT_COLUMN = "question"         TARGET...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `gen_config`

Occurrences: 5

Context: ..., return_tensors="pt", padding="longest")         gen_config = GenerationConfig.from_pretrained(             "...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `generation_config`

Occurrences: 3

Context: ...ken_id = tokenizer.sep_token_id         bert2bert.generation_config.decoder_start_token_id = tokenizer.cls_token_id  ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `get_auto_remove_tmp_dir`

Occurrences: 1

Context: ..., "labels"],         )          output_dir = self.get_auto_remove_tmp_dir()          training_args = Seq2SeqTrainingArgumen...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...uncation=True, max_length=128)             batch["input_ids"] = inputs.input_ids             batch["attention...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `is_datasets_available`

Occurrences: 2

Context: ...equire_torch, slow from transformers.utils import is_datasets_available   if is_datasets_available():     import datasets...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `label_ids`

Occurrences: 1

Context: ...pute_metrics(pred):             labels_ids = pred.label_ids             pred_ids = pred.predictions          ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `label_str`

Occurrences: 2

Context: ...e(pred_ids, skip_special_tokens=True)             label_str = tokenizer.batch_decode(labels_ids, skip_special...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `labels_ids`

Occurrences: 2

Context: ...          def _compute_metrics(pred):             labels_ids = pred.label_ids             pred_ids = pred.pred...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...ax_length = 128          train_dataset = datasets.load_dataset("abisee/cnn_dailymail", "3.0.0", split="train[:1%...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `logging_steps`

Occurrences: 1

Context: ...up_steps=0,             eval_steps=2,             logging_steps=2,             report_to="none",         )       ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `max_length`

Occurrences: 8

Context: ...= tokenizer.cls_token_id         bert2bert.config.max_length = 128          train_dataset = datasets.load_data...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...e-t5/t5-small", max_length=None, min_length=None, max_new_tokens=256, min_new_tokens=1, num_beams=5         )     ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...           "google-t5/t5-small", max_length=None, min_length=None, max_new_tokens=256, min_new_tokens=1, num_b...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `min_new_tokens`

Occurrences: 1

Context: ...length=None, min_length=None, max_new_tokens=256, min_new_tokens=1, num_beams=5         )          training_args =...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...   targets = examples[TARGET_COLUMN]              model_inputs = tokenizer(inputs, max_length=MAX_INPUT_LENGTH, ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...ength=None, max_new_tokens=256, min_new_tokens=1, num_beams=5         )          training_args = Seq2SeqTrain...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `num_return_sequences`

Occurrences: 6

Context: ...the number of generated sequences is correct when num_return_sequences > 1         # and essentially ensuring that `acce...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...er_attention_mask", "labels"],         )          output_dir = self.get_auto_remove_tmp_dir()          trainin...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...] = [                 [-100 if token == tokenizer.pad_token_id else token for token in labels] for labels in bat...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 1

Context: ...r_device_train_batch_size=batch_size,             per_device_eval_batch_size=batch_size,             predict_with_generate=Tru...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...s(             output_dir=output_dir,             per_device_train_batch_size=batch_size,             per_device_eval_batch_siz...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `pred_ids`

Occurrences: 2

Context: ...          labels_ids = pred.label_ids             pred_ids = pred.predictions              # all unnecessary...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `pred_str`

Occurrences: 4

Context: ... # all unnecessary tokens are removed             pred_str = tokenizer.batch_decode(pred_ids, skip_special_t...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `predict_with_generate`

Occurrences: 3

Context: ...er_device_eval_batch_size=batch_size,             predict_with_generate=True,             eval_strategy="steps",         ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `prepare_data`

Occurrences: 2

Context: ..."samples": x[0].shape[0]},         )          def prepare_data(examples):             # Remove pairs where at le...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `prepared_dataset`

Occurrences: 3

Context: ...t_ids"]              return model_inputs          prepared_dataset = dataset.map(prepare_data, batched=True, remove_...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `processing_class`

Occurrences: 3

Context: ...            eval_dataset=val_dataset,             processing_class=tokenizer,         )          # start training   ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `remove_columns`

Occurrences: 3

Context: ...e,             batch_size=batch_size,             remove_columns=["article", "highlights"],         )         trai...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `report_to`

Occurrences: 3

Context: ...steps=2,             logging_steps=2,             report_to="none",         )          # instantiate trainer ...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `require_sentencepiece`

Occurrences: 2

Context: ...m transformers.testing_utils import TestCasePlus, require_sentencepiece, require_torch, slow from transformers.utils impo...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `require_torch`

Occurrences: 4

Context: ...utils import TestCasePlus, require_sentencepiece, require_torch, slow from transformers.utils import is_datasets_...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... = DataCollatorForSeq2Seq(tokenizer, model=model, return_tensors="pt", padding="longest")         gen_config = Gen...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...b_size         tokenizer.eos_token_id = tokenizer.sep_token_id         bert2bert.generation_config.decoder_start...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `set_format`

Occurrences: 2

Context: ...", "highlights"],         )         train_dataset.set_format(             type="torch",             columns=["...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...      pred_str = tokenizer.batch_decode(pred_ids, skip_special_tokens=True)             label_str = tokenizer.batch_dec...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `test_bad_generation_config_fail_early`

Occurrences: 1

Context: ...ences}"             )      @require_torch     def test_bad_generation_config_fail_early(self):         # Tests that a bad generation conf...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `test_finetune_bert2bert`

Occurrences: 1

Context: ...stCasePlus):     @slow     @require_torch     def test_finetune_bert2bert(self):         bert2bert = EncoderDecoderModel.fr...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `test_return_sequences`

Occurrences: 1

Context: ...ner.train()      @slow     @require_torch     def test_return_sequences(self):         # Tests that the number of generat...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ngArguments,     T5Tokenizer, ) from transformers.testing_utils import TestCasePlus, require_sentencepiece, requi...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `text_target`

Occurrences: 1

Context: ..., truncation=True)             labels = tokenizer(text_target=targets, max_length=MAX_TARGET_LENGTH, truncation...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `top_p`

Occurrences: 2

Context: ...   gen_config = GenerationConfig(do_sample=False, top_p=0.9)  # bad: top_p is not compatible with do_samp...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `train_dataset`

Occurrences: 8

Context: ...       bert2bert.config.max_length = 128          train_dataset = datasets.load_dataset("abisee/cnn_dailymail", "...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `training_args`

Occurrences: 6

Context: ...put_dir = self.get_auto_remove_tmp_dir()          training_args = Seq2SeqTrainingArguments(             output_di...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...issions and # limitations under the License. from transformers import (     AutoModelForSeq2SeqLM,     BertToken...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...Seq2SeqTrainingArguments,     T5Tokenizer, ) from transformers.testing_utils import TestCasePlus, require_sentencepiece, requi...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ..., require_sentencepiece, require_torch, slow from transformers.utils import is_datasets_available   if is_datasets_ava...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `val_dataset`

Occurrences: 7

Context: ..._dailymail", "3.0.0", split="train[:1%]")         val_dataset = datasets.load_dataset("abisee/cnn_dailymail", "...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...ert/bert-base-uncased")          bert2bert.config.vocab_size = bert2bert.config.encoder.vocab_size         tok...

[View in documentation](test_trainer_seq2seq.py_docs.md)

### `warmup_steps`

Occurrences: 1

Context: ...train=True,             do_eval=True,             warmup_steps=0,             eval_steps=2,             logging_...

[View in documentation](test_trainer_seq2seq.py_docs.md)

