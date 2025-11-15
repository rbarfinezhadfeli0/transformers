# Keywords: README.md

**File**: `examples/pytorch/contrastive-image-text/README.md`
**Keywords extracted**: 32

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...nTextDualEncoderProcessor,     AutoTokenizer,     AutoImageProcessor )  model = VisionTextDualEncoderModel.from_vision...

[View in documentation](README.md_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...derModel,     VisionTextDualEncoderProcessor,     AutoTokenizer,     AutoImageProcessor )  model = VisionTextDual...

[View in documentation](README.md_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...<!--- Copyright 2022 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `VisionTextDualEncoder`

Occurrences: 1

Context: ...issions and limitations under the License. -->  # VisionTextDualEncoder and CLIP model training examples  The following e...

[View in documentation](README.md_docs.md)

### `VisionTextDualEncoderModel`

Occurrences: 4

Context: ...model and a text encoder model Next, we create a [VisionTextDualEncoderModel](https://huggingface.co/docs/transformers/model_d...

[View in documentation](README.md_docs.md)

### `VisionTextDualEncoderProcessor`

Occurrences: 2

Context: ...mers import (     VisionTextDualEncoderModel,     VisionTextDualEncoderProcessor,     AutoTokenizer,     AutoImageProcessor )  mod...

[View in documentation](README.md_docs.md)

### `caption_column`

Occurrences: 1

Context: ...name=2017 \     --image_column image_path \     --caption_column caption \     --remove_unused_columns=False \    ...

[View in documentation](README.md_docs.md)

### `coc_dataset_script`

Occurrences: 1

Context: ...ally you should be able to load with the `ydshieh/coc_dataset_script` dataset loading script:  ```py import os import ...

[View in documentation](README.md_docs.md)

### `coco_dataset_script`

Occurrences: 2

Context: ...wd(), "data") ds = datasets.load_dataset("ydshieh/coco_dataset_script", "2017", data_dir=COCO_DIR) ```  ### Create a mo...

[View in documentation](README.md_docs.md)

### `data_dir`

Occurrences: 2

Context: ...ad_dataset("ydshieh/coco_dataset_script", "2017", data_dir=COCO_DIR) ```  ### Create a model from a vision e...

[View in documentation](README.md_docs.md)

### `dataset_config_name`

Occurrences: 1

Context: ...-dataset_name ydshieh/coco_dataset_script \     --dataset_config_name=2017 \     --image_column image_path \     --capt...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 1

Context: ..../clip-roberta \     --data_dir $PWD/data \     --dataset_name ydshieh/coco_dataset_script \     --dataset_confi...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 1

Context: ...--remove_unused_columns=False \     --do_train  --do_eval \     --per_device_train_batch_size="64" \     --...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 1

Context: ...ption \     --remove_unused_columns=False \     --do_train  --do_eval \     --per_device_train_batch_size="6...

[View in documentation](README.md_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...bookAI/roberta-base" )  tokenizer = AutoTokenizer.from_pretrained("FacebookAI/roberta-base") image_processor = Auto...

[View in documentation](README.md_docs.md)

### `from_vision_text_pretrained`

Occurrences: 1

Context: ...geProcessor )  model = VisionTextDualEncoderModel.from_vision_text_pretrained(     "openai/clip-vit-base-patch32", "FacebookAI/...

[View in documentation](README.md_docs.md)

### `image_column`

Occurrences: 1

Context: ...t_script \     --dataset_config_name=2017 \     --image_column image_path \     --caption_column caption \     -...

[View in documentation](README.md_docs.md)

### `image_path`

Occurrences: 1

Context: ...  --dataset_config_name=2017 \     --image_column image_path \     --caption_column caption \     --remove_unu...

[View in documentation](README.md_docs.md)

### `image_processor`

Occurrences: 2

Context: ...enizer.from_pretrained("FacebookAI/roberta-base") image_processor = AutoImageProcessor.from_pretrained("openai/clip...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 1

Context: ..." \     --per_device_eval_batch_size="64" \     --learning_rate="5e-5" --warmup_steps="0" --weight_decay 0.1 \   ...

[View in documentation](README.md_docs.md)

### `load_dataset`

Occurrences: 1

Context: ...= os.path.join(os.getcwd(), "data") ds = datasets.load_dataset("ydshieh/coco_dataset_script", "2017", data_dir=C...

[View in documentation](README.md_docs.md)

### `model_doc`

Occurrences: 1

Context: ...erModel](https://huggingface.co/docs/transformers/model_doc/vision-text-dual-encoder#visiontextdualencoder). ...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 1

Context: ...    --output_dir ./clip-roberta-finetuned \     --model_name_or_path ./clip-roberta \     --data_dir $PWD/data \     -...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 1

Context: ...in the model:  ```bash python run_clip.py \     --output_dir ./clip-roberta-finetuned \     --model_name_or_pa...

[View in documentation](README.md_docs.md)

### `per_device_eval_batch_size`

Occurrences: 1

Context: ... \     --per_device_train_batch_size="64" \     --per_device_eval_batch_size="64" \     --learning_rate="5e-5" --warmup_steps=...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...columns=False \     --do_train  --do_eval \     --per_device_train_batch_size="64" \     --per_device_eval_batch_size="64" \   ...

[View in documentation](README.md_docs.md)

### `push_to_hub`

Occurrences: 1

Context: ...-5" --warmup_steps="0" --weight_decay 0.1 \     --push_to_hub ``` ...

[View in documentation](README.md_docs.md)

### `remove_unused_columns`

Occurrences: 1

Context: ...image_path \     --caption_column caption \     --remove_unused_columns=False \     --do_train  --do_eval \     --per_dev...

[View in documentation](README.md_docs.md)

### `run_clip`

Occurrences: 1

Context: ...xample script to train the model:  ```bash python run_clip.py \     --output_dir ./clip-roberta-finetuned \ ...

[View in documentation](README.md_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ... tokenizer)  # save the model and processor model.save_pretrained("clip-roberta") processor.save_pretrained("clip-r...

[View in documentation](README.md_docs.md)

### `warmup_steps`

Occurrences: 1

Context: ...al_batch_size="64" \     --learning_rate="5e-5" --warmup_steps="0" --weight_decay 0.1 \     --push_to_hub ``` ...

[View in documentation](README.md_docs.md)

### `weight_decay`

Occurrences: 1

Context: ...\     --learning_rate="5e-5" --warmup_steps="0" --weight_decay 0.1 \     --push_to_hub ``` ...

[View in documentation](README.md_docs.md)

