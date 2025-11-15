# Keywords: README.md

**File**: `examples/pytorch/instance-segmentation/README.md`
**Keywords extracted**: 54

---

## Keyword Index

### `DatasetDict`

Occurrences: 2

Context: ... zeros).  ```python from datasets import Dataset, DatasetDict from datasets import Image as DatasetImage  label...

[View in documentation](README.md_docs.md)

### `DatasetImage`

Occurrences: 3

Context: ...ataset, DatasetDict from datasets import Image as DatasetImage  label2id = {     "background": 0,     "person": ...

[View in documentation](README.md_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...<!--- Copyright 2024 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ns two scripts that demonstrate how to fine-tune [MaskFormer](https://huggingface.co/docs/transformers/model_d...

[View in documentation](README.md_docs.md)

### `PyTorch`

Occurrences: 6

Context: ..._doc/mask2former) for instance segmentation using PyTorch. For other instance segmentation models, such as ...

[View in documentation](README.md_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...te, batch size, warmup, optimizer, and more (see [TrainingArguments](https://huggingface.co/docs/transformers/main_cl...

[View in documentation](README.md_docs.md)

### `cast_column`

Occurrences: 2

Context: ...            Dataset.from_dict(split)             .cast_column("image", DatasetImage())             .cast_column...

[View in documentation](README.md_docs.md)

### `conditional_detr`

Occurrences: 1

Context: ...ttps://huggingface.co/docs/transformers/model_doc/conditional_detr), the scripts need to be adjusted to properly han...

[View in documentation](README.md_docs.md)

### `create_instance_segmentation_dataset`

Occurrences: 2

Context: ...Image ann 102>, <PIL Image ann 103>, ...], }  def create_instance_segmentation_dataset(label2id, **splits):     dataset_dict = {}     fo...

[View in documentation](README.md_docs.md)

### `dataloader_num_workers`

Occurrences: 2

Context: ...e 8 \     --gradient_accumulation_steps 2 \     --dataloader_num_workers 8 \     --dataloader_persistent_workers \     --d...

[View in documentation](README.md_docs.md)

### `dataloader_persistent_workers`

Occurrences: 1

Context: ..._steps 2 \     --dataloader_num_workers 8 \     --dataloader_persistent_workers \     --dataloader_prefetch_factor 4 \     --do_e...

[View in documentation](README.md_docs.md)

### `dataloader_prefetch_factor`

Occurrences: 1

Context: ...s 8 \     --dataloader_persistent_workers \     --dataloader_prefetch_factor 4 \     --do_eval \     --eval_strategy epoch \  ...

[View in documentation](README.md_docs.md)

### `dataset_dict`

Occurrences: 3

Context: ...nce_segmentation_dataset(label2id, **splits):     dataset_dict = {}     for split_name, split in splits.items():...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 3

Context: ...ance-segmentation-ade20k-mini-mask2former \     --dataset_name qubvel-hf/ade20k-mini \     --do_reduce_labels \ ...

[View in documentation](README.md_docs.md)

### `dataset_split`

Occurrences: 2

Context: ...o_id"] = [label2id] * len(split["image"])         dataset_split = (             Dataset.from_dict(split)         ...

[View in documentation](README.md_docs.md)

### `device_map`

Occurrences: 1

Context: ...UniversalSegmentation.from_pretrained(checkpoint, device_map=device) image_processor = Mask2FormerImageProcess...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 1

Context: ...kers \     --dataloader_prefetch_factor 4 \     --do_eval \     --eval_strategy epoch \     --logging_strat...

[View in documentation](README.md_docs.md)

### `do_reduce_labels`

Occurrences: 3

Context: ...nce and we don't want to predict it, we will use `do_reduce_labels` to remove it from the data.  Run the training wi...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 1

Context: ...-image_height 256 \     --image_width 256 \     --do_train \     --fp16 \     --num_train_epochs 40 \     --...

[View in documentation](README.md_docs.md)

### `eval_strategy`

Occurrences: 1

Context: ...aloader_prefetch_factor 4 \     --do_eval \     --eval_strategy epoch \     --logging_strategy epoch \     --save...

[View in documentation](README.md_docs.md)

### `from_dict`

Occurrences: 1

Context: ..."])         dataset_split = (             Dataset.from_dict(split)             .cast_column("image", DatasetI...

[View in documentation](README.md_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...mer"  model = Mask2FormerForUniversalSegmentation.from_pretrained(checkpoint, device_map=device) image_processor = ...

[View in documentation](README.md_docs.md)

### `gradient_accumulation_steps`

Occurrences: 2

Context: ...ant \     --per_device_train_batch_size 8 \     --gradient_accumulation_steps 2 \     --dataloader_num_workers 8 \     --datalo...

[View in documentation](README.md_docs.md)

### `image_dataset`

Occurrences: 1

Context: ...ation Guide](https://huggingface.co/docs/datasets/image_dataset#create-an-image-dataset)...

[View in documentation](README.md_docs.md)

### `image_height`

Occurrences: 3

Context: ...l-hf/ade20k-mini \     --do_reduce_labels \     --image_height 256 \     --image_width 256 \     --do_train \   ...

[View in documentation](README.md_docs.md)

### `image_processor`

Occurrences: 3

Context: ...on.from_pretrained(checkpoint, device_map=device) image_processor = Mask2FormerImageProcessor.from_pretrained(check...

[View in documentation](README.md_docs.md)

### `image_width`

Occurrences: 3

Context: ...do_reduce_labels \     --image_height 256 \     --image_width 256 \     --do_train \     --fp16 \     --num_tra...

[View in documentation](README.md_docs.md)

### `instance_segmentation`

Occurrences: 1

Context: ...huggingface.co/datasets/zhoubolei/scene_parse_150#instance_segmentation-1) dataset). The first channel is a semantic-segm...

[View in documentation](README.md_docs.md)

### `label_id`

Occurrences: 7

Context: ....,  2.,  3.,  4.,  5.,  6.]) Segment:  {'id': 0, 'label_id': 0, 'was_fused': False, 'score': 0.946127} Segme...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 2

Context: ... \     --fp16 \     --num_train_epochs 40 \     --learning_rate 1e-5 \     --lr_scheduler_type constant \     --p...

[View in documentation](README.md_docs.md)

### `logging_strategy`

Occurrences: 1

Context: ...    --do_eval \     --eval_strategy epoch \     --logging_strategy epoch \     --save_strategy epoch \     --save_to...

[View in documentation](README.md_docs.md)

### `lr_scheduler_type`

Occurrences: 2

Context: ...rain_epochs 40 \     --learning_rate 1e-5 \     --lr_scheduler_type constant \     --per_device_train_batch_size 8 \ ...

[View in documentation](README.md_docs.md)

### `main_classes`

Occurrences: 2

Context: ...ner API](https://huggingface.co/docs/transformers/main_classes/trainer) to manage training automatically, includ...

[View in documentation](README.md_docs.md)

### `model_doc`

Occurrences: 6

Context: ...kFormer](https://huggingface.co/docs/transformers/model_doc/maskformer) and [Mask2Former](https://huggingface...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 2

Context: ...`bash python run_instance_segmentation.py \     --model_name_or_path facebook/mask2former-swin-tiny-coco-instance \   ...

