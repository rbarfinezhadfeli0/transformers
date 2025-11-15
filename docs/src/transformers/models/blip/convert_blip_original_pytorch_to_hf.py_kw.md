# Keywords: convert_blip_original_pytorch_to_hf.py

**File**: `src/transformers/models/blip/convert_blip_original_pytorch_to_hf.py`
**Keywords extracted**: 71

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...InterpolationMode  from transformers import (     BertTokenizer,     BlipConfig,     BlipForConditionalGeneration...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `BlipConfig`

Occurrences: 3

Context: ...from transformers import (     BertTokenizer,     BlipConfig,     BlipForConditionalGeneration,     BlipForIma...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `BlipForConditionalGeneration`

Occurrences: 2

Context: ...s import (     BertTokenizer,     BlipConfig,     BlipForConditionalGeneration,     BlipForImageTextRetrieval,     BlipForQuesti...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `BlipForImageTextRetrieval`

Occurrences: 2

Context: ...BlipConfig,     BlipForConditionalGeneration,     BlipForImageTextRetrieval,     BlipForQuestionAnswering, )   def load_demo_...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `BlipForQuestionAnswering`

Occurrences: 2

Context: ...nalGeneration,     BlipForImageTextRetrieval,     BlipForQuestionAnswering, )   def load_demo_image(image_size, device):    ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...m models.blip_vqa import blip_vqa from PIL import Image from torchvision import transforms from torchvisi...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ...rms from torchvision.transforms.functional import InterpolationMode  from transformers import (     BertTokenizer,   ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--config_path",...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...nterpolationMode.BICUBIC),             transforms.ToTensor(),             transforms.Normalize((0.48145466, ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import re  import requests import torch  # git cl...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `blip_decoder`

Occurrences: 2

Context: ...b.com/salesforce/BLIP.git from models.blip import blip_decoder from models.blip_itm import blip_itm from models....

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `blip_itm`

Occurrences: 3

Context: ... from models.blip import blip_decoder from models.blip_itm import blip_itm from models.blip_vqa import blip_...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `blip_vqa`

Occurrences: 3

Context: ... from models.blip_itm import blip_itm from models.blip_vqa import blip_vqa from PIL import Image from torchv...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `class_embedding`

Occurrences: 1

Context: ...   key = re.sub(r"encoder.cls_token", "embeddings.class_embedding", key)      if "self_attn" in key:         key = ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...eddings.position_embedding", key)     if "encoder.cls_token" in key:         key = re.sub(r"encoder.cls_token...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...convert_blip_checkpoint(pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak model's weigh...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `convert_blip_checkpoint`

Occurrences: 2

Context: ...ion", key)      return key   @torch.no_grad() def convert_blip_checkpoint(pytorch_dump_folder_path, config_path=None):     ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...fig_path is not None:         config = BlipConfig.from_pretrained(config_path)     else:         config = BlipConfi...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `hf_itm_model`

Occurrences: 6

Context: ...    modified_state_dict[renamed_key] = value      hf_itm_model = BlipForImageTextRetrieval(config)      question...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `hf_model`

Occurrences: 5

Context: ...n_dim=512, text_config={}, vision_config={})      hf_model = BlipForConditionalGeneration(config).eval()    ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `hf_vqa_model`

Occurrences: 4

Context: ...    modified_state_dict[renamed_key] = value      hf_vqa_model = BlipForQuestionAnswering(config)      hf_vqa_mo...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...BlipForQuestionAnswering, )   def load_demo_image(image_size, device):     img_url = "https://storage.googleap...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `img_url`

Occurrences: 2

Context: ... )   def load_demo_image(image_size, device):     img_url = "https://storage.googleapis.com/sfr-vision-lang...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...m_pretrained("google-bert/bert-base-uncased")     input_ids = tokenizer(["a picture of"]).input_ids      out ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `itm_model`

Occurrences: 3

Context: ...h/BLIP/models/model_base_retrieval_coco.pth"      itm_model = blip_itm(pretrained=model_url, image_size=image...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `load_demo_image`

Occurrences: 2

Context: ...tRetrieval,     BlipForQuestionAnswering, )   def load_demo_image(image_size, device):     img_url = "https://stora...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 3

Context: ...ied_state_dict[renamed_key] = value      hf_model.load_state_dict(modified_state_dict)      image_size = 384     im...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...on,         return_tensors="pt",         padding="max_length",         truncation=True,         max_length=35,...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `model_base_capfilt_large`

Occurrences: 1

Context: ...apis.com/sfr-vision-language-research/BLIP/models/model_base_capfilt_large.pth"      pt_model = blip_decoder(pretrained=mode...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `model_base_retrieval_coco`

Occurrences: 1

Context: ...apis.com/sfr-vision-language-research/BLIP/models/model_base_retrieval_coco.pth"      itm_model = blip_itm(pretrained=model_u...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `model_base_vqa_capfilt_large`

Occurrences: 1

Context: ...apis.com/sfr-vision-language-research/BLIP/models/model_base_vqa_capfilt_large.pth"     )      vqa_model = blip_vqa(pretrained=m...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `model_url`

Occurrences: 7

Context: ... BlipForConditionalGeneration(config).eval()      model_url = "https://storage.googleapis.com/sfr-vision-lang...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `model_vqa`

