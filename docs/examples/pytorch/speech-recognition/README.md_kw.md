# Keywords: README.md

**File**: `examples/pytorch/speech-recognition/README.md`
**Keywords extracted**: 80

---

## Keyword Index

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...om transformers import SpeechEncoderDecoderModel, AutoFeatureExtractor, AutoTokenizer, Wav2Vec2Processor  # checkpoints ...

[View in documentation](README.md_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... SpeechEncoderDecoderModel, AutoFeatureExtractor, AutoTokenizer, Wav2Vec2Processor  # checkpoints to leverage enc...

[View in documentation](README.md_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...<!--- Copyright 2021 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `SpeechEncoderDecoderModel`

Occurrences: 4

Context: ...s instantiate a *Wav2Vec2-2-Bart* model with the `SpeechEncoderDecoderModel` framework. First create an empty repo on `hf.co`...

[View in documentation](README.md_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...fig.decoder_start_token_id = model.decoder.config.bos_token_id model.config.pad_token_id = model.decoder.config....

[View in documentation](README.md_docs.md)

### `chars_to_ignore`

Occurrences: 5

Context: ..._feature_encoder \ 	--gradient_checkpointing \ 	--chars_to_ignore , ? . ! - \; \: \" “ % ‘ ” � \ 	--fp16 \ 	--group...

[View in documentation](README.md_docs.md)

### `common_voice`

Occurrences: 35

Context: ...on [Common Voice](https://huggingface.co/datasets/common_voice) using a single GPU in half-precision.  ```bash p...

[View in documentation](README.md_docs.md)

### `create_model`

Occurrences: 4

Context: ...ace.co/patrickvonplaten/wav2vec2-2-bart-base)  | [create_model.py](https://huggingface.co/patrickvonplaten/wav2v...

[View in documentation](README.md_docs.md)

### `dataset_config_name`

Occurrences: 9

Context: ...me_or_path="facebook/wav2vec2-large-xlsr-53" \ 	--dataset_config_name="tr" \ 	--output_dir="./wav2vec2-common_voice-tr-...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 9

Context: ...```bash python run_speech_recognition_ctc.py \ 	--dataset_name="mozilla-foundation/common_voice_17_0" \ 	--model...

[View in documentation](README.md_docs.md)

### `dataset_streaming`

Occurrences: 1

Context: ...eaming mode](https://huggingface.co/docs/datasets/dataset_streaming) to fine-tune [XLS-R](https://huggingface.co/tran...

[View in documentation](README.md_docs.md)

### `decoder_id`

Occurrences: 3

Context: ...to leverage encoder_id = "facebook/wav2vec2-base" decoder_id = "facebook/bart-base"  # load and save speech-en...

[View in documentation](README.md_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...op=0.0, max_length=200, num_beams=5) model.config.decoder_start_token_id = model.decoder.config.bos_token_id model.config....

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 9

Context: ...-group_by_length \ 	--push_to_hub \ 	--do_train --do_eval  ```  On a single V100 GPU, this script should ru...

[View in documentation](README.md_docs.md)

### `do_lower_case`

Occurrences: 3

Context: .... Thus, it is recommended to add the argument  `--do_lower_case` to the fine-tuning script when using a warm-star...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 9

Context: ...--fp16 \ 	--group_by_length \ 	--push_to_hub \ 	--do_train --do_eval  ```  On a single V100 GPU, this script...

[View in documentation](README.md_docs.md)

### `encoder_add_adapter`

Occurrences: 2

Context: ...ncoder_decoder_pretrained(encoder_id, decoder_id, encoder_add_adapter=True, encoder_feat_proj_dropout=0.0, encoder_laye...

[View in documentation](README.md_docs.md)

### `encoder_feat_proj_dropout`

Occurrences: 1

Context: ...encoder_id, decoder_id, encoder_add_adapter=True, encoder_feat_proj_dropout=0.0, encoder_layerdrop=0.0, max_length=200, num_b...

[View in documentation](README.md_docs.md)

### `encoder_id`

Occurrences: 3

Context: ...zer, Wav2Vec2Processor  # checkpoints to leverage encoder_id = "facebook/wav2vec2-base" decoder_id = "facebook...

[View in documentation](README.md_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ..._add_adapter=True, encoder_feat_proj_dropout=0.0, encoder_layerdrop=0.0, max_length=200, num_beams=5) model.config.de...

[View in documentation](README.md_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ... = model.decoder.config.pad_token_id model.config.eos_token_id = model.decoder.config.eos_token_id model.save_pr...

[View in documentation](README.md_docs.md)

### `eval_metrics`

Occurrences: 1

Context: ... \ 	--logging_steps="1" \ 	--layerdrop="0.0" \ 	--eval_metrics wer cer \ 	--save_total_limit="1" \ 	--mask_time_...

[View in documentation](README.md_docs.md)

### `eval_split_name`

Occurrences: 5

Context: ...tr" \ 	--train_split_name="train+validation" \ 	--eval_split_name="test" \ 	--output_dir="wav2vec2-xls-r-common_voi...

[View in documentation](README.md_docs.md)

### `eval_steps`

Occurrences: 9

Context: ...mn_name="input_length" \ 	--save_steps="400" \ 	--eval_steps="100" \ 	--layerdrop="0.0" \ 	--save_total_limit=...

[View in documentation](README.md_docs.md)

### `eval_strategy`

Occurrences: 9

Context: ...learning_rate="3e-4" \ 	--warmup_steps="500" \ 	--eval_strategy="steps" \ 	--text_column_name="sentence" \ 	--len...

[View in documentation](README.md_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ....save_pretrained("./")  # load and save processor feature_extractor = AutoFeatureExtractor.from_pretrained(encoder_id...

[View in documentation](README.md_docs.md)

### `freeze_feature_encoder`

Occurrences: 7

Context: ...	--layerdrop="0.0" \ 	--save_total_limit="3" \ 	--freeze_feature_encoder \ 	--gradient_checkpointing \ 	--chars_to_ignore ...

[View in documentation](README.md_docs.md)

### `from_encoder_decoder_pretrained`

Occurrences: 1

Context: ... and evaluation model = SpeechEncoderDecoderModel.from_encoder_decoder_pretrained(encoder_id, decoder_id, encoder_add_adapter=True,...

[View in documentation](README.md_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rocessor feature_extractor = AutoFeatureExtractor.from_pretrained(encoder_id) tokenizer = AutoTokenizer.from_pretra...

[View in documentation](README.md_docs.md)

### `generation_max_length`

Occurrences: 3

Context: ...save_strategy="steps" \ 	--save_steps="1000" \ 	--generation_max_length="225" \ 	--preprocessing_num_workers="16" \ 	--ma...

[View in documentation](README.md_docs.md)

### `generation_num_beams`

Occurrences: 1

Context: ...ith_generate \ 	--generation_max_length="40" \ 	--generation_num_beams="1" \ 	--do_train --do_eval \ 	--do_lower_case ``...

[View in documentation](README.md_docs.md)

### `gradient_accumulation_steps`

Occurrences: 5

Context: ...s="15" \ 	--per_device_train_batch_size="16" \ 	--gradient_accumulation_steps="2" \ 	--learning_rate="3e-4" \ 	--warmup_steps="...

[View in documentation](README.md_docs.md)

### `gradient_checkpointing`

Occurrences: 9

Context: ..._total_limit="3" \ 	--freeze_feature_encoder \ 	--gradient_checkpointing \ 	--chars_to_ignore , ? . ! - \; \: \" “ % ‘ ” �...

[View in documentation](README.md_docs.md)

### `group_by_length`

Occurrences: 6

Context: ...gnore , ? . ! - \; \: \" “ % ‘ ” � \ 	--fp16 \ 	--group_by_length \ 	--push_to_hub \ 	--do_train --do_eval  ```  On...

[View in documentation](README.md_docs.md)

### `input_length`

Occurrences: 6

Context: ...t_column_name="sentence" \ 	--length_column_name="input_length" \ 	--save_steps="400" \ 	--eval_steps="100" \ 	-...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 9

Context: ...ze="16" \ 	--gradient_accumulation_steps="2" \ 	--learning_rate="3e-4" \ 	--warmup_steps="500" \ 	--eval_strategy...

[View in documentation](README.md_docs.md)

### `length_column_name`

Occurrences: 6

Context: ...egy="steps" \ 	--text_column_name="sentence" \ 	--length_column_name="input_length" \ 	--save_steps="400" \ 	--eval_st...

[View in documentation](README.md_docs.md)

### `librispeech_asr`

Occurrences: 13

Context: ...  - [Librispeech](https://huggingface.co/datasets/librispeech_asr)  | Dataset | Dataset Config | Pretrained Model |...

[View in documentation](README.md_docs.md)

### `load_adapter`

Occurrences: 1

Context: ...an load the respective language with: ```py model.load_adapter("tur")  # or "swe" ``` respectively.  ## Sequence...

[View in documentation](README.md_docs.md)

### `logging_steps`

Occurrences: 6

Context: ... \ 	--save_steps="400" \ 	--eval_steps="100" \ 	--logging_steps="1" \ 	--layerdrop="0.0" \ 	--save_total_limit="3...

[View in documentation](README.md_docs.md)

### `main_classes`

Occurrences: 1

Context: ...(https://huggingface.co/docs/transformers/main/en/main_classes/trainer#transformers.Seq2SeqTrainer) to train our...

[View in documentation](README.md_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ime_length="10" \ 	--mask_feature_prob="0.1" \ 	--mask_feature_length="64" \ 	--freeze_feature_encoder \ 	--chars_to_ig...

[View in documentation](README.md_docs.md)

### `mask_feature_prob`

Occurrences: 1

Context: ...k_time_prob="0.3" \ 	--mask_time_length="10" \ 	--mask_feature_prob="0.1" \ 	--mask_feature_length="64" \ 	--freeze_f...

[View in documentation](README.md_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ve_total_limit="1" \ 	--mask_time_prob="0.3" \ 	--mask_time_length="10" \ 	--mask_feature_prob="0.1" \ 	--mask_featu...

[View in documentation](README.md_docs.md)

### `mask_time_prob`

Occurrences: 1

Context: ...al_metrics wer cer \ 	--save_total_limit="1" \ 	--mask_time_prob="0.3" \ 	--mask_time_length="10" \ 	--mask_featur...

[View in documentation](README.md_docs.md)

### `max_duration_in_seconds`

Occurrences: 3

Context: ...chars_to_ignore , ? . ! - \; \: \" “ % ‘ ” � \ 	--max_duration_in_seconds="20" \ 	--shuffle_buffer_size="500" \ 	--fp16 \ 	...

[View in documentation](README.md_docs.md)

### `max_length`

Occurrences: 1

Context: ...der_feat_proj_dropout=0.0, encoder_layerdrop=0.0, max_length=200, num_beams=5) model.config.decoder_start_toke...

[View in documentation](README.md_docs.md)

### `max_steps`

Occurrences: 4

Context: ... 2. `--num_train_epochs` has to be replaced by `--max_steps`. Similarly, all other epoch-based arguments have...

[View in documentation](README.md_docs.md)

### `model_doc`

Occurrences: 17

Context: ...(https://huggingface.co/docs/transformers/main/en/model_doc/auto#transformers.AutoModelForCTC) for automatic ...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 9

Context: ..._name="mozilla-foundation/common_voice_17_0" \ 	--model_name_or_path="facebook/wav2vec2-large-xlsr-53" \ 	--dataset_co...

[View in documentation](README.md_docs.md)

### `multilingual_librispeech`

Occurrences: 3

Context: ...gual Librispeech](https://huggingface.co/datasets/multilingual_librispeech)  | Dataset | Dataset Config | Pretrained Model |...

[View in documentation](README.md_docs.md)

### `nproc_per_node`

Occurrences: 4

Context: ... 8 GPUs in half-precision.  ```bash torchrun \ 	--nproc_per_node 8 run_speech_recognition_ctc.py \ 	--dataset_name...

[View in documentation](README.md_docs.md)

### `num_beams`

Occurrences: 1

Context: ...opout=0.0, encoder_layerdrop=0.0, max_length=200, num_beams=5) model.config.decoder_start_token_id = model.de...

[View in documentation](README.md_docs.md)

### `num_train_epochs`

Occurrences: 7

Context: ...output_dir="./wav2vec2-common_voice-tr-demo" \ 	--num_train_epochs="15" \ 	--per_device_train_batch_size="16" \ 	--g...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 11

Context: ...large-xlsr-53" \ 	--dataset_config_name="tr" \ 	--output_dir="./wav2vec2-common_voice-tr-demo" \ 	--num_train_...

[View in documentation](README.md_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ... = model.decoder.config.bos_token_id model.config.pad_token_id = model.decoder.config.pad_token_id model.config....

[View in documentation](README.md_docs.md)

### `per_device_eval_batch_size`

Occurrences: 4

Context: ...ze="16" \ 	--gradient_accumulation_steps="2" \ 	--per_device_eval_batch_size="16" \ 	--logging_steps="25" \ 	--learning_rate="...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 9

Context: ...on_voice-tr-demo" \ 	--num_train_epochs="15" \ 	--per_device_train_batch_size="16" \ 	--gradient_accumulation_steps="2" \ 	--le...

[View in documentation](README.md_docs.md)

### `pipeline_tag`

Occurrences: 1

Context: ...MS CTC checkpoints](https://huggingface.co/models?pipeline_tag=automatic-speech-recognition&other=mms&sort=downl...

[View in documentation](README.md_docs.md)

### `predict_with_generate`

Occurrences: 4

Context: ...ointing \ 	--fp16 \ 	--do_train \ 	--do_eval \ 	--predict_with_generate ``` On a single V100, training should take approx...

[View in documentation](README.md_docs.md)

### `preprocessing_num_workers`

Occurrences: 6

Context: ...er problems with data preprocessing by setting `--preprocessing_num_workers` > 1,  you might want to set the environment vari...

[View in documentation](README.md_docs.md)

### `push_to_hub`

Occurrences: 5

Context: ... \" “ % ‘ ” � \ 	--fp16 \ 	--group_by_length \ 	--push_to_hub \ 	--do_train --do_eval  ```  On a single V100 GP...

[View in documentation](README.md_docs.md)

### `run_dist`

Occurrences: 1

Context: ...aten/wav2vec2-common_voice-tr-demo-dist/blob/main/run_dist.sh) | | [Common Voice](https://huggingface.co/dat...

[View in documentation](README.md_docs.md)

### `run_librispeech`

Occurrences: 2

Context: ...o/patrickvonplaten/wav2vec2-2-bart-base/blob/main/run_librispeech.sh)   | | [Librispeech](https://huggingface.co/da...

[View in documentation](README.md_docs.md)

### `run_speech_recognition_ctc`

Occurrences: 11

Context: ...nnectionist Temporal Classification  The script [`run_speech_recognition_ctc.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `run_speech_recognition_ctc_adapter`

Occurrences: 2

Context: ...mporal Classification With Adapters  The script [`run_speech_recognition_ctc_adapter.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `run_speech_recognition_ctc_streaming`

Occurrences: 1

Context: ... them.   ```bash **torchrun \ 	--nproc_per_node 4 run_speech_recognition_ctc_streaming.py \ 	--dataset_name="mozilla-foundation/common_v...

[View in documentation](README.md_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...oken_id = model.decoder.config.eos_token_id model.save_pretrained("./")  # load and save processor feature_extracto...

[View in documentation](README.md_docs.md)

### `save_steps`

Occurrences: 9

Context: ...ence" \ 	--length_column_name="input_length" \ 	--save_steps="400" \ 	--eval_steps="100" \ 	--layerdrop="0.0" ...

[View in documentation](README.md_docs.md)

### `save_strategy`

Occurrences: 2

Context: ...eval_strategy="steps" \ 	--eval_steps="1000" \ 	--save_strategy="steps" \ 	--save_steps="1000" \ 	--generation_ma...

[View in documentation](README.md_docs.md)

### `save_total_limit`

Occurrences: 7

Context: ..." \ 	--eval_steps="100" \ 	--layerdrop="0.0" \ 	--save_total_limit="3" \ 	--freeze_feature_encoder \ 	--gradient_che...

[View in documentation](README.md_docs.md)

### `shuffle_buffer_size`

Occurrences: 2

Context: ...whole dataset available at once.  However, the `--shuffle_buffer_size` argument controls how many examples we can pre-d...

[View in documentation](README.md_docs.md)

### `target_language`

Occurrences: 4

Context: ...n_speech_recognition_ctc.py) before there is a `--target_language` which has to be defined to state for which  lang...

[View in documentation](README.md_docs.md)

### `task_ids`

Occurrences: 4

Context: ...gnition datasets](https://huggingface.co/datasets?task_ids=task_ids:automatic-speech-recognition) or a custo...

[View in documentation](README.md_docs.md)

### `text_column_name`

Occurrences: 9

Context: ...armup_steps="500" \ 	--eval_strategy="steps" \ 	--text_column_name="sentence" \ 	--length_column_name="input_length"...

[View in documentation](README.md_docs.md)

### `timit_asr`

Occurrences: 6

Context: ...IT CTC  - [TIMIT](https://huggingface.co/datasets/timit_asr)  | Dataset | Dataset Config | Pretrained Model |...

[View in documentation](README.md_docs.md)

### `tokenizer_name_or_path`

Occurrences: 4

Context: ...truct a tokenizer beforehand and define it via `--tokenizer_name_or_path`. 2. `--num_train_epochs` has to be replaced by `...

[View in documentation](README.md_docs.md)

### `train_split_name`

Occurrences: 5

Context: ...nizer-turkish" \ 	--dataset_config_name="tr" \ 	--train_split_name="train+validation" \ 	--eval_split_name="test" \ ...

[View in documentation](README.md_docs.md)

### `warmup_steps`

Occurrences: 9

Context: ...mulation_steps="2" \ 	--learning_rate="3e-4" \ 	--warmup_steps="500" \ 	--eval_strategy="steps" \ 	--text_column...

[View in documentation](README.md_docs.md)

### `xls_r`

Occurrences: 1

Context: ...ttps://huggingface.co/transformers/main/model_doc/xls_r.html)  on [Common Voice](https://huggingface.co/d...

[View in documentation](README.md_docs.md)

