# Keywords: convert_blip_2_original_to_pytorch.py

**File**: `src/transformers/models/blip_2/convert_blip_2_original_to_pytorch.py`
**Keywords extracted**: 116

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     choices = [         "blip2-opt-2.7b",      ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ... PIL import Image  from transformers import (     AutoTokenizer,     BertTokenizer,     Blip2Config,     Blip2For...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...from transformers import (     AutoTokenizer,     BertTokenizer,     Blip2Config,     Blip2ForConditionalGenerati...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `BlipImageProcessor`

Occurrences: 2

Context: ...   Blip2QFormerConfig,     Blip2VisionConfig,     BlipImageProcessor,     OPTConfig,     T5Config,     set_seed, ) fro...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ... import load_model_and_preprocess from PIL import Image  from transformers import (     AutoTokenizer,   ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...     rename_keys.append(("Qformer.bert.embeddings.LayerNorm.weight", "qformer.layernorm.weight"))     rename_...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ..._seed, ) from transformers.utils.constants import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD   def load_demo_image():     url...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument(         "--push...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...         text_config = {}     else:         raise ValueError("Model name not supported")      if "itm" in mode...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...         "blip2-itm-vit-g-coco",     ]     parser.add_argument(         "--model_name",         default="blip2-o...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `add_special_tokens`

Occurrences: 2

Context: ...ased", truncation_side="right")         tokenizer.add_special_tokens({"bos_token": "[DEC]"})     else:         tokeniz...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sforce/LAVIS/tree/main/projects/blip2 """  import argparse  import requests import torch  # pip3 install sal...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...nsors="pt").input_ids.to(hf_model_device)         attention_mask = processor(text=caption, return_tensors="pt").at...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ture=1,         )         output_text = processor.batch_decode(outputs, skip_special_tokens=True)         output...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...e="right")         tokenizer.add_special_tokens({"bos_token": "[DEC]"})     else:         tokenizer = AutoTok...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...to_dict()      # make sure the models have proper bos_token_id and eos_token_id set (important for generation)  ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `class_embedding`

Occurrences: 1

Context: ...sual_encoder.cls_token", "vision_model.embeddings.class_embedding"))     rename_keys.append(("visual_encoder.pos_em...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...n encoder     rename_keys.append(("visual_encoder.cls_token", "vision_model.embeddings.class_embedding"))    ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `convert_blip2_checkpoint`

Occurrences: 2

Context: ... return config, image_size   @torch.no_grad() def convert_blip2_checkpoint(     model_name, pytorch_dump_folder_path=None, p...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config, model_name):     rename_keys = []     # f...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `dense_act_fn`

Occurrences: 2

Context: ...g = T5Config.from_pretrained("google/flan-t5-xl", dense_act_fn="gelu", bos_token_id=1).to_dict()     elif "t5-xx...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ... pixel_values,             input_ids,             do_sample=True,             num_beams=5,             max_le...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 10

Context: ...s"] = qkv_bias   def get_blip2_config(model_name, eos_token_id):     image_size = 364 if "coco" in model_name el...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...b" in model_name:         text_config = OPTConfig.from_pretrained("facebook/opt-2.7b", eos_token_id=eos_token_id).t...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `get_blip2_config`

Occurrences: 2

Context: ....layers.{i}.self_attn.qkv.bias"] = qkv_bias   def get_blip2_config(model_name, eos_token_id):     image_size = 364 i...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 11

Context: ...os_token_id)      if "itm" in model_name:         hf_model = Blip2ForImageTextRetrieval(config).eval()     e...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `hf_model_device`

Occurrences: 9

Context: ...path=None, push_to_hub=False, lavis_device="cpu", hf_model_device="cpu" ):     """     Copy/paste/tweak model's wei...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...size={"height": image_size, "width": image_size}, image_mean=OPENAI_CLIP_MEAN, image_std=OPENAI_CLIP_STD     )...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...e(0).to(lavis_device)      # create processor     image_processor = BlipImageProcessor(         size={"height": ima...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...f get_blip2_config(model_name, eos_token_id):     image_size = 364 if "coco" in model_name else 224     vision...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...width": image_size}, image_mean=OPENAI_CLIP_MEAN, image_std=OPENAI_CLIP_STD     )     processor = Blip2Proces...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...en_id = tokenizer("\n", add_special_tokens=False).input_ids[0]     config, image_size = get_blip2_config(mode...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `is_eval`

Occurrences: 1

Context: ...d_preprocess(         name=name, model_type=type, is_eval=True, device=lavis_device     )     original_mode...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `itm_scores`

Occurrences: 2

Context: ...unctional.softmax(original_logits, dim=1)         itm_scores = torch.nn.functional.softmax(logits.logits_per_i...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `language_projection`

Occurrences: 2

Context: ...n key:             key = key.replace("opt_proj", "language_projection")         if "t5_proj" in key:             key = ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `lavis.models`

Occurrences: 1

Context: ...th original and HF implementation in float32 from lavis.models import load_model_and_preprocess from PIL import ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `lavis_device`

Occurrences: 6

Context: ...pytorch_dump_folder_path=None, push_to_hub=False, lavis_device="cpu", hf_model_device="cpu" ):     """     Copy/...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `length_penalty`

Occurrences: 1

Context: ...,             repetition_penalty=1.0,             length_penalty=1.0,             temperature=1,         )        ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `ln_vision`