Occurrences: 1

Context: ...apis.com/sfr-vision-language-research/BLIP/models/model_vqa.pth'     model_url = (         "https://storage.g...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `models.blip`

Occurrences: 1

Context: ...clone https://github.com/salesforce/BLIP.git from models.blip import blip_decoder from models.blip_itm import b...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `models.blip_itm`

Occurrences: 1

Context: ...LIP.git from models.blip import blip_decoder from models.blip_itm import blip_itm from models.blip_vqa import blip_...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `models.blip_vqa`

Occurrences: 1

Context: ...decoder from models.blip_itm import blip_itm from models.blip_vqa import blip_vqa from PIL import Image from torchv...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `modified_state_dict`

Occurrences: 15

Context: ..., vit="base")     pt_model = pt_model.eval()      modified_state_dict = pt_model.state_dict()     for key in modified_s...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...f_attn.projection", key)      return key   @torch.no_grad() def convert_blip_checkpoint(pytorch_dump_folder...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `out_itm`

Occurrences: 2

Context: ...modified_state_dict)     hf_itm_model.eval()      out_itm = hf_itm_model(question_input_ids, image, use_itm...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nfig.json of model to convert")     args = parser.parse_args()      convert_blip_checkpoint(args.pytorch_dump_...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...der.norm", "post_layernorm", key)     if "encoder.patch_embed.proj" in key:         key = re.sub(r"encoder.patc...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...= re.sub(r"encoder.patch_embed.proj", "embeddings.patch_embedding", key)      if "encoder.pos_embed" in key:       ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 2

Context: ...mbeddings.patch_embedding", key)      if "encoder.pos_embed" in key:         key = re.sub(r"encoder.pos_embed...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...   key = re.sub(r"encoder.pos_embed", "embeddings.position_embedding", key)     if "encoder.cls_token" in key:        ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...m" in key:         key = re.sub(r"encoder.norm", "post_layernorm", key)     if "encoder.patch_embed.proj" in key: ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ...onfig_path)     else:         config = BlipConfig(projection_dim=512, text_config={}, vision_config={})      hf_mo...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `pt_model`

Occurrences: 4

Context: ...ch/BLIP/models/model_base_capfilt_large.pth"      pt_model = blip_decoder(pretrained=model_url, image_size=3...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ...ey   @torch.no_grad() def convert_blip_checkpoint(pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `question_input_ids`

Occurrences: 5

Context: ...estion = ["How many dogs are in this image?"]     question_input_ids = tokenizer(question, return_tensors="pt").input_...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `raw_image`

Occurrences: 2

Context: ...m/sfr-vision-language-research/BLIP/demo.jpg"     raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `rename_key`

Occurrences: 4

Context: ...e).unsqueeze(0).to(device)     return image   def rename_key(key):     if "visual_encoder" in key:         key...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `renamed_key`

Occurrences: 6

Context: ...     value = modified_state_dict.pop(key)         renamed_key = rename_key(key)         modified_state_dict[ren...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...r the License.  import argparse import re  import requests import torch  # git clone https://github.com/sale...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...e?"]     question_input_ids = tokenizer(question, return_tensors="pt").input_ids      answer = hf_vqa_model.genera...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...ch_dump_folder_path is not None:         hf_model.save_pretrained(pytorch_dump_folder_path)      # model_url = 'htt...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ... if "attn" in key:         key = re.sub(r"attn", "self_attn", key)     if "norm1" in key:         key = re.su...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ..._model.eval()      modified_state_dict = pt_model.state_dict()     for key in modified_state_dict.copy():     ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...:         config = BlipConfig(projection_dim=512, text_config={}, vision_config={})      hf_model = BlipForCond...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ...import argparse import re  import requests import torch  # git clone https://github.com/salesforce/BLIP.g...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `torchvision`

Occurrences: 2

Context: ...ip_vqa import blip_vqa from PIL import Image from torchvision import transforms from torchvision.transforms.fun...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `torchvision.transforms.functional`

Occurrences: 1

Context: ...ort Image from torchvision import transforms from torchvision.transforms.functional import InterpolationMode  from transformers impor...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...nsforms.functional import InterpolationMode  from transformers import (     BertTokenizer,     BlipConfig,     B...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `transforms`

Occurrences: 6

Context: ...vqa from PIL import Image from torchvision import transforms from torchvision.transforms.functional import Int...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `use_itm_head`

Occurrences: 2

Context: ...out_itm = hf_itm_model(question_input_ids, image, use_itm_head=True)     out = hf_itm_model(question_input_ids, ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ... = BlipConfig(projection_dim=512, text_config={}, vision_config={})      hf_model = BlipForConditionalGeneration(...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ... in key:         key = re.sub("visual_encoder*", "vision_model.encoder", key)     if "blocks" in key:         ke...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `visual_encoder`

Occurrences: 2

Context: ...)     return image   def rename_key(key):     if "visual_encoder" in key:         key = re.sub("visual_encoder*", ...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

### `vqa_model`

Occurrences: 3

Context: ...dels/model_base_vqa_capfilt_large.pth"     )      vqa_model = blip_vqa(pretrained=model_url, image_size=image...

[View in documentation](convert_blip_original_pytorch_to_hf.py_docs.md)

