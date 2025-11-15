# Keywords: convert_udop_to_hf.py

**File**: `src/transformers/models/udop/convert_udop_to_hf.py`
**Keywords extracted**: 75

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `IMAGENET_DEFAULT_MEAN`

Occurrences: 3

Context: ...Tokenizer, ) from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD   def original_transform(im...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image from torchvision import transforms as T  from tra...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )     parser.add_argument( ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `ToTensor`

Occurrences: 1

Context: ...T.Resize([image_size, image_size]),             T.ToTensor(),             T.Normalize(mean=IMAGENET_DEFAULT_...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `UdopConfig`

Occurrences: 2

Context: ...ormers import (     LayoutLMv3ImageProcessor,     UdopConfig,     UdopForConditionalGeneration,     UdopProces...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `UdopForConditionalGeneration`

Occurrences: 2

Context: ...    LayoutLMv3ImageProcessor,     UdopConfig,     UdopForConditionalGeneration,     UdopProcessor,     UdopTokenizer, ) from tra...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `UdopProcessor`

Occurrences: 2

Context: ...UdopConfig,     UdopForConditionalGeneration,     UdopProcessor,     UdopTokenizer, ) from transformers.image_uti...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `UdopTokenizer`

Occurrences: 2

Context: ...pForConditionalGeneration,     UdopProcessor,     UdopTokenizer, ) from transformers.image_utils import IMAGENET_...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="udop-la...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ... made?"     prompt_ids = tokenizer.encode(prompt, add_special_tokens=False)      image = get_image()     # words, boxe...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 3

Context: ...rmers/issues/29591 for details     # fmt: off     additional_special_tokens = ['<extra_id_99>', '<extra_id_98>', '<extra_id_9...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `apply_tesseract`

Occurrences: 1

Context: ...se)      image = get_image()     # words, boxes = apply_tesseract(image, lang=None)     # fmt: off     words = ['7'...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: .../microsoft/i-Code/tree/main/i-Code-Doc"""  import argparse  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...05, 2773, 1]])  # fmt: skip         torch.testing.assert_close(EXPECTED_INPUT_IDS, input_ids)         bbox = enc...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...new_tokens=20)      print("Generated:", tokenizer.batch_decode(outputs, skip_special_tokens=True))      # autore...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `bbox_list`

Occurrences: 3

Context: ..., 779, 996]]     # fmt: on     text_list = []     bbox_list = []     for text, box in zip(words, boxes):     ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `bbox_udop`

Occurrences: 1

Context: ...b_download(repo_id="nielsr/test-image", filename="bbox_udop.pt", repo_type="dataset")     bbox = torch.load(f...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...ath=None, push_to_hub=False):     # model_name to checkpoint_path     name_to_checkpoint_path = {         "udop-lar...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ... bbox_list.append(box)      input_ids = tokenizer.convert_tokens_to_ids(text_list)      input_ids = prompt_ids + input_id...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `convert_udop_checkpoint`

Occurrences: 2

Context: ...or(bbox).unsqueeze(0).float(), pixel_values   def convert_udop_checkpoint(model_name, pytorch_dump_folder_path=None, push_t...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `decoder_input_ids`

Occurrences: 3

Context: ...orward pass..")     with torch.no_grad():         decoder_input_ids = torch.tensor([[101]])         outputs = model(i...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...2" in model_name else 224     config = UdopConfig(decoder_start_token_id=0, image_size=image_size)     model = UdopForCond...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `embed_patches`

Occurrences: 2

Context: ...pected_keys)     assert missing_keys == ["encoder.embed_patches.proj.weight", "encoder.embed_patches.proj.bias"] ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `extra_ids`

Occurrences: 1

Context: ...ssert unexpected_keys == ["pos_embed"]      # Add extra_ids to the special token list     # NOTE special toke...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `fixtures_docvqa`

Occurrences: 1

