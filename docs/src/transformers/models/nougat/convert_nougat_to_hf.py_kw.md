# Keywords: convert_nougat_to_hf.py

**File**: `src/transformers/models/nougat/convert_nougat_to_hf.py`
**Keywords extracted**: 117

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `DonutSwinConfig`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     DonutSwinConfig,     DonutSwinModel,     MBartConfig,     MBartFo...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `DonutSwinModel`

Occurrences: 2

Context: ...om transformers import (     DonutSwinConfig,     DonutSwinModel,     MBartConfig,     MBartForCausalLM,     Nouga...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 3

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ....checkpoint import get_checkpoint from PIL import Image  from transformers import (     DonutSwinConfig, ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... buffer             # and model doesn't use final LayerNorms for the encoder             pass         else:   ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `NougatImageProcessor`

Occurrences: 2

Context: ...Model,     MBartConfig,     MBartForCausalLM,     NougatImageProcessor,     NougatProcessor,     NougatTokenizerFast,   ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `NougatModel`

Occurrences: 2

Context: ...ace_hub import hf_hub_download from nougat import NougatModel from nougat.dataset.rasterize import rasterize_pa...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `NougatProcessor`

Occurrences: 2

Context: ...  MBartForCausalLM,     NougatImageProcessor,     NougatProcessor,     NougatTokenizerFast,     VisionEncoderDecode...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `NougatTokenizerFast`

Occurrences: 2

Context: ...   NougatImageProcessor,     NougatProcessor,     NougatTokenizerFast,     VisionEncoderDecoderModel, )   def get_confi...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...dence to: lble"         )     else:         raise ValueError(f"Unexpected model tag: {model_tag}")      assert...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 2

Context: ...    NougatProcessor,     NougatTokenizerFast,     VisionEncoderDecoderModel, )   def get_configs(model):     original_config ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_tag",         default="0.1.0-ba...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...r=True,         is_encoder_decoder=False,         add_cross_attention=True,         decoder_layers=original_config.deco...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `add_final_layer_norm`

Occurrences: 1

Context: ...okens.json)         scale_embedding=True,         add_final_layer_norm=True,         tie_word_embeddings=False,     )   ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...original_model.decoder.tokenizer(         prompt, add_special_tokens=False, return_tensors="pt"     ).input_ids     de...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `added_tokens`

Occurrences: 1

Context: ...ocab of XLMRobertaTokenizer, see repo on the hub (added_tokens.json)         scale_embedding=True,         add_f...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `align_long_axis`

Occurrences: 1

Context: ...         do_align_long_axis=original_model.config.align_long_axis,         size=size,     )     processor = NougatP...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `all_head_size`

Occurrences: 1

