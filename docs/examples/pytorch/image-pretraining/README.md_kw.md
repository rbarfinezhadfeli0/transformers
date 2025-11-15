# Keywords: README.md

**File**: `examples/pytorch/image-pretraining/README.md`
**Keywords extracted**: 59

---

## Keyword Index

### `AutoModelForImageClassification`

Occurrences: 2

Context: ...er which you can easily load the weights into a [`AutoModelForImageClassification`](https://huggingface.co/docs/transformers/model_...

[View in documentation](README.md_docs.md)

### `AutoModelForMaskedImageModeling`

Occurrences: 1

Context: ... library (concretely, any model supported by the `AutoModelForMaskedImageModeling` API) for masked image modeling as proposed in [S...

[View in documentation](README.md_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...<!--- Copyright 2022 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...best accuracy (87.8%) among methods that use only ImageNet-1K data.  The goal for the model is to predict ra...

[View in documentation](README.md_docs.md)

### `NielsRogge`

Occurrences: 1

Context: ...for improvement, open an issue on Github and tag @NielsRogge.   ## SimMIM  The `run_mim.py` script can be used...

[View in documentation](README.md_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...](https://huggingface.co/papers/2111.09886) using PyTorch.  <img src="https://huggingface.co/datasets/huggi...

[View in documentation](README.md_docs.md)

### `SwinConfig`

Occurrences: 2

Context: ...e it locally:  ```python from transformers import SwinConfig  IMAGE_SIZE = 192 PATCH_SIZE = 4 EMBED_DIM = 128 ...

[View in documentation](README.md_docs.md)

### `TrainingArguments`

Occurrences: 1

Context: ...cs/transformers/main_classes/trainer#transformers.TrainingArguments)).  We can also for instance replicate the pre-tr...

[View in documentation](README.md_docs.md)

### `base_learning_rate`

Occurrences: 2

Context: ...pix_loss \     --do_train \     --do_eval \     --base_learning_rate 1.5e-4 \     --lr_scheduler_type cosine \     --w...

[View in documentation](README.md_docs.md)

### `bool_masked_pos`

Occurrences: 3

Context: ...--remove_unused_columns False \     --label_names bool_masked_pos \     --do_train \     --do_eval \     --learning...

[View in documentation](README.md_docs.md)

### `config_name_or_path`

Occurrences: 1

Context: ...h your path):  ```bash !python run_mim.py \     --config_name_or_path path_to_config \     --model_type swin \     --ou...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 3

Context: ... python run_mim.py \     --model_type vit \     --dataset_name nateraw/image-folder \     --train_dir <path-to-t...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 5

Context: ...el_names bool_masked_pos \     --do_train \     --do_eval \     --learning_rate 2e-5 \     --weight_decay 0...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 5

Context: ...False \     --label_names bool_masked_pos \     --do_train \     --do_eval \     --learning_rate 2e-5 \     ...

[View in documentation](README.md_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...e_size=IMAGE_SIZE,     patch_size=PATCH_SIZE,     embed_dim=EMBED_DIM,     depths=DEPTHS,     num_heads=NUM_H...

[View in documentation](README.md_docs.md)

### `eval_strategy`

Occurrences: 3

Context: ...g_strategy steps \     --logging_steps 10 \     --eval_strategy epoch \     --save_strategy epoch \     --load_be...

[View in documentation](README.md_docs.md)

### `gradient_accumulation_steps`

Occurrences: 1

Context: ...`training_args.train_batch_size` * `training_args.gradient_accumulation_steps` * `training_args.world_size`.  This replicates t...

[View in documentation](README.md_docs.md)

### `image_size`

Occurrences: 1

Context: ...16, 32] WINDOW_SIZE = 6  config = SwinConfig(     image_size=IMAGE_SIZE,     patch_size=PATCH_SIZE,     embed_...

[View in documentation](README.md_docs.md)

### `label_names`

Occurrences: 5

Context: ...puts/ \     --remove_unused_columns False \     --label_names bool_masked_pos \     --do_train \     --do_eval ...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...sked_pos \     --do_train \     --do_eval \     --learning_rate 2e-5 \     --weight_decay 0.05 \     --num_train_...

[View in documentation](README.md_docs.md)

### `load_best_model_at_end`

Occurrences: 3

Context: ...trategy epoch \     --save_strategy epoch \     --load_best_model_at_end True \     --save_total_limit 3 \     --seed 1337...

[View in documentation](README.md_docs.md)

### `logging_steps`

Occurrences: 3

Context: ...tch_size 8 \     --logging_strategy steps \     --logging_steps 10 \     --eval_strategy epoch \     --save_strat...

[View in documentation](README.md_docs.md)

### `logging_strategy`

Occurrences: 3

Context: ...ze 8 \     --per_device_eval_batch_size 8 \     --logging_strategy steps \     --logging_steps 10 \     --eval_strat...

[View in documentation](README.md_docs.md)

### `lr_scheduler_type`

Occurrences: 1

Context: ...do_eval \     --base_learning_rate 1.5e-4 \     --lr_scheduler_type cosine \     --weight_decay 0.05 \     --num_trai...

[View in documentation](README.md_docs.md)

### `mae_pretraining_setting`

Occurrences: 1

Context: ...ets/huggingface/documentation-images/resolve/main/mae_pretraining_setting.png" alt="drawing" width="300"/>   <small> Origin...

[View in documentation](README.md_docs.md)

### `main_classes`

Occurrences: 1

Context: ...guments](https://huggingface.co/docs/transformers/main_classes/trainer#transformers.TrainingArguments)).  We can...

[View in documentation](README.md_docs.md)

### `mask_ratio`

Occurrences: 2

Context: ...ns False \     --label_names pixel_values \     --mask_ratio 0.75 \     --norm_pix_loss \     --do_train \    ...

[View in documentation](README.md_docs.md)

### `model_doc`

Occurrences: 3

Context: ...ke [ViT](https://huggingface.co/docs/transformers/model_doc/vit), [Swin Transformer](https://huggingface.co/d...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 2

Context: ...uggingface.co/). This can be done by setting the `model_name_or_path` argument to "google/vit-base-patch16-224-in21k" ...

[View in documentation](README.md_docs.md)

### `model_type`

Occurrences: 5

Context: ...6-224-in21k" for example (and not specifying the `model_type` argument).  ```bash !python run_mim.py \     --m...

[View in documentation](README.md_docs.md)

### `norm_pix_loss`

Occurrences: 2

Context: ...ames pixel_values \     --mask_ratio 0.75 \     --norm_pix_loss \     --do_train \     --do_eval \     --base_lea...

[View in documentation](README.md_docs.md)

### `num_heads`

Occurrences: 1

Context: ...,     embed_dim=EMBED_DIM,     depths=DEPTHS,     num_heads=NUM_HEADS,     window_size=WINDOW_SIZE, ) config....

[View in documentation](README.md_docs.md)

### `num_train_epochs`

Occurrences: 3

Context: ...rning_rate 2e-5 \     --weight_decay 0.05 \     --num_train_epochs 100 \     --per_device_train_batch_size 8 \     -...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 5

Context: ...!python run_mim.py \     --model_type vit \     --output_dir ./outputs/ \     --remove_unused_columns False \ ...

[View in documentation](README.md_docs.md)

### `patch_size`

Occurrences: 1

Context: ...nfig = SwinConfig(     image_size=IMAGE_SIZE,     patch_size=PATCH_SIZE,     embed_dim=EMBED_DIM,     depths=D...

[View in documentation](README.md_docs.md)

### `path_to_config`

Occurrences: 3

Context: ...indow_size=WINDOW_SIZE, ) config.save_pretrained("path_to_config") ```  Next, we can run the script by providing t...

[View in documentation](README.md_docs.md)

### `per_device_eval_batch_size`

Occurrences: 3

Context: ...100 \     --per_device_train_batch_size 8 \     --per_device_eval_batch_size 8 \     --logging_strategy steps \     --logging_...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 3

Context: ...t_decay 0.05 \     --num_train_epochs 100 \     --per_device_train_batch_size 8 \     --per_device_eval_batch_size 8 \     --lo...

[View in documentation](README.md_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...--remove_unused_columns False \     --label_names pixel_values \     --mask_ratio 0.75 \     --norm_pix_loss \  ...

[View in documentation](README.md_docs.md)

### `push_to_hub`

Occurrences: 1

Context: ...ing arguments:  ```bash python run_xxx.py \     --push_to_hub \     --push_to_hub_model_id <name-of-your-model>...

[View in documentation](README.md_docs.md)

### `push_to_hub_model_id`

Occurrences: 1

Context: ...ash python run_xxx.py \     --push_to_hub \     --push_to_hub_model_id <name-of-your-model> \     ... ```...

[View in documentation](README.md_docs.md)

### `remove_unused_columns`

Occurrences: 5

Context: ...el_type vit \     --output_dir ./outputs/ \     --remove_unused_columns False \     --label_names bool_masked_pos \     -...

[View in documentation](README.md_docs.md)

### `run_mae`

Occurrences: 3

Context: ...     --do_train \     --do_eval ```  ## MAE  The `run_mae.py` script can be used to pre-train a Vision Tran...

[View in documentation](README.md_docs.md)

### `run_mim`

Occurrences: 4

Context: ... on Github and tag @NielsRogge.   ## SimMIM  The `run_mim.py` script can be used to pre-train any Transform...

[View in documentation](README.md_docs.md)

### `run_xxx`

Occurrences: 1

Context: ...pt, pass the following arguments:  ```bash python run_xxx.py \     --push_to_hub \     --push_to_hub_model_...

[View in documentation](README.md_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...=NUM_HEADS,     window_size=WINDOW_SIZE, ) config.save_pretrained("path_to_config") ```  Next, we can run the scrip...

[View in documentation](README.md_docs.md)

### `save_strategy`

Occurrences: 3

Context: ...ging_steps 10 \     --eval_strategy epoch \     --save_strategy epoch \     --load_best_model_at_end True \     -...

[View in documentation](README.md_docs.md)

### `save_total_limit`

Occurrences: 3

Context: ...epoch \     --load_best_model_at_end True \     --save_total_limit 3 \     --seed 1337 ```  Here, we train for 100 e...

[View in documentation](README.md_docs.md)

### `simmim_architecture`

Occurrences: 1

Context: ...ets/huggingface/documentation-images/resolve/main/simmim_architecture.jpg" alt="drawing" width="300"/>   <small> SimMIM...

[View in documentation](README.md_docs.md)

### `train_batch_size`

Occurrences: 1

Context: ...training batch size is computed as `training_args.train_batch_size` * `training_args.gradient_accumulation_steps` * ...

[View in documentation](README.md_docs.md)

### `train_dir`

Occurrences: 2

Context: ...\     --dataset_name nateraw/image-folder \     --train_dir <path-to-train-root> \     --output_dir ./outputs...

[View in documentation](README.md_docs.md)

### `train_val_split`

Occurrences: 1

Context: ... sets   - To control the split amount, use the `--train_val_split` flag.   - To provide your own validation split i...

[View in documentation](README.md_docs.md)

### `training_args`

Occurrences: 3

Context: ...56. The total training batch size is computed as `training_args.train_batch_size` * `training_args.gradient_accum...

[View in documentation](README.md_docs.md)

### `validation_dir`

Occurrences: 1

Context: ...n split in its own directory, you can pass the `--validation_dir <path-to-val-root>` flag.   ## Sharing your model...

[View in documentation](README.md_docs.md)

### `vit_mae`

Occurrences: 1

Context: ...is:  ```bash python run_mae.py \     --model_type vit_mae \     --dataset_name nateraw/image-folder \     -...

[View in documentation](README.md_docs.md)

### `warmup_steps`

Occurrences: 1

Context: ...t_decay 0.05 \     --num_train_epochs 800 \     --warmup_steps 0.05 \     --per_device_train_batch_size 8 \     ...

[View in documentation](README.md_docs.md)

### `weight_decay`

Occurrences: 2

Context: ...     --do_eval \     --learning_rate 2e-5 \     --weight_decay 0.05 \     --num_train_epochs 100 \     --per_dev...

[View in documentation](README.md_docs.md)

### `window_size`

Occurrences: 1

Context: ...,     depths=DEPTHS,     num_heads=NUM_HEADS,     window_size=WINDOW_SIZE, ) config.save_pretrained("path_to_co...

[View in documentation](README.md_docs.md)

### `world_size`

Occurrences: 1

Context: ...rgs.gradient_accumulation_steps` * `training_args.world_size`.  This replicates the same hyperparameters as us...

[View in documentation](README.md_docs.md)

