# Keywords: convert_instructblipvideo_original_to_pytorch.py

**File**: `src/transformers/models/instructblipvideo/convert_instructblipvideo_original_to_pytorch.py`
**Keywords extracted**: 116

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     choices = [         "instructblipvideo-vicu...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     AutoTokenizer,     BlipImageProcessor,     InstructBlipProcesso...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `BlipImageProcessor`

Occurrences: 2

Context: ...from transformers import (     AutoTokenizer,     BlipImageProcessor,     InstructBlipProcessor,     InstructBlipVideo...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `FastChat`

Occurrences: 1

Context: ...o include /home/niels/python_projects/checkpoints/FastChat/vicuna-7b in lavis/configs/models/blip2/blip2_ins...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ... import load_model_and_preprocess from PIL import Image  from transformers import (     AutoTokenizer,   ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `InstructBlipProcessor`

Occurrences: 2

Context: ... (     AutoTokenizer,     BlipImageProcessor,     InstructBlipProcessor,     InstructBlipVideoConfig,     InstructBlipVid...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `InstructBlipVideo`

Occurrences: 1

Context: ... and # limitations under the License. """ Convert InstructBlipVideo checkpoints from the original repository.  URL: h...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `InstructBlipVideoConfig`

Occurrences: 2

Context: ...lipImageProcessor,     InstructBlipProcessor,     InstructBlipVideoConfig,     InstructBlipVideoForConditionalGeneration,  ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `InstructBlipVideoForConditionalGeneration`

Occurrences: 2

Context: ...ctBlipProcessor,     InstructBlipVideoConfig,     InstructBlipVideoForConditionalGeneration,     InstructBlipVideoQFormerConfig,     Instruct...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `InstructBlipVideoVisionConfig`

Occurrences: 2

Context: ...neration,     InstructBlipVideoQFormerConfig,     InstructBlipVideoVisionConfig,     LlamaConfig,     LlamaTokenizerFast,     T5C...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...     rename_keys.append(("Qformer.bert.embeddings.LayerNorm.weight", "qformer.embeddings.layernorm.weight")) ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `LlamaConfig`

Occurrences: 3

Context: ...merConfig,     InstructBlipVideoVisionConfig,     LlamaConfig,     LlamaTokenizerFast,     T5Config,     T5Toke...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `LlamaTokenizer`

Occurrences: 1

Context: ...he original implementation:         # tokenizer = LlamaTokenizer.from_pretrained("huggyllama/llama-7b", use_fast=F...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...structBlipVideoVisionConfig,     LlamaConfig,     LlamaTokenizerFast,     T5Config,     T5TokenizerFast, ) from transf...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ...rFast, ) from transformers.utils.constants import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD   def load_demo_image():     url...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument(         "--push...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...cab_size=32001).to_dict()     else:         raise ValueError("Model name not supported")      # the authors ad...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ..."instructblipvideo-flan-t5-xxl",     ]     parser.add_argument(         "--model_name",         default="instruc...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `add_special_tokens`

Occurrences: 6

Context: ...d", truncation_side="left")     qformer_tokenizer.add_special_tokens({"bos_token": "[DEC]"})      if "t5" in model_nam...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: .../tree/main/projects/instructblipvideo """  import argparse  import requests import torch  # pip3 install sal...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...:", original_outputs)     output_text = processor.batch_decode(outputs, skip_special_tokens=True)     output_tex...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `bos_token`

Occurrences: 3

Context: ...left")     qformer_tokenizer.add_special_tokens({"bos_token": "[DEC]"})      if "t5" in model_name:         t...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...to_dict()      # make sure the models have proper bos_token_id and eos_token_id set (important for generation)  ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `class_embedding`

Occurrences: 1

Context: ...sual_encoder.cls_token", "vision_model.embeddings.class_embedding"))     rename_keys.append(("visual_encoder.pos_em...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...n encoder     rename_keys.append(("visual_encoder.cls_token", "vision_model.embeddings.class_embedding"))    ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `convert_blip2_checkpoint`

Occurrences: 2

Context: ... return config, image_size   @torch.no_grad() def convert_blip2_checkpoint(model_name, pytorch_dump_folder_path=None, push_t...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `create_rename_keys`

Occurrences: 2

Context: ...inal name on the left, our name on the right) def create_rename_keys(config):     rename_keys = []     # fmt: off     ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `dense_act_fn`

Occurrences: 2

Context: ...g = T5Config.from_pretrained("google/flan-t5-xl", dense_act_fn="gelu", bos_token_id=1).to_dict()     elif "t5-xx...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ts = hf_model.generate(         **inputs,         do_sample=False,         num_beams=5,         max_length=25...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ..."</s>"})         # tokenizer.add_special_tokens({"eos_token": "</s>"})         # tokenizer.add_special_tokens...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...make sure the models have proper bos_token_id and eos_token_id set (important for generation)     # seems like f...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `fix_lavis`

Occurrences: 1

Context: ...gge/LAVIS.git@fix_lavis_float32 (there's also the fix_lavis branch) # also note: to convert Vicuna checkpoint...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...xl" in model_name:         text_config = T5Config.from_pretrained("google/flan-t5-xl", dense_act_fn="gelu", bos_tok...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `get_blip2_config`

Occurrences: 2

Context: ....layers.{i}.self_attn.qkv.bias"] = qkv_bias   def get_blip2_config(model_name):     image_size = 364 if "coco" in mo...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `hf_model`

Occurrences: 8

Context: ...ig, image_size = get_blip2_config(model_name)     hf_model = InstructBlipVideoForConditionalGeneration(confi...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `hf_model_device`

Occurrences: 4

Context: ... model     print("Loading original model...")     hf_model_device = "cuda:1" if torch.cuda.is_available() else "cpu...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...size={"height": image_size, "width": image_size}, image_mean=OPENAI_CLIP_MEAN, image_std=OPENAI_CLIP_STD     )...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...al about this image?"      # create processor     image_processor = BlipImageProcessor(         size={"height": ima...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 7

Context: ... qkv_bias   def get_blip2_config(model_name):     image_size = 364 if "coco" in model_name else 224     vision...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...width": image_size}, image_mean=OPENAI_CLIP_MEAN, image_std=OPENAI_CLIP_STD     )     processor = InstructBli...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ..._input_ids = tokenizer("\n", return_tensors="pt").input_ids.to(hf_model_device)             labels = label_in...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `is_available`

Occurrences: 2

Context: .....")     hf_model_device = "cuda:1" if torch.cuda.is_available() else "cpu"     lavis_device = "cuda:2" if torch...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `is_eval`

Occurrences: 1

Context: ...d_preprocess(         name=name, model_type=type, is_eval=True, device=lavis_device     )     original_mode...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `label_input_ids`

Occurrences: 3

Context: ...output": ["\n"]}             ).logits             label_input_ids = tokenizer("\n", return_tensors="pt").input_ids....

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...el"):             key = key.replace("llm_model", "language_model")         if key.startswith("t5"):             ke...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `language_projection`

Occurrences: 2

Context: ...n key:             key = key.replace("llm_proj", "language_projection")         if "t5_proj" in key:             key = ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `lavis.models`

Occurrences: 1

Context: ...instruct_vicuna7b.yaml # same for Vicuna-13b from lavis.models import load_model_and_preprocess from PIL import ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `lavis_device`

Occurrences: 4

Context: ...da:1" if torch.cuda.is_available() else "cpu"     lavis_device = "cuda:2" if torch.cuda.is_available() else "cpu...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `length_penalty`

Occurrences: 1

Context: ...op_p=0.9,         repetition_penalty=1.5,         length_penalty=1.0,         temperature=1,     )     if "vicuna"...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `llm_model`

Occurrences: 2

Context: ..."language_projection")         if key.startswith("llm_model"):             key = key.replace("llm_model", "la...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `llm_proj`

Occurrences: 2

Context: ...ey = key.replace("self", "attention")         if "llm_proj" in key:             key = key.replace("llm_proj"...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `ln_vision`

Occurrences: 2

Context: ....patch_embedding.bias"))     rename_keys.append(("ln_vision.weight", "vision_model.post_layernorm.weight"))  ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `load_demo_image`

Occurrences: 2

Context: ...ts import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD   def load_demo_image():     url = "https://raw.githubusercontent.com/s...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `load_model_and_preprocess`

Occurrences: 2

Context: ...ml # same for Vicuna-13b from lavis.models import load_model_and_preprocess from PIL import Image  from transformers import (...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...t loaded in torch.float32 by default     hf_model.load_state_dict(state_dict, strict=True)      image = load_demo_i...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...odel_device)             labels = label_input_ids.masked_fill(label_input_ids == tokenizer.pad_token_id, -100) ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...    do_sample=False,         num_beams=5,         max_length=256,         min_length=1,         top_p=0.9,    ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `min_length`

Occurrences: 1

Context: ...     num_beams=5,         max_length=256,         min_length=1,         top_p=0.9,         repetition_penalty=...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `model_name`

Occurrences: 18

Context: ...attn.qkv.bias"] = qkv_bias   def get_blip2_config(model_name):     image_size = 364 if "coco" in model_name el...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `model_name_to_original`

Occurrences: 2

Context: ...VideoForConditionalGeneration(config).eval()      model_name_to_original = {         "instructblipvideo-vicuna-7b": ("blip...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `model_type`

Occurrences: 1

Context: ..._ = load_model_and_preprocess(         name=name, model_type=type, is_eval=True, device=lavis_device     )    ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...fig     )      return config, image_size   @torch.no_grad() def convert_blip2_checkpoint(model_name, pytorc...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `num_beams`

Occurrences: 2

Context: ...image": original_pixel_values, "prompt": prompt}, num_beams=5)      # important: we need to cast the weights ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ....bias"))      for i in range(config.vision_config.num_hidden_layers):         rename_keys.append((f"visual_encoder.bl...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `original_logits`

Occurrences: 5

Context: ...):         if "vicuna" in model_name:             original_logits = original_model({"image": original_pixel_values,...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `original_model`

Occurrences: 7

Context: ...da:2" if torch.cuda.is_available() else "cpu"     original_model, vis_processors, _ = load_model_and_preprocess(  ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `original_outputs`

Occurrences: 2

Context: ...   print("Generating with original model...")     original_outputs = original_model.generate({"image": original_pixe...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `original_pixel_values`

Occurrences: 5

Context: ...ure processor creates exact same pixel values     original_pixel_values = vis_processors["eval"](image).unsqueeze(0).to(l...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `output_text`

Occurrences: 4

Context: ...int("Original generation:", original_outputs)     output_text = processor.batch_decode(outputs, skip_special_to...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...="left")         # tokenizer.add_special_tokens({"pad_token": "[PAD]"})         # tokenizer.add_special_token...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...nput_ids.masked_fill(label_input_ids == tokenizer.pad_token_id, -100)             logits = hf_model(**inputs, la...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e hub after converting",     )      args = parser.parse_args()      convert_blip2_checkpoint(args.model_name, ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...edding"))     rename_keys.append(("visual_encoder.patch_embed.proj.weight", "vision_model.embeddings.patch_embe...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...atch_embed.proj.weight", "vision_model.embeddings.patch_embedding.weight"))     rename_keys.append(("visual_encoder...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...["eval"](image).unsqueeze(0).to(lavis_device)     pixel_values = inputs.pixel_values     assert torch.allclose(o...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...edding"))     rename_keys.append(("visual_encoder.pos_embed", "vision_model.embeddings.position_embedding")) ...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...sual_encoder.pos_embed", "vision_model.embeddings.position_embedding"))     rename_keys.append(("visual_encoder.patch_...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...me_keys.append(("ln_vision.weight", "vision_model.post_layernorm.weight"))     rename_keys.append(("ln_vision.bias...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...kpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `python_projects`

Occurrences: 1

Context: ...Vicuna checkpoints, we had to include /home/niels/python_projects/checkpoints/FastChat/vicuna-7b in lavis/configs/m...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...o_grad() def convert_blip2_checkpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     """     Copy/paste/...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `q_bias`

Occurrences: 3

Context: ...        # read in original q and v biases         q_bias = state_dict.pop(f"visual_encoder.blocks.{i}.attn...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `qformer_config`

Occurrences: 3

Context: ...cab of Q-Former, hence vocab size = 30522 + 1     qformer_config = InstructBlipVideoQFormerConfig(vocab_size=30523...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `qformer_tokenizer`

Occurrences: 4

Context: ...del's weights to Transformers design.     """     qformer_tokenizer = AutoTokenizer.from_pretrained("google-bert/bert...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `qkv_bias`

Occurrences: 2

Context: ...       # next, set bias in the state dict         qkv_bias = torch.cat((q_bias, torch.zeros_like(v_bias, req...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `read_in_q_v_bias`

Occurrences: 2

Context: ...:     val = dct.pop(old)     dct[new] = val   def read_in_q_v_bias(state_dict, config):     for i in range(config.vi...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ...as"))      # fmt: on     return rename_keys   def rename_key(dct, old, new):     val = dct.pop(old)     dct[ne...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 23

Context: ...on the right) def create_rename_keys(config):     rename_keys = []     # fmt: off      # vision encoder     ren...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `repetition_penalty`

Occurrences: 1

Context: ...         min_length=1,         top_p=0.9,         repetition_penalty=1.5,         length_penalty=1.0,         temperat...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ts/instructblipvideo """  import argparse  import requests import torch  # pip3 install salesforce-lavis # I...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...ias = torch.cat((q_bias, torch.zeros_like(v_bias, requires_grad=False), v_bias))         state_dict[f"vision_mode...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...    inputs = processor(images=image, text=prompt, return_tensors="pt").to(hf_model_device)      # make sure proces...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...h_dump_folder_path is not None:         processor.save_pretrained(pytorch_dump_folder_path)         hf_model.save_p...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...tn.qkv.weight", f"vision_model.encoder.layers.{i}.self_attn.qkv.weight"))         rename_keys.append((f"visua...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...    output_text = processor.batch_decode(outputs, skip_special_tokens=True)     output_text = [text.strip() for text in...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 12

Context: ...op(old)     dct[new] = val   def read_in_q_v_bias(state_dict, config):     for i in range(config.vision_config...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether to push the model and pro...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `text_config`

Occurrences: 6

Context: ...operly set?     if "t5-xl" in model_name:         text_config = T5Config.from_pretrained("google/flan-t5-xl", d...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `text_input`

Occurrences: 2

Context: ... original_model({"image": original_pixel_values, "text_input": [prompt]}).logits             logits = hf_model...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `text_output`

Occurrences: 1

Context: ...: original_pixel_values, "text_input": [prompt], "text_output": ["\n"]}             ).logits             label_...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `to_dict`

Occurrences: 6

Context: ...tructBlipVideoVisionConfig(image_size=image_size).to_dict()      # make sure the models have proper bos_tok...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...    max_length=256,         min_length=1,         top_p=0.9,         repetition_penalty=1.5,         leng...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `torch`

Occurrences: 10

Context: ...ideo """  import argparse  import requests import torch  # pip3 install salesforce-lavis # I'm actually i...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ..._model_and_preprocess from PIL import Image  from transformers import (     AutoTokenizer,     BlipImageProcesso...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `transformers.utils.constants`

Occurrences: 1

Context: ...erFast,     T5Config,     T5TokenizerFast, ) from transformers.utils.constants import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD   def lo...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `truncation_side`

Occurrences: 4

Context: ....from_pretrained("google-bert/bert-base-uncased", truncation_side="left")     qformer_tokenizer.add_special_tokens(...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `unk_token`

Occurrences: 2

Context: ..."</s>"})         # tokenizer.add_special_tokens({"unk_token": "</s>"})         tokenizer = LlamaTokenizerFast...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...aTokenizer.from_pretrained("huggyllama/llama-7b", use_fast=False, truncation_side="left")         # tokenize...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `v_bias`

Occurrences: 4

Context: ...f"visual_encoder.blocks.{i}.attn.q_bias")         v_bias = state_dict.pop(f"visual_encoder.blocks.{i}.attn...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `vis_processors`

Occurrences: 2

Context: ...uda.is_available() else "cpu"     original_model, vis_processors, _ = load_model_and_preprocess(         name=name...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...post_layernorm.bias"))      for i in range(config.vision_config.num_hidden_layers):         rename_keys.append((f...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `vision_model`

Occurrences: 18

Context: ... rename_keys.append(("visual_encoder.cls_token", "vision_model.embeddings.class_embedding"))     rename_keys.app...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `visual_encoder`

Occurrences: 17

Context: ...ff      # vision encoder     rename_keys.append(("visual_encoder.cls_token", "vision_model.embeddings.class_embedd...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ....from_pretrained("decapoda-research/llama-7b-hf", vocab_size=32001).to_dict()     elif "vicuna-13b" in model_n...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ... dict         qkv_bias = torch.cat((q_bias, torch.zeros_like(v_bias, requires_grad=False), v_bias))         st...

[View in documentation](convert_instructblipvideo_original_to_pytorch.py_docs.md)