Context: ...ayers[layer_num].blocks[block_num].attention.self.all_head_size              if "weight" in key:                 ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ....com/facebookresearch/nougat/tree/main"""  import argparse  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ixel_values, decoder_input_ids=decoder_input_ids, attention_mask=decoder_attention_mask     ).logits     logits = ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `attn_mask`

Occurrences: 2

Context: ...       val[-dim:]                 )         elif "attn_mask" in key or key in ["encoder.model.norm.weight", "...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `bad_words_ids`

Occurrences: 1

Context: ...zer.eos_token_id,         use_cache=True,         bad_words_ids=[             [tokenizer.unk_token_id],         ]...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ... do_sample=False,     )     generated = tokenizer.batch_decode(outputs.sequences, skip_special_tokens=True)[0]  ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `block_num`

Occurrences: 8

Context: ...        layer_num = int(key_split[3])             block_num = int(key_split[5])             dim = model.encod...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...)     tokenizer.pad_token = "<pad>"     tokenizer.bos_token = "<s>"     tokenizer.eos_token = "</s>"     toke...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 3

Context: ...push_to_hub=False):     # load original model     checkpoint_path = get_checkpoint(None, model_tag)     original_mo...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `convert_donut_to_pytorch`

Occurrences: 2

Context: ..._config   # Copied from transformers.models.donut.convert_donut_to_pytorch.rename_key def rename_key(name):     if "encoder....

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `convert_nougat_checkpoint`

Occurrences: 2

Context: ...key(key)] = val      return orig_state_dict   def convert_nougat_checkpoint(model_tag, pytorch_dump_folder_path=None, push_to...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 3

Context: ...ransformers.models.donut.convert_donut_to_pytorch.convert_state_dict def convert_state_dict(orig_state_dict, model):  ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `decoder_attention_mask`

Occurrences: 4

Context: ...ns=False, return_tensors="pt"     ).input_ids     decoder_attention_mask = torch.ones_like(decoder_input_ids)     original...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `decoder_config`

Occurrences: 4

Context: ...fig.window_size,         embed_dim=128,     )     decoder_config = MBartConfig(         is_decoder=True,         i...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `decoder_input_ids`

Occurrences: 6

Context: ...oder hidden states     prompt = "hello world"     decoder_input_ids = original_model.decoder.tokenizer(         promp...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `decoder_layer`

Occurrences: 1

Context: ...tion=True,         decoder_layers=original_config.decoder_layer,         max_position_embeddings=original_config....

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...=False,         add_cross_attention=True,         decoder_layers=original_config.decoder_layer,         max_positi...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `do_align_long_axis`

Occurrences: 1

Context: ...  image_processor = NougatImageProcessor(         do_align_long_axis=original_model.config.align_long_axis,         si...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ... ],         return_dict_in_generate=True,         do_sample=False,     )     generated = tokenizer.batch_deco...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ... window_size=original_config.window_size,         embed_dim=128,     )     decoder_config = MBartConfig(     ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...ings = original_model.decoder.model.model.decoder.embed_tokens     embeddings = model.decoder.model.decoder.embe...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `encoder_config`

Occurrences: 4

Context: ...s(model):     original_config = model.config      encoder_config = DonutSwinConfig(         image_size=original_co...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `encoder_layer`

Occurrences: 1

Context: ...     patch_size=4,         depths=original_config.encoder_layer,         num_heads=[4, 8, 16, 32],         window...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ...d>"     tokenizer.bos_token = "<s>"     tokenizer.eos_token = "</s>"     tokenizer.unk_token = "<unk>"     to...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...     pad_token_id=tokenizer.pad_token_id,         eos_token_id=tokenizer.eos_token_id,         use_cache=True,  ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `expected_generation`

Occurrences: 3

Context: ...ue)[0]      if model_tag == "0.1.0-base":         expected_generation = "# Nougat: Neural Optical Understanding for Aca...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...None, model_tag)     original_model = NougatModel.from_pretrained(checkpoint_path)     original_model.eval()      #...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `get_checkpoint`

Occurrences: 2

Context: ...sterize_paper from nougat.utils.checkpoint import get_checkpoint from PIL import Image  from transformers import (...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `get_configs`

Occurrences: 2

Context: ...nizerFast,     VisionEncoderDecoderModel, )   def get_configs(model):     original_config = model.config      e...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rgparse  import torch from huggingface_hub import hf_hub_download from nougat import NougatModel from nougat.datase...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: .../tree/main"""  import argparse  import torch from huggingface_hub import hf_hub_download from nougat import NougatM...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ..."width": original_model.config.input_size[1]}     image_processor = NougatImageProcessor(         do_align_long_axi...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...ig      encoder_config = DonutSwinConfig(         image_size=original_config.input_size,         patch_size=4,...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `image_tensors`

Occurrences: 1

Context: ...ds)     original_logits = original_model(         image_tensors=pixel_values, decoder_input_ids=decoder_input_ids...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...d_special_tokens=False, return_tensors="pt"     ).input_ids     decoder_attention_mask = torch.ones_like(deco...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `input_size`

Occurrences: 3

Context: ...nutSwinConfig(         image_size=original_config.input_size,         patch_size=4,         depths=original_co...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...,     )     decoder_config = MBartConfig(         is_decoder=True,         is_encoder_decoder=False,         a...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...g = MBartConfig(         is_decoder=True,         is_encoder_decoder=False,         add_cross_attention=True,         ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `key_split`

Occurrences: 3

Context: ...ct.pop(key)          if "qkv" in key:             key_split = key.split(".")             layer_num = int(key_...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ..._state = original_model.encoder(pixel_values)     last_hidden_state = model.encoder(pixel_values).last_hidden_state  ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `layer_num`

Occurrences: 8

Context: ...           key_split = key.split(".")             layer_num = int(key_split[3])             block_num = int(k...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 1

Context: ...n name:             name = name.replace("norm2", "layernorm_after")         if "mlp.fc1" in name:             name ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 1

Context: ...n name:             name = name.replace("norm1", "layernorm_before")         if "norm2" in name:             name = ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...= convert_state_dict(state_dict, model)     model.load_state_dict(new_state_dict)      # verify results on PDF     ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...okenizer.model_max_length = original_model.config.max_length      size = {"height": original_model.config.inpu...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...der_layers=original_config.decoder_layer,         max_position_embeddings=original_config.max_position_embeddings,         ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...s = model.generate(         pixel_values,         min_length=1,         max_length=30,         pad_token_id=to...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ..."     tokenizer.unk_token = "<unk>"     tokenizer.model_max_length = original_model.config.max_length      size = {"...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...gat-base", "0.1.0-small": "nougat-small"}         model_name = tag_to_name[model_tag]          model.push_to_h...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `model_tag`

Occurrences: 8

Context: ...n orig_state_dict   def convert_nougat_checkpoint(model_tag, pytorch_dump_folder_path=None, push_to_hub=False...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 2

Context: ...     state_dict = original_model.state_dict()     new_state_dict = convert_state_dict(state_dict, model)     model...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `nougat`

Occurrences: 9

Context: ..."""Convert Nougat checkpoints using the original `nougat` library. URL: https://github.com/facebookresearc...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `nougat.dataset.rasterize`

Occurrences: 1

Context: ..._hub_download from nougat import NougatModel from nougat.dataset.rasterize import rasterize_paper from nougat.utils.checkpoi...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `nougat.utils.checkpoint`

Occurrences: 1

Context: ...gat.dataset.rasterize import rasterize_paper from nougat.utils.checkpoint import get_checkpoint from PIL import Image  from...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...    depths=original_config.encoder_layer,         num_heads=[4, 8, 16, 32],         window_size=original_conf...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...   ).input_ids     decoder_attention_mask = torch.ones_like(decoder_input_ids)     original_logits = original...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `orig_state_dict`

Occurrences: 11

Context: ...pytorch.convert_state_dict def convert_state_dict(orig_state_dict, model):     for key in orig_state_dict.copy():  ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `original_config`

Occurrences: 6

Context: ...oderDecoderModel, )   def get_configs(model):     original_config = model.config      encoder_config = DonutSwinCon...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `original_embeddings`

Occurrences: 2

Context: ...ot use tied weights for embeddings of decoder     original_embeddings = original_model.decoder.model.model.decoder.embe...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `original_last_hidden_state`

Occurrences: 2

Context: ...beddings)      # verify encoder hidden states     original_last_hidden_state = original_model.encoder(pixel_values)     last_h...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `original_logits`

Occurrences: 2

Context: ...ion_mask = torch.ones_like(decoder_input_ids)     original_logits = original_model(         image_tensors=pixel_val...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `original_model`

Occurrences: 14

Context: ...kpoint_path = get_checkpoint(None, model_tag)     original_model = NougatModel.from_pretrained(checkpoint_path)   ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `original_patch_embed`

Occurrences: 2

Context: ... pixel_values)      # verify patch embeddings     original_patch_embed = original_model.encoder.model.patch_embed(pixel_...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...ssor(image, return_tensors="pt").pixel_values     original_pixel_values = original_model.encoder.prepare_input(image).uns...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...tokenizer_file=str(tokenizer_file))     tokenizer.pad_token = "<pad>"     tokenizer.bos_token = "<s>"     tok...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...     min_length=1,         max_length=30,         pad_token_id=tokenizer.pad_token_id,         eos_token_id=toke...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_nougat_checkpoint(args.model_tag, a...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 5

Context: ... name.replace("decoder.model", "decoder")     if "patch_embed.proj" in name:         name = name.replace("patch...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 3

Context: ...me = name.replace("patch_embed.proj", "embeddings.patch_embeddings.projection")     if "patch_embed.norm" in name:  ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...   image_size=original_config.input_size,         patch_size=4,         depths=original_config.encoder_layer, ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...age_processor, tokenizer=tokenizer)      # verify pixel_values     pixel_values = processor(image, return_tensor...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `prepare_input`

Occurrences: 1

Context: ...   original_pixel_values = original_model.encoder.prepare_input(image).unsqueeze(0)      assert torch.allclose(or...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ckpoint(model_tag, pytorch_dump_folder_path=None, push_to_hub=False):     # load original model     checkpoint_...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...e_dict   def convert_nougat_checkpoint(model_tag, pytorch_dump_folder_path=None, push_to_hub=False):     # load original mod...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `rasterize_paper`

Occurrences: 2

Context: ... NougatModel from nougat.dataset.rasterize import rasterize_paper from nougat.utils.checkpoint import get_checkpoin...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `rename_key`

Occurrences: 3

Context: ...ransformers.models.donut.convert_donut_to_pytorch.rename_key def rename_key(name):     if "encoder.model" in n...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...ify results on PDF     filepath = hf_hub_download(repo_id="ysharma/nougat", filename="input/nougat.pdf", re...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...id="ysharma/nougat", filename="input/nougat.pdf", repo_type="space")     images = rasterize_paper(pdf=filepat...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `return_dict_in_generate`

Occurrences: 1

Context: ...     [tokenizer.unk_token_id],         ],         return_dict_in_generate=True,         do_sample=False,     )     generate...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `return_pil`

Occurrences: 1

Context: ...pace")     images = rasterize_paper(pdf=filepath, return_pil=True)     image = Image.open(images[0])      toke...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... pixel_values     pixel_values = processor(image, return_tensors="pt").pixel_values     original_pixel_values = or...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...sor to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ..., see repo on the hub (added_tokens.json)         scale_embedding=True,         add_final_layer_norm=True,         ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...rated = tokenizer.batch_decode(outputs.sequences, skip_special_tokens=True)[0]      if model_tag == "0.1.0-base":      ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...r=encoder, decoder=decoder)     model.eval()      state_dict = original_model.state_dict()     new_state_dict ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `tag_to_name`

Occurrences: 2

Context: ...ch_dump_folder_path)      if push_to_hub:         tag_to_name = {"0.1.0-base": "nougat-base", "0.1.0-small": "n...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...=True,         add_final_layer_norm=True,         tie_word_embeddings=False,     )      return encoder_config, decoder_...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `tokenizer_file`

Occurrences: 3

Context: ..._pil=True)     image = Image.open(images[0])      tokenizer_file = checkpoint_path / "tokenizer.json"     tokenize...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `torch`

Occurrences: 7

Context: ...arch/nougat/tree/main"""  import argparse  import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...import get_checkpoint from PIL import Image  from transformers import (     DonutSwinConfig,     DonutSwinModel,...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `transformers.models.donut.convert_donut_to_pytorch.convert_state_dict`

Occurrences: 1

Context: ....layernorm.bias"      return name   # Copied from transformers.models.donut.convert_donut_to_pytorch.convert_state_dict def convert_state_dict(orig_state_dict, model):  ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `transformers.models.donut.convert_donut_to_pytorch.rename_key`

Occurrences: 1

Context: ...rn encoder_config, decoder_config   # Copied from transformers.models.donut.convert_donut_to_pytorch.rename_key def rename_key(name):     if "encoder.model" in n...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ...>"     tokenizer.eos_token = "</s>"     tokenizer.unk_token = "<unk>"     tokenizer.model_max_length = origin...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `unk_token_id`

Occurrences: 1

Context: ...e,         bad_words_ids=[             [tokenizer.unk_token_id],         ],         return_dict_in_generate=True...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...     eos_token_id=tokenizer.eos_token_id,         use_cache=True,         bad_words_ids=[             [tokeni...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...=original_config.max_position_embeddings,         vocab_size=len(             model.decoder.tokenizer         ...

[View in documentation](convert_nougat_to_hf.py_docs.md)

### `window_size`

Occurrences: 2

Context: ..._layer,         num_heads=[4, 8, 16, 32],         window_size=original_config.window_size,         embed_dim=12...

[View in documentation](convert_nougat_to_hf.py_docs.md)

