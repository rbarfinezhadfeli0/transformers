# Keywords: README.md

**File**: `examples/pytorch/semantic-segmentation/README.md`
**Keywords extracted**: 55

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...l as follows:  ```python from transformers import AutoImageProcessor, AutoModelForSemanticSegmentation  model_name = "...

[View in documentation](README.md_docs.md)

### `AutoModelForSemanticSegmentation`

Occurrences: 4

Context: ...ase how to fine-tune any model supported by the [`AutoModelForSemanticSegmentation` API](https://huggingface.co/docs/transformers/ma...

[View in documentation](README.md_docs.md)

### `DatasetDict`

Occurrences: 6

Context: ... data, there are 2 things required: 1) creating a DatasetDict 2) creating an id2label mapping. Below, these are...

[View in documentation](README.md_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...<!--- Copyright 2022 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `NielsRogge`

Occurrences: 1

Context: ...efer to the [example notebook](https://github.com/NielsRogge/Transformers-Tutorials/blob/master/SegFormer/Segf...

[View in documentation](README.md_docs.md)

### `PyTorch`

Occurrences: 8

Context: ...o/docs/transformers/main/en/model_doc/dpt)) using PyTorch.  ![segformer_inference_widget](https://user-imag...

[View in documentation](README.md_docs.md)

### `SegFormer`

Occurrences: 7

Context: ...rmers.AutoModelForSemanticSegmentation) (such as [SegFormer](https://huggingface.co/docs/transformers/main/en...

[View in documentation](README.md_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...cs/transformers/main_classes/trainer#transformers.TrainingArguments) of the `TrainingArguments`, which can be passed ...

[View in documentation](README.md_docs.md)

### `align_corners`

Occurrences: 1

Context: ...e='bilinear',                                     align_corners=False)  predicted = logits.argmax(1) ```  For vis...

[View in documentation](README.md_docs.md)

### `annotation_n`

Occurrences: 1

Context: ...1.png", "path/to/annotation_2.png", ..., "path/to/annotation_n.png"]  # same for validation # image_paths_valida...

[View in documentation](README.md_docs.md)

### `cast_column`

Occurrences: 2

Context: ...bel": sorted(label_paths)})     dataset = dataset.cast_column("image", Image())     dataset = dataset.cast_colu...

[View in documentation](README.md_docs.md)

### `create_dataset`

Occurrences: 3

Context: ...ion = [...] # label_paths_validation = [...]  def create_dataset(image_paths, label_paths):     dataset = Dataset....

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 2

Context: ... \     --model_name_or_path nvidia/mit-b0 \     --dataset_name segments/sidewalk-semantic \     --output_dir ./s...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 1

Context: ...ove_unused_columns False \     --do_train \     --do_eval \     --push_to_hub \     --push_to_hub_model_id ...

[View in documentation](README.md_docs.md)

### `do_reduce_labels`

Occurrences: 1

Context: ...raining on such a dataset, make sure to set the ``do_reduce_labels`` flag, which will take care of this. ...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 1

Context: ...puts/ \     --remove_unused_columns False \     --do_train \     --do_eval \     --push_to_hub \     --push_...

[View in documentation](README.md_docs.md)

### `eval_strategy`

Occurrences: 1

Context: ..._strategy steps \     --logging_steps 100 \     --eval_strategy epoch \     --save_strategy epoch \     --seed 13...

[View in documentation](README.md_docs.md)

### `from_dict`

Occurrences: 1