Occurrences: 2

Context: ....patch_embedding.bias"))     rename_keys.append(("ln_vision.weight", "vision_model.post_layernorm.weight"))  ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `load_demo_image`

Occurrences: 2

Context: ...ts import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD   def load_demo_image():     url = "https://storage.googleapis.com/sfr-...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `load_model_and_preprocess`

Occurrences: 2

Context: ...mplementation in float32 from lavis.models import load_model_and_preprocess from PIL import Image  from transformers import (...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ig)      missing_keys, unexpected_keys = hf_model.load_state_dict(state_dict, strict=False)     assert len(missing_...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `logits_per_image`

Occurrences: 9

Context: ...)          assert original_logits.shape == logits.logits_per_image.shape         print("First values of original log...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...      ).logits                 labels = input_ids.masked_fill(input_ids == tokenizer.pad_token_id, -100)       ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `match_head`

Occurrences: 2

Context: ... original_pixel_values, "text_input": [caption]}, match_head="itm"             )             logits = hf_model...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...es, "prompt": prompt}, use_nucleus_sampling=True, max_length=50         )         outputs = hf_model.generate(...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...m_beams=5,             max_length=30,             min_length=1,             top_p=0.9,             repetition_...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...ses     read_in_q_v_bias(state_dict, config)      missing_keys, unexpected_keys = hf_model.load_state_dict(state...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 25

Context: ...name on the right) def create_rename_keys(config, model_name):     rename_keys = []     # fmt: off      # visi...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `model_name_to_original`

Occurrences: 2

Context: ...Blip2ForConditionalGeneration(config).eval()      model_name_to_original = {         "blip2-opt-2.7b": ("blip2_opt", "pret...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `model_type`

Occurrences: 1

Context: ..._ = load_model_and_preprocess(         name=name, model_type=type, is_eval=True, device=lavis_device     )    ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...t_config)      return config, image_size   @torch.no_grad() def convert_blip2_checkpoint(     model_name, p...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...nput_ids,             do_sample=True,             num_beams=5,             max_length=30,             min_len...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ....bias"))      for i in range(config.vision_config.num_hidden_layers):         rename_keys.append((f"visual_encoder.bl...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `opt_proj`

Occurrences: 2

Context: ...ey = key.replace("self", "attention")         if "opt_proj" in key:             key = key.replace("opt_proj"...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `original_itm_scores`

Occurrences: 2

Context: ...pe), logits.logits_per_image, atol=1e-4)          original_itm_scores = torch.nn.functional.softmax(original_logits, di...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `original_logits`

Occurrences: 14

Context: ...evice)          with torch.no_grad():             original_logits = original_model(                 {"image": origi...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `original_model`

Occurrences: 9

Context: ... model     print("Loading original model...")     original_model, vis_processors, _ = load_model_and_preprocess(  ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `original_outputs`

Occurrences: 2

Context: ...o(hf_model_device)          set_seed(42)          original_outputs = original_model.generate(             {"image": ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `original_pixel_values`

Occurrences: 7

Context: ...position_ids"]      image = load_demo_image()     original_pixel_values = vis_processors["eval"](image).unsqueeze(0).to(l...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `output_text`

Occurrences: 4

Context: ...1.0,             temperature=1,         )         output_text = processor.batch_decode(outputs, skip_special_to...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ls = input_ids.masked_fill(input_ids == tokenizer.pad_token_id, -100)                 logits = hf_model(pixel_va...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...on, either cpu or cuda."     )      args = parser.parse_args()      convert_blip2_checkpoint(         args.mod...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...edding"))     rename_keys.append(("visual_encoder.patch_embed.proj.weight", "vision_model.embeddings.patch_embe...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...atch_embed.proj.weight", "vision_model.embeddings.patch_embedding.weight"))     rename_keys.append(("visual_encoder...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...ocessor=image_processor, tokenizer=tokenizer)     pixel_values = processor(images=image, return_tensors="pt").pi...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...edding"))     rename_keys.append(("visual_encoder.pos_embed", "vision_model.embeddings.position_embedding")) ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...sual_encoder.pos_embed", "vision_model.embeddings.position_embedding"))     rename_keys.append(("visual_encoder.patch_...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...     rename_keys.append(("Qformer.bert.embeddings.position_embeddings.weight", "embeddings.position_embeddings.weight")...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...t unexpected_keys == ["temp", "qformer.embeddings.position_ids"]     else:         assert unexpected_keys == ["q...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...me_keys.append(("ln_vision.weight", "vision_model.post_layernorm.weight"))     rename_keys.append(("ln_vision.bias...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...t(     model_name, pytorch_dump_folder_path=None, push_to_hub=False, lavis_device="cpu", hf_model_device="cpu" ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...d() def convert_blip2_checkpoint(     model_name, pytorch_dump_folder_path=None, push_to_hub=False, lavis_device="cpu", hf_m...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `q_bias`

Occurrences: 3

Context: ...        # read in original q and v biases         q_bias = state_dict.pop(f"visual_encoder.blocks.{i}.attn...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `qformer_config`

Occurrences: 1

Context: ...         vision_config=vision_config,             qformer_config=Blip2QFormerConfig(vocab_size=30523, use_qformer_...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `qkv_bias`

Occurrences: 2

Context: ...       # next, set bias in the state dict         qkv_bias = torch.cat((q_bias, torch.zeros_like(v_bias, req...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `read_in_q_v_bias`

Occurrences: 2

Context: ...:     val = dct.pop(old)     dct[new] = val   def read_in_q_v_bias(state_dict, config):     for i in range(config.vi...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...as"))      # fmt: on     return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 29

Context: ...) def create_rename_keys(config, model_name):     rename_keys = []     # fmt: off      # vision encoder     ren...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ... min_length=1,             top_p=0.9,             repetition_penalty=1.0,             length_penalty=1.0,             ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: .../main/projects/blip2 """  import argparse  import requests import torch  # pip3 install salesforce-lavis # I...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...ias = torch.cat((q_bias, torch.zeros_like(v_bias, requires_grad=False), v_bias))         state_dict[f"vision_mode...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...nizer)     pixel_values = processor(images=image, return_tensors="pt").pixel_values.to(hf_model_device)      # mak...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...h_dump_folder_path is not None:         processor.save_pretrained(pytorch_dump_folder_path)         hf_model.save_p...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...tn.qkv.weight", f"vision_model.encoder.layers.{i}.self_attn.qkv.weight"))         rename_keys.append((f"visua...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...pImageProcessor,     OPTConfig,     T5Config,     set_seed, ) from transformers.utils.constants import OPENA...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...    output_text = processor.batch_decode(outputs, skip_special_tokens=True)         output_text = [text.strip() for tex...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 12

Context: ...op(old)     dct[new] = val   def read_in_q_v_bias(state_dict, config):     for i in range(config.vision_config...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model and pro...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `target_dtype`

Occurrences: 5

Context: ...assert values         # cast to same type         target_dtype = logits.logits_per_image.dtype         assert to...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...rly set?     if "opt-2.7b" in model_name:         text_config = OPTConfig.from_pretrained("facebook/opt-2.7b", ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `text_input`

Occurrences: 4

Context: ...                {"image": original_pixel_values, "text_input": [caption]}, match_head="itm"             )     ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `text_output`

Occurrences: 1

Context: ...e": original_pixel_values, "text_input": ["\n"], "text_output": ["\n"]}                 ).logits               ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `text_proj`

Occurrences: 2

Context: ...n_projection.bias"))         rename_keys.append(("text_proj.weight", "text_projection.weight"))         renam...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `text_projection`

Occurrences: 2

Context: ...         rename_keys.append(("text_proj.weight", "text_projection.weight"))         rename_keys.append(("text_proj....

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...config = Blip2VisionConfig(image_size=image_size).to_dict()      # make sure the models have proper bos_tok...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `top_p`

Occurrences: 1

Context: ..._length=30,             min_length=1,             top_p=0.9,             repetition_penalty=1.0,         ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `torch`

Occurrences: 14

Context: ...lip2 """  import argparse  import requests import torch  # pip3 install salesforce-lavis # I'm actually i...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ..._model_and_preprocess from PIL import Image  from transformers import (     AutoTokenizer,     BertTokenizer,   ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `transformers.utils.constants`

Occurrences: 1

Context: ...    OPTConfig,     T5Config,     set_seed, ) from transformers.utils.constants import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD   def lo...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `truncation_side`

Occurrences: 1

Context: ...ertTokenizer.from_pretrained("bert-base-uncased", truncation_side="right")         tokenizer.add_special_tokens({"b...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `unexpected_keys`

Occurrences: 5

Context: ...n_q_v_bias(state_dict, config)      missing_keys, unexpected_keys = hf_model.load_state_dict(state_dict, strict=Fal...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `use_image_text_matching_head`

Occurrences: 2

Context: ...   attention_mask=attention_mask,                 use_image_text_matching_head=True,             )          assert original_logi...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `use_nucleus_sampling`

Occurrences: 1

Context: ...image": original_pixel_values, "prompt": prompt}, use_nucleus_sampling=True, max_length=50         )         outputs = h...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `use_qformer_text_input`

Occurrences: 1

Context: ...ormer_config=Blip2QFormerConfig(vocab_size=30523, use_qformer_text_input=True).to_dict(),         )     else:         conf...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `v_bias`

Occurrences: 4

Context: ...f"visual_encoder.blocks.{i}.attn.q_bias")         v_bias = state_dict.pop(f"visual_encoder.blocks.{i}.attn...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `vis_processors`

Occurrences: 2

Context: ...("Loading original model...")     original_model, vis_processors, _ = load_model_and_preprocess(         name=name...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `vision_config`

Occurrences: 7

Context: ...post_layernorm.bias"))      for i in range(config.vision_config.num_hidden_layers):         rename_keys.append((f...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `vision_model`

Occurrences: 18

Context: ... rename_keys.append(("visual_encoder.cls_token", "vision_model.embeddings.class_embedding"))     rename_keys.app...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `vision_proj`

Occurrences: 2

Context: ...embeddings.weight"))         rename_keys.append(("vision_proj.weight", "vision_projection.weight"))         ren...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `vision_projection`

Occurrences: 2

Context: ...       rename_keys.append(("vision_proj.weight", "vision_projection.weight"))         rename_keys.append(("vision_pro...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `visual_encoder`

Occurrences: 17

Context: ...ff      # vision encoder     rename_keys.append(("visual_encoder.cls_token", "vision_model.embeddings.class_embedd...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...ig,             qformer_config=Blip2QFormerConfig(vocab_size=30523, use_qformer_text_input=True).to_dict(),   ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `word_embeddings`

Occurrences: 2

Context: ...     rename_keys.append(("Qformer.bert.embeddings.word_embeddings.weight", "embeddings.word_embeddings.weight"))   ...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ... dict         qkv_bias = torch.cat((q_bias, torch.zeros_like(v_bias, requires_grad=False), v_bias))         st...

[View in documentation](convert_blip_2_original_to_pytorch.py_docs.md)