Context: ...ub_download(         repo_id="hf-internal-testing/fixtures_docvqa", filename="document_2.png", repo_type="dataset" ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...0>']     # fmt: on      tokenizer = UdopTokenizer.from_pretrained(         "/Users/nielsrogge/Documents/UDOP/udop-u...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...input_ids, **model_kwargs, max_new_tokens=20)     generated_text = tokenizer.batch_decode(outputs, skip_special_to...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `get_image`

Occurrences: 3

Context: ...  image = transform(image)     return image   def get_image():     filepath = hf_hub_download(         repo_i...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 5

Context: ...rgparse  import torch from huggingface_hub import hf_hub_download from PIL import Image from torchvision import tra...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...i-Code-Doc"""  import argparse  import torch from huggingface_hub import hf_hub_download from PIL import Image from...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...age_processor = LayoutLMv3ImageProcessor(         image_mean=IMAGENET_DEFAULT_MEAN, image_std=IMAGENET_DEFAULT...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...eturn image   def prepare_dummy_inputs(tokenizer, image_processor):     prompt = "Question answering. What is the n...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...GENET_DEFAULT_STD   def original_transform(image, image_size=224):     transform = T.Compose(         [       ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...cessor(         image_mean=IMAGENET_DEFAULT_MEAN, image_std=IMAGENET_DEFAULT_STD, size=size     )     process...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...Processor,     UdopTokenizer, ) from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `input_ids`

Occurrences: 17

Context: ...sub_token)             bbox_list.append(box)      input_ids = tokenizer.convert_tokens_to_ids(text_list)     ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `input_ids_udop`

Occurrences: 1

Context: ...b_download(repo_id="nielsr/test-image", filename="input_ids_udop.pt", repo_type="dataset")     input_ids = torch.l...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...weights     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)     print("Missing keys...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...ame]     state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)      print("Checkpoint ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...del.generate(input_ids=input_ids, **model_kwargs, max_new_tokens=20)      print("Generated:", tokenizer.batch_deco...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ... v in state_dict.items()}      # load weights     missing_keys, unexpected_keys = model.load_state_dict(state_di...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `model_kwargs`

Occurrences: 4

Context: ...e decoding     print("Testing generation...")     model_kwargs = {"bbox": bbox, "pixel_values": pixel_values}   ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `model_name`

Occurrences: 9

Context: ...oat(), pixel_values   def convert_udop_checkpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `name_to_checkpoint_path`

Occurrences: 2

Context: ...b=False):     # model_name to checkpoint_path     name_to_checkpoint_path = {         "udop-large": "/Users/nielsrogge/Docu...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...t("Testing single forward pass..")     with torch.no_grad():         decoder_input_ids = torch.tensor([[101...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 2

Context: ...ssor(image, return_tensors="pt").pixel_values     original_pixel_values = original_transform(image, image_size=image_proc...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `original_transform`

Occurrences: 2

Context: ...IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_STD   def original_transform(image, image_size=224):     transform = T.Compose...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... the Hugging Face hub.",     )      args = parser.parse_args()     convert_udop_checkpoint(args.model_name, ar...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...[[0, 0, 0, 0]] * len(prompt_ids) + bbox_list      pixel_values = image_processor(image, return_tensors="pt").pix...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `pixel_values_filename`

Occurrences: 2

Context: ...box = torch.load(filepath, weights_only=True)     pixel_values_filename = "pixel_values_udop_512.pt" if "512" in model_na...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...tches.proj.bias"]     assert unexpected_keys == ["pos_embed"]      # Add extra_ids to the special token list ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `prepare_dummy_inputs`

Occurrences: 3

Context: ...(filepath).convert("RGB")      return image   def prepare_dummy_inputs(tokenizer, image_processor):     prompt = "Questi...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `prompt_ids`

Occurrences: 3

Context: ...answering. In which year is the report made?"     prompt_ids = tokenizer.encode(prompt, add_special_tokens=Fal...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...kpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     # model_name to checkpoint_path     n...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ..._values   def convert_udop_checkpoint(model_name, pytorch_dump_folder_path=None, push_to_hub=False):     # model_name to che...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 3

Context: ...nielsrogge/Documents/UDOP/udop-unimodel-large-224/pytorch_model.bin",         "udop-large-512": "/Users/nielsrogg...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ..._image():     filepath = hf_hub_download(         repo_id="hf-internal-testing/fixtures_docvqa", filename="...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `repo_type`

Occurrences: 4

Context: ...ting/fixtures_docvqa", filename="document_2.png", repo_type="dataset"     )     image = Image.open(filepath)....

[View in documentation](convert_udop_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...x_list      pixel_values = image_processor(image, return_tensors="pt").pixel_values     original_pixel_values = or...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...torch_dump_folder_path is not None:         model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...int("Generated:", tokenizer.batch_decode(outputs, skip_special_tokens=True))      # autoregressive decoding with origin...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...nt_path = name_to_checkpoint_path[model_name]     state_dict = torch.load(checkpoint_path, map_location="cpu",...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `sub_token`

Occurrences: 2

Context: ...sub_tokens = tokenizer.tokenize(text)         for sub_token in sub_tokens:             text_list.append(sub_t...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `sub_tokens`

Occurrences: 2

Context: ...      if text == "":             continue         sub_tokens = tokenizer.tokenize(text)         for sub_token ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `text_list`

Occurrences: 3

Context: ...85, 993], [293, 983, 779, 996]]     # fmt: on     text_list = []     bbox_list = []     for text, box in zip(...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `torch`

Occurrences: 14

Context: .../tree/main/i-Code-Doc"""  import argparse  import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `torchvision`

Occurrences: 1

Context: ...import hf_hub_download from PIL import Image from torchvision import transforms as T  from transformers import ...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...age from torchvision import transforms as T  from transformers import (     LayoutLMv3ImageProcessor,     UdopCo...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ion,     UdopProcessor,     UdopTokenizer, ) from transformers.image_utils import IMAGENET_DEFAULT_MEAN, IMAGENET_DEFAULT_ST...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `transforms`

Occurrences: 1

Context: ...oad from PIL import Image from torchvision import transforms as T  from transformers import (     LayoutLMv3Im...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ...ct.items()}      # load weights     missing_keys, unexpected_keys = model.load_state_dict(state_dict, strict=False)...

[View in documentation](convert_udop_to_hf.py_docs.md)

### `weights_only`

Occurrences: 4

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)      print("Checkpoint path:", checkpoint_p...

[View in documentation](convert_udop_to_hf.py_docs.md)