[View in documentation](README.md_docs.md)

### `no_grad`

Occurrences: 1

Context: ...mage], return_tensors="pt").to(device) with torch.no_grad():     outputs = model(**inputs)  # Post-process ...

[View in documentation](README.md_docs.md)

### `num_train_epochs`

Occurrences: 2

Context: ...e_width 256 \     --do_train \     --fp16 \     --num_train_epochs 40 \     --learning_rate 1e-5 \     --lr_schedule...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 3

Context: ...ebook/mask2former-swin-tiny-coco-instance \     --output_dir finetune-instance-segmentation-ade20k-mini-mask2f...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 2

Context: ...e 1e-5 \     --lr_scheduler_type constant \     --per_device_train_batch_size 8 \     --gradient_accumulation_steps 2 \     --d...

[View in documentation](README.md_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ... # Post-process outputs outputs = image_processor.post_process_instance_segmentation(outputs, target_sizes=[(image.height, image.width...

[View in documentation](README.md_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...strategy epoch \     --save_total_limit 2 \     --push_to_hub ```  The resulting model can be viewed [here](htt...

[View in documentation](README.md_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...on image inputs = image_processor(images=[image], return_tensors="pt").to(device) with torch.no_grad():     output...

[View in documentation](README.md_docs.md)

### `run_instance_segmentation`

Occurrences: 3

Context: ...th Trainer  This example is based on the script [`run_instance_segmentation.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `run_instance_segmentation_no_trainer`

Occurrences: 3

Context: ...Accelerate  This example is based on the script [`run_instance_segmentation_no_trainer.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `save_strategy`

Occurrences: 1

Context: ...tegy epoch \     --logging_strategy epoch \     --save_strategy epoch \     --save_total_limit 2 \     --push_to_...

[View in documentation](README.md_docs.md)

### `save_total_limit`

Occurrences: 1

Context: ...trategy epoch \     --save_strategy epoch \     --save_total_limit 2 \     --push_to_hub ```  The resulting model ca...

[View in documentation](README.md_docs.md)

### `segments_info`

Occurrences: 1

Context: ...gmentation"].unique()) for segment in outputs[0]["segments_info"]:     print("Segment: ", segment) ```  ``` Mask ...

[View in documentation](README.md_docs.md)

### `semantic_class_to_id`

Occurrences: 1

Context: ...lit_name, split in splits.items():         split["semantic_class_to_id"] = [label2id] * len(split["image"])         data...

[View in documentation](README.md_docs.md)

### `split_name`

Occurrences: 2

Context: ...abel2id, **splits):     dataset_dict = {}     for split_name, split in splits.items():         split["semantic...

[View in documentation](README.md_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...essor.post_process_instance_segmentation(outputs, target_sizes=[(image.height, image.width)])  print("Mask shape...

[View in documentation](README.md_docs.md)

### `train_split`

Occurrences: 2

Context: ...background": 0,     "person": 1,     "car": 2, }  train_split = {     "image": [<PIL Image 1>, <PIL Image 2>, <...

[View in documentation](README.md_docs.md)

### `validation_split`

Occurrences: 2

Context: ...>, <PIL Image ann 2>, <PIL Image ann 3>, ...], }  validation_split = {     "image": [<PIL Image 101>, <PIL Image 102...

[View in documentation](README.md_docs.md)

### `was_fused`

Occurrences: 7

Context: ....,  5.,  6.]) Segment:  {'id': 0, 'label_id': 0, 'was_fused': False, 'score': 0.946127} Segment:  {'id': 1, '...

[View in documentation](README.md_docs.md)

### `your_dataset_repo`

Occurrences: 1

Context: ...ning by specifying its name with `--dataset_name <your_dataset_repo>`.  See also: [Dataset Creation Guide](https://hu...

[View in documentation](README.md_docs.md)

