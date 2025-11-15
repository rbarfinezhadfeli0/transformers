# Keywords: convert_seggpt_to_hf.py

**File**: `src/transformers/models/seggpt/convert_seggpt_to_hf.py`
**Keywords extracted**: 82

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `EduardoPacheco`

Occurrences: 2

Context: ...{model_name} to hub")         model.push_to_hub(f"EduardoPacheco/{model_name}")         image_processor.push_to_hu...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `Image`

Occurrences: 4

Context: ...rse  import requests import torch from PIL import Image  from transformers import SegGptConfig, SegGptFor...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `SegGpt`

Occurrences: 2

Context: ...    checkpoint_url = "https://huggingface.co/BAAI/SegGpt/blob/main/seggpt_vit_large.pth"     original_stat...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `SegGptConfig`

Occurrences: 2

Context: ...h from PIL import Image  from transformers import SegGptConfig, SegGptForImageSegmentation, SegGptImageProcessor...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `SegGptForImageSegmentation`

Occurrences: 2

Context: ...ort Image  from transformers import SegGptConfig, SegGptForImageSegmentation, SegGptImageProcessor from transformers.utils imp...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `SegGptImageProcessor`

Occurrences: 2

Context: ... import SegGptConfig, SegGptForImageSegmentation, SegGptImageProcessor from transformers.utils import logging   logging....

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="seggpt-...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...m/baaivision/Painter/tree/main/SegGPT """  import argparse  import requests import torch from PIL import Ima...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `checkpoint_url`

Occurrences: 2

Context: ...egGptConfig()      # Load original checkpoint     checkpoint_url = "https://huggingface.co/BAAI/SegGpt/blob/main/s...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `convert_seggpt_checkpoint`

Occurrences: 2

Context: ... image_prompt, mask_prompt   @torch.no_grad() def convert_seggpt_checkpoint(args):     model_name = args.model_name     pytor...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off    ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `decoder_embed`

Occurrences: 4

Context: ...ncoder.layernorm.bias"))     rename_keys.append(("decoder_embed.weight", "decoder.decoder_embed.weight"))     ren...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `decoder_pred`

Occurrences: 12

Context: ...er.decoder_embed.bias"))     rename_keys.append(("decoder_pred.0.weight", "decoder.decoder_pred.conv.weight"))  ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `expected_output`

Occurrences: 2

