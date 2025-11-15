# Keyword Map for `src/transformers/trainer.py`

## File Path and Links

- **Original File**: `../../src/transformers/trainer.py`
- **Documentation**: [`trainer.py_docs.md`](./trainer.py_docs.md)
- **Parent Folder**: `src/transformers`

## Keywords

This file contains 265 identified keywords and concepts:


### .

- **`.`**: Python module import: .
  - [View in documentation](./trainer.py_docs.md#.)
- **`.configuration_utils`**: Python module import: .configuration_utils
  - [View in documentation](./trainer.py_docs.md#.configuration_utils)
- **`.data.data_collator`**: Python module import: .data.data_collator
  - [View in documentation](./trainer.py_docs.md#.data.data_collator)
- **`.debug_utils`**: Python module import: .debug_utils
  - [View in documentation](./trainer.py_docs.md#.debug_utils)
- **`.feature_extraction_sequence_utils`**: Python module import: .feature_extraction_sequence_utils
  - [View in documentation](./trainer.py_docs.md#.feature_extraction_sequence_utils)
- **`.feature_extraction_utils`**: Python module import: .feature_extraction_utils
  - [View in documentation](./trainer.py_docs.md#.feature_extraction_utils)
- **`.hyperparameter_search`**: Python module import: .hyperparameter_search
  - [View in documentation](./trainer.py_docs.md#.hyperparameter_search)
- **`.image_processing_utils`**: Python module import: .image_processing_utils
  - [View in documentation](./trainer.py_docs.md#.image_processing_utils)
- **`.integrations`**: Python module import: .integrations
  - [View in documentation](./trainer.py_docs.md#.integrations)
- **`.integrations.deepspeed`**: Python module import: .integrations.deepspeed
  - [View in documentation](./trainer.py_docs.md#.integrations.deepspeed)
- **`.integrations.tpu`**: Python module import: .integrations.tpu
  - [View in documentation](./trainer.py_docs.md#.integrations.tpu)
- **`.modelcard`**: Python module import: .modelcard
  - [View in documentation](./trainer.py_docs.md#.modelcard)
- **`.modeling_outputs`**: Python module import: .modeling_outputs
  - [View in documentation](./trainer.py_docs.md#.modeling_outputs)
- **`.modeling_utils`**: Python module import: .modeling_utils
  - [View in documentation](./trainer.py_docs.md#.modeling_utils)
- **`.models.auto.modeling_auto`**: Python module import: .models.auto.modeling_auto
  - [View in documentation](./trainer.py_docs.md#.models.auto.modeling_auto)
- **`.optimization`**: Python module import: .optimization
  - [View in documentation](./trainer.py_docs.md#.optimization)
- **`.processing_utils`**: Python module import: .processing_utils
  - [View in documentation](./trainer.py_docs.md#.processing_utils)
- **`.pytorch_utils`**: Python module import: .pytorch_utils
  - [View in documentation](./trainer.py_docs.md#.pytorch_utils)
- **`.tokenization_utils_base`**: Python module import: .tokenization_utils_base
  - [View in documentation](./trainer.py_docs.md#.tokenization_utils_base)
- **`.trainer_callback`**: Python module import: .trainer_callback
  - [View in documentation](./trainer.py_docs.md#.trainer_callback)
- **`.trainer_pt_utils`**: Python module import: .trainer_pt_utils
  - [View in documentation](./trainer.py_docs.md#.trainer_pt_utils)
- **`.trainer_utils`**: Python module import: .trainer_utils
  - [View in documentation](./trainer.py_docs.md#.trainer_utils)
- **`.training_args`**: Python module import: .training_args
  - [View in documentation](./trainer.py_docs.md#.training_args)
- **`.utils`**: Python module import: .utils
  - [View in documentation](./trainer.py_docs.md#.utils)
- **`.utils.import_utils`**: Python module import: .utils.import_utils
  - [View in documentation](./trainer.py_docs.md#.utils.import_utils)
- **`.utils.notebook`**: Python module import: .utils.notebook
  - [View in documentation](./trainer.py_docs.md#.utils.notebook)
- **`.utils.quantization_config`**: Python module import: .utils.quantization_config
  - [View in documentation](./trainer.py_docs.md#.utils.quantization_config)

### _

- **`__init__`**: Python function: __init__
  - [View in documentation](./trainer.py_docs.md#__init__)
- **`__version__`**: Python module import: __version__
  - [View in documentation](./trainer.py_docs.md#__version__)
- **`_activate_neftune`**: Python function: _activate_neftune
  - [View in documentation](./trainer.py_docs.md#_activate_neftune)
- **`_add_sm_patterns_to_gitignore`**: Python function: _add_sm_patterns_to_gitignore
  - [View in documentation](./trainer.py_docs.md#_add_sm_patterns_to_gitignore)
- **`_align_special_tokens`**: Python function: _align_special_tokens
  - [View in documentation](./trainer.py_docs.md#_align_special_tokens)
- **`_apply_liger_kernel_to_instance`**: Python module import: _apply_liger_kernel_to_instance
  - [View in documentation](./trainer.py_docs.md#_apply_liger_kernel_to_instance)
- **`_deactivate_neftune`**: Python function: _deactivate_neftune
  - [View in documentation](./trainer.py_docs.md#_deactivate_neftune)
- **`_determine_best_metric`**: Python function: _determine_best_metric
  - [View in documentation](./trainer.py_docs.md#_determine_best_metric)
- **`_evaluate`**: Python function: _evaluate
  - [View in documentation](./trainer.py_docs.md#_evaluate)
- **`_finish_current_push`**: Python function: _finish_current_push
  - [View in documentation](./trainer.py_docs.md#_finish_current_push)
- **`_fsdp_qlora_plugin_updates`**: Python function: _fsdp_qlora_plugin_updates
  - [View in documentation](./trainer.py_docs.md#_fsdp_qlora_plugin_updates)
- **`_get_collator_with_removed_columns`**: Python function: _get_collator_with_removed_columns
  - [View in documentation](./trainer.py_docs.md#_get_collator_with_removed_columns)
- **`_get_dataloader`**: Python function: _get_dataloader
  - [View in documentation](./trainer.py_docs.md#_get_dataloader)
- **`_get_eval_sampler`**: Python function: _get_eval_sampler
  - [View in documentation](./trainer.py_docs.md#_get_eval_sampler)
- **`_get_fsdp_ckpt_kwargs`**: Python function: _get_fsdp_ckpt_kwargs
  - [View in documentation](./trainer.py_docs.md#_get_fsdp_ckpt_kwargs)
- **`_get_learning_rate`**: Python module import: _get_learning_rate
  - [View in documentation](./trainer.py_docs.md#_get_learning_rate)
- **`_get_num_items_in_batch`**: Python function: _get_num_items_in_batch
  - [View in documentation](./trainer.py_docs.md#_get_num_items_in_batch)
- **`_get_output_dir`**: Python function: _get_output_dir
  - [View in documentation](./trainer.py_docs.md#_get_output_dir)
- **`_get_train_sampler`**: Python function: _get_train_sampler
  - [View in documentation](./trainer.py_docs.md#_get_train_sampler)
- **`_hp_search_setup`**: Python function: _hp_search_setup
  - [View in documentation](./trainer.py_docs.md#_hp_search_setup)
- **`_IncompatibleKeys`**: Python module import: _IncompatibleKeys
  - [View in documentation](./trainer.py_docs.md#_incompatiblekeys)
- **`_inner_training_loop`**: Python function: _inner_training_loop
  - [View in documentation](./trainer.py_docs.md#_inner_training_loop)
- **`_is_attention_mask_causal`**: Python function: _is_attention_mask_causal
  - [View in documentation](./trainer.py_docs.md#_is_attention_mask_causal)
- **`_is_peft_model`**: Python function: _is_peft_model
  - [View in documentation](./trainer.py_docs.md#_is_peft_model)
- **`_issue_warnings_after_load`**: Python function: _issue_warnings_after_load
  - [View in documentation](./trainer.py_docs.md#_issue_warnings_after_load)
- **`_load_best_model`**: Python function: _load_best_model
  - [View in documentation](./trainer.py_docs.md#_load_best_model)
- **`_load_callback_state`**: Python function: _load_callback_state
  - [View in documentation](./trainer.py_docs.md#_load_callback_state)
- **`_load_from_checkpoint`**: Python function: _load_from_checkpoint
  - [View in documentation](./trainer.py_docs.md#_load_from_checkpoint)
- **`_load_optimizer_and_scheduler`**: Python function: _load_optimizer_and_scheduler
  - [View in documentation](./trainer.py_docs.md#_load_optimizer_and_scheduler)
- **`_load_rng_state`**: Python function: _load_rng_state
  - [View in documentation](./trainer.py_docs.md#_load_rng_state)
- **`_load_scaler`**: Python function: _load_scaler
  - [View in documentation](./trainer.py_docs.md#_load_scaler)
- **`_maybe_log_save_evaluate`**: Python function: _maybe_log_save_evaluate
  - [View in documentation](./trainer.py_docs.md#_maybe_log_save_evaluate)
- **`_move_model_to_device`**: Python function: _move_model_to_device
  - [View in documentation](./trainer.py_docs.md#_move_model_to_device)
- **`_nested_gather`**: Python function: _nested_gather
  - [View in documentation](./trainer.py_docs.md#_nested_gather)
- **`_prepare_context_parallel_inputs`**: Python function: _prepare_context_parallel_inputs
  - [View in documentation](./trainer.py_docs.md#_prepare_context_parallel_inputs)
- **`_prepare_input`**: Python function: _prepare_input
  - [View in documentation](./trainer.py_docs.md#_prepare_input)
- **`_prepare_inputs`**: Python function: _prepare_inputs
  - [View in documentation](./trainer.py_docs.md#_prepare_inputs)
- **`_push_from_checkpoint`**: Python function: _push_from_checkpoint
  - [View in documentation](./trainer.py_docs.md#_push_from_checkpoint)
- **`_remove_unused_columns`**: Python function: _remove_unused_columns
  - [View in documentation](./trainer.py_docs.md#_remove_unused_columns)
- **`_report_to_hp_search`**: Python function: _report_to_hp_search
  - [View in documentation](./trainer.py_docs.md#_report_to_hp_search)
- **`_rotate_checkpoints`**: Python function: _rotate_checkpoints
  - [View in documentation](./trainer.py_docs.md#_rotate_checkpoints)
- **`_save`**: Python function: _save
  - [View in documentation](./trainer.py_docs.md#_save)
- **`_save_checkpoint`**: Python function: _save_checkpoint
  - [View in documentation](./trainer.py_docs.md#_save_checkpoint)
- **`_save_optimizer_and_scheduler`**: Python function: _save_optimizer_and_scheduler
  - [View in documentation](./trainer.py_docs.md#_save_optimizer_and_scheduler)
- **`_save_rng_state`**: Python function: _save_rng_state
  - [View in documentation](./trainer.py_docs.md#_save_rng_state)
- **`_save_scaler`**: Python function: _save_scaler
  - [View in documentation](./trainer.py_docs.md#_save_scaler)
- **`_save_tpu`**: Python function: _save_tpu
  - [View in documentation](./trainer.py_docs.md#_save_tpu)
- **`_set_signature_columns_if_needed`**: Python function: _set_signature_columns_if_needed
  - [View in documentation](./trainer.py_docs.md#_set_signature_columns_if_needed)
- **`_sorted_checkpoints`**: Python function: _sorted_checkpoints
  - [View in documentation](./trainer.py_docs.md#_sorted_checkpoints)
- **`_tune_save_checkpoint`**: Python function: _tune_save_checkpoint
  - [View in documentation](./trainer.py_docs.md#_tune_save_checkpoint)
- **`_wrap_model`**: Python function: _wrap_model
  - [View in documentation](./trainer.py_docs.md#_wrap_model)

### A

- **`accelerate`**: Python module import: accelerate
  - [View in documentation](./trainer.py_docs.md#accelerate)
- **`accelerate.state`**: Python module import: accelerate.state
  - [View in documentation](./trainer.py_docs.md#accelerate.state)
- **`accelerate.utils`**: Python module import: accelerate.utils
  - [View in documentation](./trainer.py_docs.md#accelerate.utils)
- **`accelerate.utils.memory`**: Python module import: accelerate.utils.memory
  - [View in documentation](./trainer.py_docs.md#accelerate.utils.memory)
- **`Accelerator`**: Python module import: Accelerator
  - [View in documentation](./trainer.py_docs.md#accelerator)
- **`AcceleratorState`**: Python module import: AcceleratorState
  - [View in documentation](./trainer.py_docs.md#acceleratorstate)
- **`Adafactor`**: Python module import: Adafactor
  - [View in documentation](./trainer.py_docs.md#adafactor)
- **`AdaLomo`**: Python module import: AdaLomo
  - [View in documentation](./trainer.py_docs.md#adalomo)
- **`AdamW`**: Python module import: AdamW
  - [View in documentation](./trainer.py_docs.md#adamw)
- **`AdamW4bit`**: Python module import: AdamW4bit
  - [View in documentation](./trainer.py_docs.md#adamw4bit)
- **`AdamWScheduleFree`**: Python module import: AdamWScheduleFree
  - [View in documentation](./trainer.py_docs.md#adamwschedulefree)
- **`add_callback`**: Python function: add_callback
  - [View in documentation](./trainer.py_docs.md#add_callback)
- **`AdEMAMix`**: Python module import: AdEMAMix
  - [View in documentation](./trainer.py_docs.md#ademamix)
- **`ALL_HYPERPARAMETER_SEARCH_BACKENDS`**: Python module import: ALL_HYPERPARAMETER_SEARCH_BACKENDS
  - [View in documentation](./trainer.py_docs.md#all_hyperparameter_search_backends)
- **`and`**: Python class: and
  - [View in documentation](./trainer.py_docs.md#and)
- **`AnyPrecisionAdamW`**: Python module import: AnyPrecisionAdamW
  - [View in documentation](./trainer.py_docs.md#anyprecisionadamw)
- **`apex.optimizers`**: Python module import: apex.optimizers
  - [View in documentation](./trainer.py_docs.md#apex.optimizers)
- **`apollo_torch`**: Python module import: apollo_torch
  - [View in documentation](./trainer.py_docs.md#apollo_torch)
- **`APOLLOAdamW`**: Python module import: APOLLOAdamW
  - [View in documentation](./trainer.py_docs.md#apolloadamw)
- **`auto_wrapper_callable`**: Python function: auto_wrapper_callable
  - [View in documentation](./trainer.py_docs.md#auto_wrapper_callable)
- **`autocast_smart_context_manager`**: Python function: autocast_smart_context_manager
  - [View in documentation](./trainer.py_docs.md#autocast_smart_context_manager)

### B

- **`BaseImageProcessor`**: Python module import: BaseImageProcessor
  - [View in documentation](./trainer.py_docs.md#baseimageprocessor)
- **`bitsandbytes`**: Python module import: bitsandbytes
  - [View in documentation](./trainer.py_docs.md#bitsandbytes)
- **`bitsandbytes.optim`**: Python module import: bitsandbytes.optim
  - [View in documentation](./trainer.py_docs.md#bitsandbytes.optim)

### C

- **`call_model_init`**: Python function: call_model_init
  - [View in documentation](./trainer.py_docs.md#call_model_init)
- **`Callable`**: Python module import: Callable
  - [View in documentation](./trainer.py_docs.md#callable)
- **`CausalLMOutputWithPast`**: Python module import: CausalLMOutputWithPast
  - [View in documentation](./trainer.py_docs.md#causallmoutputwithpast)
- **`checkpoint_module`**: Python module import: checkpoint_module
  - [View in documentation](./trainer.py_docs.md#checkpoint_module)
- **`clear_device_cache`**: Python module import: clear_device_cache
  - [View in documentation](./trainer.py_docs.md#clear_device_cache)
- **`collections.abc`**: Python module import: collections.abc
  - [View in documentation](./trainer.py_docs.md#collections.abc)
- **`CommitInfo`**: Python module import: CommitInfo
  - [View in documentation](./trainer.py_docs.md#commitinfo)
- **`compare_trainer_and_checkpoint_args`**: Python function: compare_trainer_and_checkpoint_args
  - [View in documentation](./trainer.py_docs.md#compare_trainer_and_checkpoint_args)
- **`compute_loss`**: Python function: compute_loss
  - [View in documentation](./trainer.py_docs.md#compute_loss)
- **`compute_loss_context_manager`**: Python function: compute_loss_context_manager
  - [View in documentation](./trainer.py_docs.md#compute_loss_context_manager)
- **`consolidate_sharded_model_checkpoints`**: Python module import: consolidate_sharded_model_checkpoints
  - [View in documentation](./trainer.py_docs.md#consolidate_sharded_model_checkpoints)
- **`contextlib`**: Python module import: contextlib
  - [View in documentation](./trainer.py_docs.md#contextlib)
- **`create_accelerator_and_postprocess`**: Python function: create_accelerator_and_postprocess
  - [View in documentation](./trainer.py_docs.md#create_accelerator_and_postprocess)
- **`create_model_card`**: Python function: create_model_card
  - [View in documentation](./trainer.py_docs.md#create_model_card)
- **`create_optimizer`**: Python function: create_optimizer
  - [View in documentation](./trainer.py_docs.md#create_optimizer)
- **`create_optimizer_and_scheduler`**: Python function: create_optimizer_and_scheduler
  - [View in documentation](./trainer.py_docs.md#create_optimizer_and_scheduler)
- **`create_scheduler`**: Python function: create_scheduler
  - [View in documentation](./trainer.py_docs.md#create_scheduler)

### D

- **`DataCollator`**: Python module import: DataCollator
  - [View in documentation](./trainer.py_docs.md#datacollator)
- **`DataLoader`**: Python module import: DataLoader
  - [View in documentation](./trainer.py_docs.md#dataloader)
- **`datasets`**: Python module import: datasets
  - [View in documentation](./trainer.py_docs.md#datasets)
- **`DebugOption`**: Python module import: DebugOption
  - [View in documentation](./trainer.py_docs.md#debugoption)
- **`deepspeed_init`**: Python module import: deepspeed_init
  - [View in documentation](./trainer.py_docs.md#deepspeed_init)
- **`DeepSpeedPlugin`**: Python module import: DeepSpeedPlugin
  - [View in documentation](./trainer.py_docs.md#deepspeedplugin)
- **`DeepSpeedSchedulerWrapper`**: Python module import: DeepSpeedSchedulerWrapper
  - [View in documentation](./trainer.py_docs.md#deepspeedschedulerwrapper)

### E

- **`evaluate`**: Python function: evaluate
  - [View in documentation](./trainer.py_docs.md#evaluate)
- **`evaluation_loop`**: Python function: evaluation_loop
  - [View in documentation](./trainer.py_docs.md#evaluation_loop)

### F

- **`FeatureExtractionMixin`**: Python module import: FeatureExtractionMixin
  - [View in documentation](./trainer.py_docs.md#featureextractionmixin)
- **`floating_point_ops`**: Python function: floating_point_ops
  - [View in documentation](./trainer.py_docs.md#floating_point_ops)
- **`found`**: Python class: found
  - [View in documentation](./trainer.py_docs.md#found)
- **`fsdp_auto_wrap_policy`**: Python module import: fsdp_auto_wrap_policy
  - [View in documentation](./trainer.py_docs.md#fsdp_auto_wrap_policy)
- **`FullyShardedDataParallelPlugin`**: Python module import: FullyShardedDataParallelPlugin
  - [View in documentation](./trainer.py_docs.md#fullyshardeddataparallelplugin)
- **`functools`**: Python module import: functools
  - [View in documentation](./trainer.py_docs.md#functools)
- **`FusedAdam`**: Python module import: FusedAdam
  - [View in documentation](./trainer.py_docs.md#fusedadam)
- **`FusedAdamW`**: Python module import: FusedAdamW
  - [View in documentation](./trainer.py_docs.md#fusedadamw)

### G

- **`galore_torch`**: Python module import: galore_torch
  - [View in documentation](./trainer.py_docs.md#galore_torch)
- **`GaLoreAdafactor`**: Python module import: GaLoreAdafactor
  - [View in documentation](./trainer.py_docs.md#galoreadafactor)
- **`get_batch_samples`**: Python function: get_batch_samples
  - [View in documentation](./trainer.py_docs.md#get_batch_samples)
- **`get_decay_parameter_names`**: Python function: get_decay_parameter_names
  - [View in documentation](./trainer.py_docs.md#get_decay_parameter_names)
- **`get_eval_dataloader`**: Python function: get_eval_dataloader
  - [View in documentation](./trainer.py_docs.md#get_eval_dataloader)
- **`get_learning_rates`**: Python function: get_learning_rates
  - [View in documentation](./trainer.py_docs.md#get_learning_rates)
- **`get_num_trainable_parameters`**: Python function: get_num_trainable_parameters
  - [View in documentation](./trainer.py_docs.md#get_num_trainable_parameters)
- **`get_optimizer_cls_and_kwargs`**: Python function: get_optimizer_cls_and_kwargs
  - [View in documentation](./trainer.py_docs.md#get_optimizer_cls_and_kwargs)
- **`get_optimizer_group`**: Python function: get_optimizer_group
  - [View in documentation](./trainer.py_docs.md#get_optimizer_group)
- **`get_test_dataloader`**: Python function: get_test_dataloader
  - [View in documentation](./trainer.py_docs.md#get_test_dataloader)
- **`get_total_train_batch_size`**: Python function: get_total_train_batch_size
  - [View in documentation](./trainer.py_docs.md#get_total_train_batch_size)
- **`get_tp_size`**: Python function: get_tp_size
  - [View in documentation](./trainer.py_docs.md#get_tp_size)
- **`get_train_dataloader`**: Python function: get_train_dataloader
  - [View in documentation](./trainer.py_docs.md#get_train_dataloader)
- **`glob`**: Python module import: glob
  - [View in documentation](./trainer.py_docs.md#glob)
- **`grokadamw`**: Python module import: grokadamw
  - [View in documentation](./trainer.py_docs.md#grokadamw)
- **`GrokAdamW`**: Python module import: GrokAdamW
  - [View in documentation](./trainer.py_docs.md#grokadamw)

### H

- **`HfTrainerDeepSpeedConfig`**: Python module import: HfTrainerDeepSpeedConfig
  - [View in documentation](./trainer.py_docs.md#hftrainerdeepspeedconfig)
- **`huggingface_hub`**: Python module import: huggingface_hub
  - [View in documentation](./trainer.py_docs.md#huggingface_hub)
- **`huggingface_hub.utils`**: Python module import: huggingface_hub.utils
  - [View in documentation](./trainer.py_docs.md#huggingface_hub.utils)
- **`hyperparameter_search`**: Python function: hyperparameter_search
  - [View in documentation](./trainer.py_docs.md#hyperparameter_search)

### I

- **`implicit_replication`**: Python module import: implicit_replication
  - [View in documentation](./trainer.py_docs.md#implicit_replication)
- **`importlib.metadata`**: Python module import: importlib.metadata
  - [View in documentation](./trainer.py_docs.md#importlib.metadata)
- **`in`**: Python class: in
  - [View in documentation](./trainer.py_docs.md#in)
- **`init_hf_repo`**: Python function: init_hf_repo
  - [View in documentation](./trainer.py_docs.md#init_hf_repo)
- **`inspect`**: Python module import: inspect
  - [View in documentation](./trainer.py_docs.md#inspect)
- **`is`**: Python class: is
  - [View in documentation](./trainer.py_docs.md#is)
- **`is_local_process_zero`**: Python function: is_local_process_zero
  - [View in documentation](./trainer.py_docs.md#is_local_process_zero)
- **`is_world_process_zero`**: Python function: is_world_process_zero
  - [View in documentation](./trainer.py_docs.md#is_world_process_zero)

### J

- **`json`**: Python module import: json
  - [View in documentation](./trainer.py_docs.md#json)

### L

- **`liger_kernel.transformers`**: Python module import: liger_kernel.transformers
  - [View in documentation](./trainer.py_docs.md#liger_kernel.transformers)
- **`log`**: Python function: log
  - [View in documentation](./trainer.py_docs.md#log)
- **`lomo_optim`**: Python module import: lomo_optim
  - [View in documentation](./trainer.py_docs.md#lomo_optim)

### M

- **`math`**: Python module import: math
  - [View in documentation](./trainer.py_docs.md#math)
- **`model_has_generation_config`**: Python class: model_has_generation_config
  - [View in documentation](./trainer.py_docs.md#model_has_generation_config)

### N

- **`nn`**: Python module import: nn
  - [View in documentation](./trainer.py_docs.md#nn)
- **`NotebookProgressCallback`**: Python module import: NotebookProgressCallback
  - [View in documentation](./trainer.py_docs.md#notebookprogresscallback)
- **`NpuFusedAdamW`**: Python module import: NpuFusedAdamW
  - [View in documentation](./trainer.py_docs.md#npufusedadamw)
- **`num_examples`**: Python function: num_examples
  - [View in documentation](./trainer.py_docs.md#num_examples)
- **`num_tokens`**: Python function: num_tokens
  - [View in documentation](./trainer.py_docs.md#num_tokens)
- **`numpy`**: Python module import: numpy
  - [View in documentation](./trainer.py_docs.md#numpy)

### O

- **`opt_load_hook`**: Python function: opt_load_hook
  - [View in documentation](./trainer.py_docs.md#opt_load_hook)
- **`optimi`**: Python module import: optimi
  - [View in documentation](./trainer.py_docs.md#optimi)
- **`optimizer_hook`**: Python function: optimizer_hook
  - [View in documentation](./trainer.py_docs.md#optimizer_hook)
- **`OptimizerNames`**: Python module import: OptimizerNames
  - [View in documentation](./trainer.py_docs.md#optimizernames)
- **`optuna`**: Python module import: optuna
  - [View in documentation](./trainer.py_docs.md#optuna)
- **`or`**: Python class: or
  - [View in documentation](./trainer.py_docs.md#or)
- **`os`**: Python module import: os
  - [View in documentation](./trainer.py_docs.md#os)

### P

- **`packaging`**: Python module import: packaging
  - [View in documentation](./trainer.py_docs.md#packaging)
- **`ParallelismConfig`**: Python module import: ParallelismConfig
  - [View in documentation](./trainer.py_docs.md#parallelismconfig)
- **`partial`**: Python module import: partial
  - [View in documentation](./trainer.py_docs.md#partial)
- **`patched_optimizer_step`**: Python function: patched_optimizer_step
  - [View in documentation](./trainer.py_docs.md#patched_optimizer_step)
- **`Path`**: Python module import: Path
  - [View in documentation](./trainer.py_docs.md#path)
- **`pathlib`**: Python module import: pathlib
  - [View in documentation](./trainer.py_docs.md#pathlib)
- **`peft`**: Python module import: peft
  - [View in documentation](./trainer.py_docs.md#peft)
- **`peft.utils.other`**: Python module import: peft.utils.other
  - [View in documentation](./trainer.py_docs.md#peft.utils.other)
- **`PeftConfig`**: Python module import: PeftConfig
  - [View in documentation](./trainer.py_docs.md#peftconfig)
- **`PeftMixedModel`**: Python module import: PeftMixedModel
  - [View in documentation](./trainer.py_docs.md#peftmixedmodel)
- **`PeftModel`**: Python module import: PeftModel
  - [View in documentation](./trainer.py_docs.md#peftmodel)
- **`pop_callback`**: Python function: pop_callback
  - [View in documentation](./trainer.py_docs.md#pop_callback)
- **`predict`**: Python function: predict
  - [View in documentation](./trainer.py_docs.md#predict)
- **`prediction_step`**: Python function: prediction_step
  - [View in documentation](./trainer.py_docs.md#prediction_step)
- **`PreTrainedConfig`**: Python module import: PreTrainedConfig
  - [View in documentation](./trainer.py_docs.md#pretrainedconfig)
- **`PreTrainedModel`**: Python module import: PreTrainedModel
  - [View in documentation](./trainer.py_docs.md#pretrainedmodel)
- **`PreTrainedTokenizerBase`**: Python module import: PreTrainedTokenizerBase
  - [View in documentation](./trainer.py_docs.md#pretrainedtokenizerbase)
- **`ProcessorMixin`**: Python module import: ProcessorMixin
  - [View in documentation](./trainer.py_docs.md#processormixin)
- **`propagate_args_to_deepspeed`**: Python function: propagate_args_to_deepspeed
  - [View in documentation](./trainer.py_docs.md#propagate_args_to_deepspeed)
- **`push_to_hub`**: Python function: push_to_hub
  - [View in documentation](./trainer.py_docs.md#push_to_hub)

### Q

- **`QuantizationMethod`**: Python module import: QuantizationMethod
  - [View in documentation](./trainer.py_docs.md#quantizationmethod)

### R

- **`RAdamScheduleFree`**: Python module import: RAdamScheduleFree
  - [View in documentation](./trainer.py_docs.md#radamschedulefree)
- **`random`**: Python module import: random
  - [View in documentation](./trainer.py_docs.md#random)
- **`ray.tune`**: Python module import: ray.tune
  - [View in documentation](./trainer.py_docs.md#ray.tune)
- **`re`**: Python module import: re
  - [View in documentation](./trainer.py_docs.md#re)
- **`remove_callback`**: Python function: remove_callback
  - [View in documentation](./trainer.py_docs.md#remove_callback)
- **`requires`**: Python module import: requires
  - [View in documentation](./trainer.py_docs.md#requires)

### S

- **`safe_globals`**: Python function: safe_globals
  - [View in documentation](./trainer.py_docs.md#safe_globals)
- **`safetensors.torch`**: Python module import: safetensors.torch
  - [View in documentation](./trainer.py_docs.md#safetensors.torch)
- **`save_model`**: Python function: save_model
  - [View in documentation](./trainer.py_docs.md#save_model)
- **`schedulefree`**: Python module import: schedulefree
  - [View in documentation](./trainer.py_docs.md#schedulefree)
- **`SequenceFeatureExtractor`**: Python module import: SequenceFeatureExtractor
  - [View in documentation](./trainer.py_docs.md#sequencefeatureextractor)
- **`set_initial_training_values`**: Python function: set_initial_training_values
  - [View in documentation](./trainer.py_docs.md#set_initial_training_values)
- **`setup_low_rank_optimizer`**: Python function: setup_low_rank_optimizer
  - [View in documentation](./trainer.py_docs.md#setup_low_rank_optimizer)
- **`shard_output`**: Python function: shard_output
  - [View in documentation](./trainer.py_docs.md#shard_output)
- **`shutil`**: Python module import: shutil
  - [View in documentation](./trainer.py_docs.md#shutil)
- **`smdistributed.modelparallel.torch`**: Python module import: smdistributed.modelparallel.torch
  - [View in documentation](./trainer.py_docs.md#smdistributed.modelparallel.torch)
- **`smp_forward_backward`**: Python module import: smp_forward_backward
  - [View in documentation](./trainer.py_docs.md#smp_forward_backward)
- **`StableAdamW`**: Python module import: StableAdamW
  - [View in documentation](./trainer.py_docs.md#stableadamw)
- **`store_flos`**: Python function: store_flos
  - [View in documentation](./trainer.py_docs.md#store_flos)
- **`syncfree`**: Python module import: syncfree
  - [View in documentation](./trainer.py_docs.md#syncfree)
- **`sys`**: Python module import: sys
  - [View in documentation](./trainer.py_docs.md#sys)

### T

- **`tempfile`**: Python module import: tempfile
  - [View in documentation](./trainer.py_docs.md#tempfile)
- **`time`**: Python module import: time
  - [View in documentation](./trainer.py_docs.md#time)
- **`to`**: Python class: to
  - [View in documentation](./trainer.py_docs.md#to)
- **`TODO`**: Action item: in the future support only specific min PEFT versi
  - [View in documentation](./trainer.py_docs.md#todo)
- **`torch`**: Python module import: torch
  - [View in documentation](./trainer.py_docs.md#torch)
- **`torch.distributed`**: Python module import: torch.distributed
  - [View in documentation](./trainer.py_docs.md#torch.distributed)
- **`torch.distributed._tensor.experimental`**: Python module import: torch.distributed._tensor.experimental
  - [View in documentation](./trainer.py_docs.md#torch.distributed._tensor.experimental)
- **`torch.nn.modules.module`**: Python module import: torch.nn.modules.module
  - [View in documentation](./trainer.py_docs.md#torch.nn.modules.module)
- **`torch.optim`**: Python module import: torch.optim
  - [View in documentation](./trainer.py_docs.md#torch.optim)
- **`torch.utils.data`**: Python module import: torch.utils.data
  - [View in documentation](./trainer.py_docs.md#torch.utils.data)
- **`torch_npu.optim`**: Python module import: torch_npu.optim
  - [View in documentation](./trainer.py_docs.md#torch_npu.optim)
- **`torch_xla`**: Python module import: torch_xla
  - [View in documentation](./trainer.py_docs.md#torch_xla)
- **`torch_xla.amp.syncfree`**: Python module import: torch_xla.amp.syncfree
  - [View in documentation](./trainer.py_docs.md#torch_xla.amp.syncfree)
- **`torch_xla.core.xla_model`**: Python module import: torch_xla.core.xla_model
  - [View in documentation](./trainer.py_docs.md#torch_xla.core.xla_model)
- **`torch_xla.debug.metrics`**: Python module import: torch_xla.debug.metrics
  - [View in documentation](./trainer.py_docs.md#torch_xla.debug.metrics)
- **`torch_xla.distributed.fsdp`**: Python module import: torch_xla.distributed.fsdp
  - [View in documentation](./trainer.py_docs.md#torch_xla.distributed.fsdp)
- **`torch_xla.distributed.fsdp.wrap`**: Python module import: torch_xla.distributed.fsdp.wrap
  - [View in documentation](./trainer.py_docs.md#torch_xla.distributed.fsdp.wrap)
- **`torch_xla.distributed.spmd`**: Python module import: torch_xla.distributed.spmd
  - [View in documentation](./trainer.py_docs.md#torch_xla.distributed.spmd)
- **`torch_xla.experimental.spmd_fully_sharded_data_parallel`**: Python module import: torch_xla.experimental.spmd_fully_sharded_data_parallel
  - [View in documentation](./trainer.py_docs.md#torch_xla.experimental.spmd_fully_sharded_data_parallel)
- **`torch_xla.runtime`**: Python module import: torch_xla.runtime
  - [View in documentation](./trainer.py_docs.md#torch_xla.runtime)
- **`torchao.optim`**: Python module import: torchao.optim
  - [View in documentation](./trainer.py_docs.md#torchao.optim)
- **`torchao.prototype.low_bit_optim`**: Python module import: torchao.prototype.low_bit_optim
  - [View in documentation](./trainer.py_docs.md#torchao.prototype.low_bit_optim)
- **`torchdistx.optimizers`**: Python module import: torchdistx.optimizers
  - [View in documentation](./trainer.py_docs.md#torchdistx.optimizers)
- **`TorchDynamoPlugin`**: Python module import: TorchDynamoPlugin
  - [View in documentation](./trainer.py_docs.md#torchdynamoplugin)
- **`tpu_spmd_dataloader`**: Python module import: tpu_spmd_dataloader
  - [View in documentation](./trainer.py_docs.md#tpu_spmd_dataloader)
- **`train`**: Python function: train
  - [View in documentation](./trainer.py_docs.md#train)
- **`Trainer`**: Python class: Trainer
  - [View in documentation](./trainer.py_docs.md#trainer)
- **`training_step`**: Python function: training_step
  - [View in documentation](./trainer.py_docs.md#training_step)
- **`TrainingSummary`**: Python module import: TrainingSummary
  - [View in documentation](./trainer.py_docs.md#trainingsummary)
- **`transformers.integrations.deepspeed`**: Python module import: transformers.integrations.deepspeed
  - [View in documentation](./trainer.py_docs.md#transformers.integrations.deepspeed)
- **`TYPE_CHECKING`**: Python module import: TYPE_CHECKING
  - [View in documentation](./trainer.py_docs.md#type_checking)
- **`typing`**: Python module import: typing
  - [View in documentation](./trainer.py_docs.md#typing)

### U

- **`URL`**: Referenced URL: http://www.apache.org/licenses/LICENSE-2.0
  - [View in documentation](./trainer.py_docs.md#url)
- **`used`**: Python class: used
  - [View in documentation](./trainer.py_docs.md#used)

### V

- **`version`**: Python module import: version
  - [View in documentation](./trainer.py_docs.md#version)

### W

- **`wandb`**: Python module import: wandb
  - [View in documentation](./trainer.py_docs.md#wandb)
- **`warnings`**: Python module import: warnings
  - [View in documentation](./trainer.py_docs.md#warnings)
- **`with`**: Python class: with
  - [View in documentation](./trainer.py_docs.md#with)

### X

- **`XlaFullyShardedDataParallel`**: Python module import: XlaFullyShardedDataParallel
  - [View in documentation](./trainer.py_docs.md#xlafullyshardeddataparallel)

### Y

- **`you`**: Python class: you
  - [View in documentation](./trainer.py_docs.md#you)


## File Type Keywords

- **Extension**: `.py`
- **Category**: Python Source Code
- **Location**: `src/transformers`

## Keyword → Section Map

Links to relevant sections in the documentation:

- [File Metadata](./trainer.py_docs.md#file-metadata)
- [Original Source](./trainer.py_docs.md#original-source)
- [High-Level Overview](./trainer.py_docs.md#high-level-overview)
- [Detailed Walkthrough](./trainer.py_docs.md#detailed-walkthrough)
- [Design & Architecture](./trainer.py_docs.md#design--architecture)
- [Performance & Complexity](./trainer.py_docs.md#performance--complexity)
- [Security & Safety](./trainer.py_docs.md#security--safety-considerations)
- [Testing & Usage](./trainer.py_docs.md#testing--usage-notes)

---

*This keyword index was automatically generated as part of a comprehensive repository documentation system.*
