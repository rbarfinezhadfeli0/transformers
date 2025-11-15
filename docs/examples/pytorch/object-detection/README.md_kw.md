# Keywords: README.md

**File**: `examples/pytorch/object-detection/README.md`
**Keywords extracted**: 61

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...h  from PIL import Image from transformers import AutoImageProcessor, AutoModelForObjectDetection  # Name of repo on t...

[View in documentation](README.md_docs.md)

### `AutoModelForObjectDetection`

Occurrences: 4

Context: ...ase how to fine-tune any model supported by the [`AutoModelForObjectDetection` API](https://huggingface.co/docs/transformers/ma...

[View in documentation](README.md_docs.md)

### `DatasetDict`

Occurrences: 1

Context: ..."imagefolder", data_dir="custom_dataset/")  # >>> DatasetDict({ # ...     train: Dataset({ # ...         featur...

[View in documentation](README.md_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...<!--- Copyright 2024 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `ImageDraw`

Occurrences: 2

Context: ...ith the following code: ```python from PIL import ImageDraw draw = ImageDraw.Draw(image)  for score, label, b...

[View in documentation](README.md_docs.md)

### `PyTorch`

Occurrences: 6

Context: ...formers/main/en/model_doc/deformable_detr)) using PyTorch.  Content: * [PyTorch version, Trainer](#pytorch-...

[View in documentation](README.md_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...batch size, warmup, optimizer and many more (see [TrainingArguments](https://huggingface.co/docs/transformers/main_cl...

[View in documentation](README.md_docs.md)

### `bounding_boxes_augmentation`

Occurrences: 1

Context: ...t](https://albumentations.ai/docs/getting_started/bounding_boxes_augmentation/#coco).  ![W&B report](https://i.imgur.com/ASNjam...

[View in documentation](README.md_docs.md)

### `checkpointing_steps`

Occurrences: 1

Context: ...ze 8 \     --per_device_eval_batch_size 8 \     --checkpointing_steps epoch \     --learning_rate 5e-5 \     --ignore_m...

[View in documentation](README.md_docs.md)

### `custom_dataset`

Occurrences: 2

Context: ...repare your data with the following way:  ```bash custom_dataset/ └── train     ├── 0001.jpg     ├── 0002.jpg     ...

[View in documentation](README.md_docs.md)

### `data_dir`

Occurrences: 1

Context: ...oad dataset dataset = load_dataset("imagefolder", data_dir="custom_dataset/")  # >>> DatasetDict({ # ...    ...

[View in documentation](README.md_docs.md)

### `dataloader_num_workers`

Occurrences: 1

Context: ...rning_rate 5e-5 \     --weight_decay 1e-4 \     --dataloader_num_workers 4 \     --dataloader_prefetch_factor 2 \     --pe...

[View in documentation](README.md_docs.md)

### `dataloader_prefetch_factor`

Occurrences: 1

Context: ...cay 1e-4 \     --dataloader_num_workers 4 \     --dataloader_prefetch_factor 2 \     --per_device_train_batch_size 8 \     --g...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 3

Context: ...odel_name_or_path facebook/detr-resnet-50 \     --dataset_name cppe-5 \     --do_train true \     --do_eval true...

[View in documentation](README.md_docs.md)

### `deformable_detr`

Occurrences: 1

Context: ...uggingface.co/docs/transformers/main/en/model_doc/deformable_detr)) using PyTorch.  Content: * [PyTorch version, Tr...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 1

Context: ...dataset_name cppe-5 \     --do_train true \     --do_eval true \     --output_dir detr-finetuned-cppe-5-10k...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 1

Context: ...etr-resnet-50 \     --dataset_name cppe-5 \     --do_train true \     --do_eval true \     --output_dir detr...

[View in documentation](README.md_docs.md)

### `eval_do_concat_batches`

Occurrences: 2

Context: ...eps 1 \     --remove_unused_columns false \     --eval_do_concat_batches false \     --ignore_mismatched_sizes true \     ...

[View in documentation](README.md_docs.md)

### `eval_map`

Occurrences: 1

Context: ...smatched_sizes true \     --metric_for_best_model eval_map \     --greater_is_better true \     --load_best_...

[View in documentation](README.md_docs.md)

### `eval_strategy`

Occurrences: 1

Context: ...t_end true \     --logging_strategy epoch \     --eval_strategy epoch \     --save_strategy epoch \     --save_to...

[View in documentation](README.md_docs.md)

### `file_name`

Occurrences: 2

Context: ...is a file with the following structure: ```json {"file_name": "0001.jpg", "objects": {"bbox": [[302.0, 109.0,...

[View in documentation](README.md_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...-10k-cppe5"  image_processor = AutoImageProcessor.from_pretrained(model_name) model = AutoModelForObjectDetection.f...

[View in documentation](README.md_docs.md)

### `getting_started`

Occurrences: 1

Context: ...d in [COCO format](https://albumentations.ai/docs/getting_started/bounding_boxes_augmentation/#coco).  ![W&B report...

[View in documentation](README.md_docs.md)

### `gradient_accumulation_steps`

Occurrences: 1

Context: ...r 2 \     --per_device_train_batch_size 8 \     --gradient_accumulation_steps 1 \     --remove_unused_columns false \     --eva...

[View in documentation](README.md_docs.md)

### `greater_is_better`

Occurrences: 1

Context: ...ue \     --metric_for_best_model eval_map \     --greater_is_better true \     --load_best_model_at_end true \     --...

[View in documentation](README.md_docs.md)

### `hub_strategy`

Occurrences: 1

Context: ..._model_id detr-finetuned-cppe-5-10k-steps \     --hub_strategy end \     --seed 1337 ```  > Note:   `--eval_do_c...

[View in documentation](README.md_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...alse \     --eval_do_concat_batches false \     --ignore_mismatched_sizes true \     --metric_for_best_model eval_map \    ...

[View in documentation](README.md_docs.md)

### `image_dataset`

Occurrences: 1

Context: ...ation Guide](https://huggingface.co/docs/datasets/image_dataset#create-an-image-dataset) ...

[View in documentation](README.md_docs.md)

### `image_processor`

Occurrences: 3

Context: ...= "qubvel-hf/detr-resnet-50-finetuned-10k-cppe5"  image_processor = AutoImageProcessor.from_pretrained(model_name) ...

[View in documentation](README.md_docs.md)

### `image_square_size`

Occurrences: 2

Context: ...-5-10k-steps \     --num_train_epochs 100 \     --image_square_size 600 \     --fp16 true \     --learning_rate 5e-5 ...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...--image_square_size 600 \     --fp16 true \     --learning_rate 5e-5 \     --weight_decay 1e-4 \     --dataloader...

[View in documentation](README.md_docs.md)

### `load_best_model_at_end`

Occurrences: 1

Context: ...l eval_map \     --greater_is_better true \     --load_best_model_at_end true \     --logging_strategy epoch \     --eval_...

[View in documentation](README.md_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ew lines of code:  ```python from datasets import load_dataset  # Load dataset dataset = load_dataset("imagefold...

[View in documentation](README.md_docs.md)

### `logging_strategy`

Occurrences: 1

Context: ... true \     --load_best_model_at_end true \     --logging_strategy epoch \     --eval_strategy epoch \     --save_st...

[View in documentation](README.md_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...nging image size parameters (`--shortest_edge`/`--longest_edge`)  - changing training parameters, such as learni...

[View in documentation](README.md_docs.md)

### `main_classes`

Occurrences: 2

Context: ...ner API](https://huggingface.co/docs/transformers/main_classes/trainer) to automatically take care of the traini...

[View in documentation](README.md_docs.md)

### `metric_for_best_model`

Occurrences: 1

Context: ...alse \     --ignore_mismatched_sizes true \     --metric_for_best_model eval_map \     --greater_is_better true \     --l...

[View in documentation](README.md_docs.md)

### `model_doc`

Occurrences: 4

Context: ...(https://huggingface.co/docs/transformers/main/en/model_doc/auto#transformers.AutoModelForObjectDetection) (s...

[View in documentation](README.md_docs.md)

### `model_name`

Occurrences: 3

Context: ...Name of repo on the hub or path to a local folder model_name = "qubvel-hf/detr-resnet-50-finetuned-10k-cppe5" ...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 3

Context: ...:  ```bash python run_object_detection.py \     --model_name_or_path facebook/detr-resnet-50 \     --dataset_name cppe...

[View in documentation](README.md_docs.md)

### `no_grad`

Occurrences: 1

Context: ...or(images=image, return_tensors="pt")  with torch.no_grad():     outputs = model(**inputs)  # Post process ...

[View in documentation](README.md_docs.md)

### `num_rows`

Occurrences: 1

Context: ...    features: ['image', 'objects'], # ...         num_rows: 2 # ...     }) # ... })  # Push to hub (assumes ...

[View in documentation](README.md_docs.md)

### `num_train_epochs`

Occurrences: 2

Context: ...utput_dir detr-finetuned-cppe-5-10k-steps \     --num_train_epochs 100 \     --image_square_size 600 \     --fp16 tr...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 3

Context: ...     --do_train true \     --do_eval true \     --output_dir detr-finetuned-cppe-5-10k-steps \     --num_train...

[View in documentation](README.md_docs.md)

### `per_device_eval_batch_size`

Occurrences: 1

Context: ...600 \     --per_device_train_batch_size 8 \     --per_device_eval_batch_size 8 \     --checkpointing_steps epoch \     --learn...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 2

Context: ...rs 4 \     --dataloader_prefetch_factor 2 \     --per_device_train_batch_size 8 \     --gradient_accumulation_steps 1 \     --r...

[View in documentation](README.md_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...eze(0)  # add batch dim results = image_processor.post_process_object_detection(outputs, threshold=0.5, target_sizes=target_sizes...

[View in documentation](README.md_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...strategy epoch \     --save_total_limit 2 \     --push_to_hub true \     --push_to_hub_model_id detr-finetuned-...

[View in documentation](README.md_docs.md)

### `push_to_hub_model_id`

Occurrences: 1

Context: ...ve_total_limit 2 \     --push_to_hub true \     --push_to_hub_model_id detr-finetuned-cppe-5-10k-steps \     --hub_strat...

[View in documentation](README.md_docs.md)

### `remove_unused_columns`

Occurrences: 1

Context: ...e 8 \     --gradient_accumulation_steps 1 \     --remove_unused_columns false \     --eval_do_concat_batches false \     ...

[View in documentation](README.md_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... the model inputs = image_processor(images=image, return_tensors="pt")  with torch.no_grad():     outputs = model(...

[View in documentation](README.md_docs.md)

### `run_object_detection`

Occurrences: 4

Context: ...# PyTorch version, Trainer  Based on the script [`run_object_detection.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `run_object_detection_no_trainer`

Occurrences: 2

Context: ...yTorch version, no Trainer  Based on the script [`run_object_detection_no_trainer.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `save_strategy`

Occurrences: 1

Context: ...trategy epoch \     --eval_strategy epoch \     --save_strategy epoch \     --save_total_limit 2 \     --push_to_...

[View in documentation](README.md_docs.md)

### `save_total_limit`

Occurrences: 1

Context: ...trategy epoch \     --save_strategy epoch \     --save_total_limit 2 \     --push_to_hub true \     --push_to_hub_mo...

[View in documentation](README.md_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ... could try:  - changing image size parameters (`--shortest_edge`/`--longest_edge`)  - changing training parameter...

[View in documentation](README.md_docs.md)

### `target_sizes`

Occurrences: 3

Context: ...ng non confident boxes width, height = image.size target_sizes = torch.tensor([height, width]).unsqueeze(0)  # a...

[View in documentation](README.md_docs.md)

### `weight_decay`

Occurrences: 1

Context: ...   --fp16 true \     --learning_rate 5e-5 \     --weight_decay 1e-4 \     --dataloader_num_workers 4 \     --dat...

[View in documentation](README.md_docs.md)

### `with_tracking`

Occurrences: 1

Context: ...rate 5e-5 \     --ignore_mismatched_sizes \     --with_tracking \     --push_to_hub ```  and boom, you're trainin...

[View in documentation](README.md_docs.md)

### `x_min`

Occurrences: 1

Context: ...ing script support bounding boxes in COCO format (x_min, y_min, width, height).  Then, you cat load the d...

[View in documentation](README.md_docs.md)

### `y_min`

Occurrences: 1

Context: ...ipt support bounding boxes in COCO format (x_min, y_min, width, height).  Then, you cat load the dataset ...

[View in documentation](README.md_docs.md)