Context: ...    print(outputs)      if verify_logits:         expected_output = torch.tensor(             [                 [[-...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `expected_pixel_values`

Occurrences: 2

Context: ..., [2.3088, 2.3088, 2.3088]],         ]     )      expected_pixel_values = torch.tensor(         [             [[1.6324, 1...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `expected_prompt_masks`

Occurrences: 2

Context: ..., [1.6291, 1.6291, 1.6291]],         ]     )      expected_prompt_masks = torch.tensor(         [             [[-2.1179, ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `expected_prompt_pixel_values`

Occurrences: 2

Context: ...ompt_masks=prompt_mask, return_tensors="pt")      expected_prompt_pixel_values = torch.tensor(         [             [[-0.6965, ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here we list all keys to be renamed...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `image_input`

Occurrences: 2

Context: ..._inference/examples/hmbb_1_target.png"     )      image_input = Image.open(requests.get(image_input_url, stream...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `image_input_url`

Occurrences: 2

Context: ...ults on spongebob images def prepare_input():     image_input_url = (         "https://raw.githubusercontent.com/ba...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...mg, prompt_img, prompt_mask = prepare_input()     image_processor = SegGptImageProcessor()     inputs = image_proce...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `image_prompt`

Occurrences: 2

Context: ...quests.get(image_input_url, stream=True).raw)     image_prompt = Image.open(requests.get(image_prompt_url, strea...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `image_prompt_url`

Occurrences: 2

Context: ...T/SegGPT_inference/examples/hmbb_2.jpg"     )     image_prompt_url = (         "https://raw.githubusercontent.com/ba...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `input_img`

Occurrences: 2

Context: ...  print("Unexpected keys:", unexpected_keys)      input_img, prompt_img, prompt_mask = prepare_input()     im...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...cks.{i}.norm2.weight", f"model.encoder.layers.{i}.layernorm_after.weight"))         rename_keys.append((f"blocks.{i...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...cks.{i}.norm1.weight", f"model.encoder.layers.{i}.layernorm_before.weight"))         rename_keys.append((f"blocks.{i...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ....eval()     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=False)     print("Missing ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...it_large.pth"     original_state_dict = torch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["model"]     ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...gGptImageProcessor from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...:3], expected_prompt_masks, atol=1e-4)      torch.manual_seed(2)     outputs = model(**inputs)     print(output...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...orch.hub.load_state_dict_from_url(checkpoint_url, map_location="cpu")["model"]      # # Rename keys     new_stat...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `mask_prompt`

Occurrences: 2

Context: ...uests.get(image_prompt_url, stream=True).raw)     mask_prompt = Image.open(requests.get(mask_prompt_url, stream...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `mask_prompt_url`

Occurrences: 2

Context: ...T/SegGPT_inference/examples/hmbb_1.jpg"     )     mask_prompt_url = (         "https://raw.githubusercontent.com/ba...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ...dings.projection.bias"))     rename_keys.append(("mask_token", "model.embeddings.mask_token"))     rename_keys...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...ForImageSegmentation(config)     model.eval()     missing_keys, unexpected_keys = model.load_state_dict(new_stat...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `model_name`

Occurrences: 7

Context: ...o_grad() def convert_seggpt_checkpoint(args):     model_name = args.model_name     pytorch_dump_folder_path = ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...location="cpu")["model"]      # # Rename keys     new_state_dict = original_state_dict.copy()     rename_keys = cr...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...n image_input, image_prompt, mask_prompt   @torch.no_grad() def convert_seggpt_checkpoint(args):     model_...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...))      # rename blocks     for i in range(config.num_hidden_layers):         rename_keys.append((f"blocks.{i}.attn.q...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `original_state_dict`

Occurrences: 2

Context: ...o/BAAI/SegGpt/blob/main/seggpt_vit_large.pth"     original_state_dict = torch.hub.load_state_dict_from_url(checkpoint_u...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_seggpt_checkpoint(args) ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...dding and its parameters     rename_keys.append(("patch_embed.proj.weight", "model.embeddings.patch_embeddings....

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...end(("patch_embed.proj.weight", "model.embeddings.patch_embeddings.projection.weight"))     rename_keys.append(("pat...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...        ]     )      assert torch.allclose(inputs.pixel_values[0, :, :3, :3], expected_pixel_values, atol=1e-4) ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...s.type_token_instance"))     rename_keys.append(("pos_embed", "model.embeddings.position_embeddings"))      #...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 1

Context: ...ename_keys.append(("pos_embed", "model.embeddings.position_embeddings"))      # rename decoder and other     rename_key...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `pred_masks`

Occurrences: 1

Context: ...]         )         assert torch.allclose(outputs.pred_masks[0, :, :3, :3], expected_output, atol=1e-4)       ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `prepare_input`

Occurrences: 2

Context: ...e will verify our results on spongebob images def prepare_input():     image_input_url = (         "https://raw.g...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `prompt_images`

Occurrences: 1

Context: ...()     inputs = image_processor(images=input_img, prompt_images=prompt_img, prompt_masks=prompt_mask, return_tens...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `prompt_img`

Occurrences: 2

Context: ...expected keys:", unexpected_keys)      input_img, prompt_img, prompt_mask = prepare_input()     image_processo...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `prompt_mask`

Occurrences: 2

Context: ...s:", unexpected_keys)      input_img, prompt_img, prompt_mask = prepare_input()     image_processor = SegGptIma...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `prompt_masks`

Occurrences: 2

Context: ...essor(images=input_img, prompt_images=prompt_img, prompt_masks=prompt_mask, return_tensors="pt")      expected_p...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `prompt_pixel_values`

Occurrences: 1

Context: ...lues, atol=1e-4)     assert torch.allclose(inputs.prompt_pixel_values[0, :, :3, :3], expected_prompt_pixel_values, atol...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...r_path     verify_logits = args.verify_logits     push_to_hub = args.push_to_hub      # Define default Groundin...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...point(args):     model_name = args.model_name     pytorch_dump_folder_path = args.pytorch_dump_folder_path     verify_logits...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `rel_pos_h`

Occurrences: 2

Context: ..."))         rename_keys.append((f"blocks.{i}.attn.rel_pos_h", f"model.encoder.layers.{i}.attention.rel_pos_h"...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `rel_pos_w`

Occurrences: 2

Context: ..."))         rename_keys.append((f"blocks.{i}.attn.rel_pos_w", f"model.encoder.layers.{i}.attention.rel_pos_w"...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...s"))      # fmt: on      return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 36

Context: ...on the right) def create_rename_keys(config):     rename_keys = []      # fmt: off      # rename embedding and ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `requests`

Occurrences: 4

Context: ...ter/tree/main/SegGPT """  import argparse  import requests import torch from PIL import Image  from transfor...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ompt_images=prompt_img, prompt_masks=prompt_mask, return_tensors="pt")      expected_prompt_pixel_values = torch.t...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         image_processor...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `seggpt_vit_large`

Occurrences: 1

Context: ...l = "https://huggingface.co/BAAI/SegGpt/blob/main/seggpt_vit_large.pth"     original_state_dict = torch.hub.load_sta...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `segment_token_input`

Occurrences: 1

Context: ...keys.append(("segment_token_x", "model.embeddings.segment_token_input"))     rename_keys.append(("segment_token_y", "mo...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `segment_token_prompt`

Occurrences: 1

Context: ...keys.append(("segment_token_y", "model.embeddings.segment_token_prompt"))     rename_keys.append(("type_token_cls", "mod...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `segment_token_x`

Occurrences: 1

Context: ...embeddings.mask_token"))     rename_keys.append(("segment_token_x", "model.embeddings.segment_token_input"))     re...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `segment_token_y`

Occurrences: 1

Context: ...s.segment_token_input"))     rename_keys.append(("segment_token_y", "model.embeddings.segment_token_prompt"))     r...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   # here ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `store_false`

Occurrences: 1

Context: ...ument(         "--verify_logits",         action="store_false",         help="Whether or not to verify the logi...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `torch`

Occurrences: 12

Context: ...gGPT """  import argparse  import requests import torch from PIL import Image  from transformers import S...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...requests import torch from PIL import Image  from transformers import SegGptConfig, SegGptForImageSegmentation, ...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...ptForImageSegmentation, SegGptImageProcessor from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `type_token_cls`

Occurrences: 1

Context: ....segment_token_prompt"))     rename_keys.append(("type_token_cls", "model.embeddings.type_token_semantic"))     re...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `type_token_ins`

Occurrences: 1

Context: ...s.type_token_semantic"))     rename_keys.append(("type_token_ins", "model.embeddings.type_token_instance"))     re...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `type_token_instance`

Occurrences: 1

Context: ..._keys.append(("type_token_ins", "model.embeddings.type_token_instance"))     rename_keys.append(("pos_embed", "model.em...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `type_token_semantic`

Occurrences: 1

Context: ..._keys.append(("type_token_cls", "model.embeddings.type_token_semantic"))     rename_keys.append(("type_token_ins", "mod...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...tation(config)     model.eval()     missing_keys, unexpected_keys = model.load_state_dict(new_state_dict, strict=Fa...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

### `verify_logits`

Occurrences: 4

Context: ...p_folder_path = args.pytorch_dump_folder_path     verify_logits = args.verify_logits     push_to_hub = args.push_...

[View in documentation](convert_seggpt_to_hf.py_docs.md)