Context: ...(image_paths, label_paths):     dataset = Dataset.from_dict({"image": sorted(image_paths),                   ...

[View in documentation](README.md_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...cal_folder"  image_processor = AutoImageProcessor.from_pretrained(model_name) model = AutoModelForSemanticSegmentat...

[View in documentation](README.md_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...es the background label (0) by 255, which is the `ignore_index` of the PyTorch model's loss function, and reduce...

[View in documentation](README.md_docs.md)

### `image_n`

Occurrences: 1

Context: ...pg/jpg", "path/to/image_2.jpg/jpg", ..., "path/to/image_n.jpg/jpg"] label_paths_train = ["path/to/annotatio...

[View in documentation](README.md_docs.md)

### `image_paths`

Occurrences: 2

Context: ...abel_paths_validation = [...]  def create_dataset(image_paths, label_paths):     dataset = Dataset.from_dict({"...

[View in documentation](README.md_docs.md)

### `image_paths_train`

Occurrences: 2

Context: ...ation maps are typically stored in the png format image_paths_train = ["path/to/image_1.jpg/jpg", "path/to/image_2.jp...

[View in documentation](README.md_docs.md)

### `image_paths_validation`

Occurrences: 2

Context: ...th/to/annotation_n.png"]  # same for validation # image_paths_validation = [...] # label_paths_validation = [...]  def cre...

[View in documentation](README.md_docs.md)

### `image_processor`

Occurrences: 2

Context: ...name_of_repo_on_the_hub_or_path_to_local_folder"  image_processor = AutoImageProcessor.from_pretrained(model_name) ...

[View in documentation](README.md_docs.md)

### `label_paths`

Occurrences: 2

Context: ...lidation = [...]  def create_dataset(image_paths, label_paths):     dataset = Dataset.from_dict({"image": sorte...

[View in documentation](README.md_docs.md)

### `label_paths_train`

Occurrences: 2

Context: ...image_2.jpg/jpg", ..., "path/to/image_n.jpg/jpg"] label_paths_train = ["path/to/annotation_1.png", "path/to/annotatio...

[View in documentation](README.md_docs.md)

### `label_paths_validation`

Occurrences: 2

Context: ...for validation # image_paths_validation = [...] # label_paths_validation = [...]  def create_dataset(image_paths, label_pa...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 1

Context: ...idewalk-10k-steps \     --max_steps 10000 \     --learning_rate 0.00006 \     --lr_scheduler_type polynomial \   ...

[View in documentation](README.md_docs.md)

### `logging_steps`

Occurrences: 1

Context: ...tch_size 8 \     --logging_strategy steps \     --logging_steps 100 \     --eval_strategy epoch \     --save_stra...

[View in documentation](README.md_docs.md)

### `logging_strategy`

Occurrences: 1

Context: ...ze 8 \     --per_device_eval_batch_size 8 \     --logging_strategy steps \     --logging_steps 100 \     --eval_stra...

[View in documentation](README.md_docs.md)

### `lr_scheduler_type`

Occurrences: 1

Context: ...steps 10000 \     --learning_rate 0.00006 \     --lr_scheduler_type polynomial \     --per_device_train_batch_size 8 ...

[View in documentation](README.md_docs.md)

### `main_classes`

Occurrences: 3

Context: ...://huggingface.co/docs/datasets/package_reference/main_classes#datasets.Image). This can be created as follows: ...

[View in documentation](README.md_docs.md)

### `max_steps`

Occurrences: 1

Context: ...id segformer-finetuned-sidewalk-10k-steps \     --max_steps 10000 \     --learning_rate 0.00006 \     --lr_sc...

[View in documentation](README.md_docs.md)

### `model_doc`

Occurrences: 5

Context: ...(https://huggingface.co/docs/transformers/main/en/model_doc/auto#transformers.AutoModelForSemanticSegmentatio...

[View in documentation](README.md_docs.md)

### `model_name`

Occurrences: 3

Context: ...ImageProcessor, AutoModelForSemanticSegmentation  model_name = "name_of_repo_on_the_hub_or_path_to_local_folde...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 2

Context: ...`bash python run_semantic_segmentation.py \     --model_name_or_path nvidia/mit-b0 \     --dataset_name segments/sidew...

[View in documentation](README.md_docs.md)

### `name_of_repo_on_the_hub_or_path_to_local_folder`

Occurrences: 1

Context: ..., AutoModelForSemanticSegmentation  model_name = "name_of_repo_on_the_hub_or_path_to_local_folder"  image_processor = AutoImageProcessor.from_pretr...

[View in documentation](README.md_docs.md)

### `no_grad`

Occurrences: 1

Context: ...or(images=image, return_tensors="pt")  with torch.no_grad():     outputs = model(**inputs)     logits = out...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 3

Context: ...--dataset_name segments/sidewalk-semantic \     --output_dir ./segformer_outputs/ \     --remove_unused_column...

[View in documentation](README.md_docs.md)

### `package_reference`

Occurrences: 1

Context: ...type [Image](https://huggingface.co/docs/datasets/package_reference/main_classes#datasets.Image). This can be created...

[View in documentation](README.md_docs.md)

### `per_device_eval_batch_size`

Occurrences: 1

Context: ...ial \     --per_device_train_batch_size 8 \     --per_device_eval_batch_size 8 \     --logging_strategy steps \     --logging_...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...0006 \     --lr_scheduler_type polynomial \     --per_device_train_batch_size 8 \     --per_device_eval_batch_size 8 \     --lo...

[View in documentation](README.md_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...uth login command in a terminal/notebook) dataset.push_to_hub("name of repo on the hub")  # optionally, you can...

[View in documentation](README.md_docs.md)

### `push_to_hub_model_id`

Occurrences: 1

Context: ...train \     --do_eval \     --push_to_hub \     --push_to_hub_model_id segformer-finetuned-sidewalk-10k-steps \     --ma...

[View in documentation](README.md_docs.md)

### `remove_unused_columns`

Occurrences: 1

Context: ...c \     --output_dir ./segformer_outputs/ \     --remove_unused_columns False \     --do_train \     --do_eval \     --pu...

[View in documentation](README.md_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... the model inputs = image_processor(images=image, return_tensors="pt")  with torch.no_grad():     outputs = model(...

[View in documentation](README.md_docs.md)

### `run_semantic_segmentation`

Occurrences: 4

Context: ...# PyTorch version, Trainer  Based on the script [`run_semantic_segmentation.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `run_semantic_segmentation_no_trainer`

Occurrences: 2

Context: ...yTorch version, no Trainer  Based on the script [`run_semantic_segmentation_no_trainer.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `save_strategy`

Occurrences: 1

Context: ...ing_steps 100 \     --eval_strategy epoch \     --save_strategy epoch \     --seed 1337 ```  The resulting model ...

[View in documentation](README.md_docs.md)

### `segformer_inference_widget`

Occurrences: 1

Context: ...formers/main/en/model_doc/dpt)) using PyTorch.  ![segformer_inference_widget](https://user-images.githubusercontent.com/483270...

[View in documentation](README.md_docs.md)

### `segformer_outputs`

Occurrences: 1

Context: ...e segments/sidewalk-semantic \     --output_dir ./segformer_outputs/ \     --remove_unused_columns False \     --do_t...

[View in documentation](README.md_docs.md)

### `train_dataset`

Occurrences: 2

Context: ... return dataset  # step 1: create Dataset objects train_dataset = create_dataset(image_paths_train, label_paths_t...

[View in documentation](README.md_docs.md)

### `validation_dataset`

Occurrences: 2

Context: ...ate_dataset(image_paths_train, label_paths_train) validation_dataset = create_dataset(image_paths_validation, label_pa...

[View in documentation](README.md_docs.md)

### `with_tracking`

Occurrences: 1

Context: ...er.py --output_dir segformer-finetuned-sidewalk --with_tracking --push_to_hub ```  and boom, you're training, pos...

[View in documentation](README.md_docs.md)

