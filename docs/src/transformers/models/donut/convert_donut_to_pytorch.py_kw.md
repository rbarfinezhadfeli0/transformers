# Keywords: convert_donut_to_pytorch.py

**File**: `src/transformers/models/donut/convert_donut_to_pytorch.py`
**Keywords extracted**: 86

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `DonutImageProcessor`

Occurrences: 2

Context: ...import DonutModel  from transformers import (     DonutImageProcessor,     DonutProcessor,     DonutSwinConfig,     Don...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `DonutModel`

Occurrences: 2

Context: ...om datasets import load_dataset from donut import DonutModel  from transformers import (     DonutImageProcess...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `DonutProcessor`

Occurrences: 2

Context: ...ransformers import (     DonutImageProcessor,     DonutProcessor,     DonutSwinConfig,     DonutSwinModel,     MBa...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `DonutSwinConfig`

Occurrences: 2

Context: ...     DonutImageProcessor,     DonutProcessor,     DonutSwinConfig,     DonutSwinModel,     MBartConfig,     MBartFo...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `DonutSwinModel`

Occurrences: 2

Context: ...sor,     DonutProcessor,     DonutSwinConfig,     DonutSwinModel,     MBartConfig,     MBartForCausalLM,     Visio...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 3

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... buffer             # and model doesn't use final LayerNorms for the encoder             pass         else:   ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...sk_prompt = "hello world"     else:         raise ValueError("Model name not supported")     prompt_tensors = ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 2

Context: ...Model,     MBartConfig,     MBartForCausalLM,     VisionEncoderDecoderModel,     XLMRobertaTokenizerFast, )   def get_configs...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="naver-c...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...r=True,         is_encoder_decoder=False,         add_cross_attention=True,         decoder_layers=original_config.deco...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `add_final_layer_norm`

Occurrences: 1

Context: ...okens.json)         scale_embedding=True,         add_final_layer_norm=True,     )      return encoder_config, decoder_c...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...s = original_model.decoder.tokenizer(task_prompt, add_special_tokens=False, return_tensors="pt")[         "input_ids" ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `added_tokens`

Occurrences: 1

Context: ...ocab of XLMRobertaTokenizer, see repo on the hub (added_tokens.json)         scale_embedding=True,         add_f...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `align_long_axis`

Occurrences: 1

Context: ...         do_align_long_axis=original_model.config.align_long_axis, size=original_model.config.input_size[::-1]     ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `all_head_size`

Occurrences: 1

Context: ...ayers[layer_num].blocks[block_num].attention.self.all_head_size              if "weight" in key:                 ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... URL: https://github.com/clovaai/donut"""  import argparse  import torch from datasets import load_dataset f...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `attn_mask`

Occurrences: 2

Context: ...       val[-dim:]                 )         elif "attn_mask" in key or key in ["encoder.model.norm.weight", "...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `block_num`

Occurrences: 8

Context: ...        layer_num = int(key_split[3])             block_num = int(key_split[5])             dim = model.encod...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...ush_to_hub("nielsr/" + model_name.split("/")[-1], commit_message="Update model")         processor.push_to_hub("ni...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `convert_donut_checkpoint`

Occurrences: 2

Context: ...key(key)] = val      return orig_state_dict   def convert_donut_checkpoint(model_name, pytorch_dump_folder_path=None, push_t...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...= "encoder.layernorm.bias"      return name   def convert_state_dict(orig_state_dict, model):     for key in orig_stat...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...vaai/donut"""  import argparse  import torch from datasets import load_dataset from donut import DonutModel ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `decoder_config`

Occurrences: 4

Context: ...fig.window_size,         embed_dim=128,     )     decoder_config = MBartConfig(         is_decoder=True,         i...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...rs, None).logits     logits = model(pixel_values, decoder_input_ids=prompt_tensors).logits     assert torch.allclose(...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `decoder_layer`

Occurrences: 1

Context: ...tion=True,         decoder_layers=original_config.decoder_layer,         max_position_embeddings=original_config....

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...=False,         add_cross_attention=True,         decoder_layers=original_config.decoder_layer,         max_positi...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `do_align_long_axis`

Occurrences: 1

Context: ...   image_processor = DonutImageProcessor(         do_align_long_axis=original_model.config.align_long_axis, size=origi...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `donut`

Occurrences: 12

Context: ... """Convert Donut checkpoints using the original `donut-python` library. URL: https://github.com/clovaai/...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ... window_size=original_config.window_size,         embed_dim=128,     )     decoder_config = MBartConfig(     ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `encoder_config`

Occurrences: 4

Context: ...s(model):     original_config = model.config      encoder_config = DonutSwinConfig(         image_size=original_co...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `encoder_layer`

Occurrences: 1

Context: ...     patch_size=4,         depths=original_config.encoder_layer,         num_heads=[4, 8, 16, 32],         window...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ad original model     original_model = DonutModel.from_pretrained(model_name).eval()      # load HuggingFace model ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...MRobertaTokenizerFast.from_pretrained(model_name, from_slow=True)     image_processor = DonutImageProcessor( ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `get_configs`

Occurrences: 2

Context: ...ecoderModel,     XLMRobertaTokenizerFast, )   def get_configs(model):     original_config = model.config      e...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...t.from_pretrained(model_name, from_slow=True)     image_processor = DonutImageProcessor(         do_align_long_axis...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...ig      encoder_config = DonutSwinConfig(         image_size=original_config.input_size,         patch_size=4,...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...cial_tokens=False, return_tensors="pt")[         "input_ids"     ]      original_patch_embed = original_model...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `input_size`

Occurrences: 2

Context: ...nutSwinConfig(         image_size=original_config.input_size,         patch_size=4,         depths=original_co...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...,     )     decoder_config = MBartConfig(         is_decoder=True,         is_encoder_decoder=False,         a...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...g = MBartConfig(         is_decoder=True,         is_encoder_decoder=False,         add_cross_attention=True,         ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `key_split`

Occurrences: 3

Context: ...ct.pop(key)          if "qkv" in key:             key_split = key.split(".")             layer_num = int(key_...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ..._state = original_model.encoder(pixel_values)     last_hidden_state = model.encoder(pixel_values).last_hidden_state  ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `layer_num`

Occurrences: 8

Context: ...           key_split = key.split(".")             layer_num = int(key_split[3])             block_num = int(k...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...n name:             name = name.replace("norm2", "layernorm_after")         if "mlp.fc1" in name:             name ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...n name:             name = name.replace("norm1", "layernorm_before")         if "norm2" in name:             name = ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...mport argparse  import torch from datasets import load_dataset from donut import DonutModel  from transformers i...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...= convert_state_dict(state_dict, model)     model.load_state_dict(new_state_dict)      # verify results on scanned ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...der_layers=original_config.decoder_layer,         max_position_embeddings=original_config.max_position_embeddings,         ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 13

Context: ...rn orig_state_dict   def convert_donut_checkpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...     state_dict = original_model.state_dict()     new_state_dict = convert_state_dict(state_dict, model)     model...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...    depths=original_config.encoder_layer,         num_heads=[4, 8, 16, 32],         window_size=original_conf...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `orig_state_dict`

Occurrences: 11

Context: ...m.bias"      return name   def convert_state_dict(orig_state_dict, model):     for key in orig_state_dict.copy():  ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `original_config`

Occurrences: 6

Context: ...rtaTokenizerFast, )   def get_configs(model):     original_config = model.config      encoder_config = DonutSwinCon...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `original_last_hidden_state`

Occurrences: 2

Context: ...tol=1e-3)      # verify encoder hidden states     original_last_hidden_state = original_model.encoder(pixel_values)     last_h...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `original_logits`

Occurrences: 2

Context: ...tol=1e-2)      # verify decoder hidden states     original_logits = original_model(pixel_values, prompt_tensors, No...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `original_model`

Occurrences: 9

Context: ...push_to_hub=False):     # load original model     original_model = DonutModel.from_pretrained(model_name).eval()  ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `original_patch_embed`

Occurrences: 2

Context: ...urn_tensors="pt")[         "input_ids"     ]      original_patch_embed = original_model.encoder.model.patch_embed(pixel_...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_donut_checkpoint(args.model_name, a...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 5

Context: ... name.replace("decoder.model", "decoder")     if "patch_embed.proj" in name:         name = name.replace("patch...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `patch_embeddings`

Occurrences: 3

Context: ...me = name.replace("patch_embed.proj", "embeddings.patch_embeddings.projection")     if "patch_embed.norm" in name:  ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...   image_size=original_config.input_size,         patch_size=4,         depths=original_config.encoder_layer, ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 8

Context: ... = DonutProcessor(image_processor, tokenizer)     pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `prompt_tensors`

Occurrences: 3

Context: ... raise ValueError("Model name not supported")     prompt_tensors = original_model.decoder.tokenizer(task_prompt, a...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...kpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     # load original model     original_mo...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...e_dict   def convert_donut_checkpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     # load original mod...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...      return encoder_config, decoder_config   def rename_key(name):     if "encoder.model" in name:         na...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...r, tokenizer)     pixel_values = processor(image, return_tensors="pt").pixel_values      if model_name == "naver-c...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `s_answer`

Occurrences: 1

Context: ... "<s_docvqa><s_question>{user_input}</s_question><s_answer>"         question = "When is the coffee break?" ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `s_cord`

Occurrences: 2

Context: ...ned-cord-v1-2560",     ]:         task_prompt = "<s_cord>"     elif model_name == "naver-clova-ix/donut-ba...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `s_docvqa`

Occurrences: 1

Context: ...t-base-finetuned-docvqa":         task_prompt = "<s_docvqa><s_question>{user_input}</s_question><s_answer>" ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `s_question`

Occurrences: 2

Context: ...etuned-docvqa":         task_prompt = "<s_docvqa><s_question>{user_input}</s_question><s_answer>"         ques...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `s_rvlcdip`

Occurrences: 1

Context: ...-base-finetuned-rvlcdip":         task_prompt = "<s_rvlcdip>"     elif model_name in [         "naver-clova-i...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `s_zhtrainticket`

Occurrences: 1

Context: ...finetuned-zhtrainticket":         task_prompt = "<s_zhtrainticket>"     elif model_name in ["naver-clova-ix/donut-p...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ..., see repo on the hub (added_tokens.json)         scale_embedding=True,         add_final_layer_norm=True,     )   ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...r=encoder, decoder=decoder)     model.eval()      state_dict = original_model.state_dict()     new_state_dict ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `task_prompt`

Occurrences: 9

Context: ...er-clova-ix/donut-base-finetuned-docvqa":         task_prompt = "<s_docvqa><s_question>{user_input}</s_question...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `torch`

Occurrences: 4

Context: ...hub.com/clovaai/donut"""  import argparse  import torch from datasets import load_dataset from donut impo...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...t load_dataset from donut import DonutModel  from transformers import (     DonutImageProcessor,     DonutProces...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `user_input`

Occurrences: 2

Context: ...a":         task_prompt = "<s_docvqa><s_question>{user_input}</s_question><s_answer>"         question = "When...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...=original_config.max_position_embeddings,         vocab_size=len(             model.decoder.tokenizer         ...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

### `window_size`

Occurrences: 2

Context: ..._layer,         num_heads=[4, 8, 16, 32],         window_size=original_config.window_size,         embed_dim=12...

[View in documentation](convert_donut_to_pytorch.py_docs.md)

