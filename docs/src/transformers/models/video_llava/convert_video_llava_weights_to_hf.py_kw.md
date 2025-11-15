# Keywords: convert_video_llava_weights_to_hf.py

**File**: `src/transformers/models/video_llava/convert_video_llava_weights_to_hf.py`
**Keywords extracted**: 72

---

## Keyword Index

### `AddedToken`

Occurrences: 3

Context: ...t hf_hub_download  from transformers import (     AddedToken,     AutoConfig,     AutoTokenizer,     VideoLlav...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...put_hub_path)   def main():     parser = argparse.ArgumentParser(         epilog=EPILOG_TXT,         formatter_cla...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...d  from transformers import (     AddedToken,     AutoConfig,     AutoTokenizer,     VideoLlavaConfig,     Vid...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...mers import (     AddedToken,     AutoConfig,     AutoTokenizer,     VideoLlavaConfig,     VideoLlavaForCondition...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `LanguageBind`

Occurrences: 2

Context: ...t_hub_path org/video_llava-7b --old_state_dict_id LanguageBind/Video-LLaVA-7B  Example for creating the old stat...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `MultivariateNormal`

Occurrences: 1

Context: ...   dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `RawDescriptionHelpFormatter`

Occurrences: 1

Context: ...ilog=EPILOG_TXT,         formatter_class=argparse.RawDescriptionHelpFormatter,     )     parser.add_argument(         "--text_m...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...      if len(model_state_dict) > 0:         raise RuntimeError(f"Missing keys in state dict: {model_state_dict}"...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `VideoLlavaConfig`

Occurrences: 2

Context: ...ddedToken,     AutoConfig,     AutoTokenizer,     VideoLlavaConfig,     VideoLlavaForConditionalGeneration,     Vide...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `VideoLlavaForCausalLM`

Occurrences: 2

Context: ...deo_llava.model.language_model.video_llava import VideoLlavaForCausalLM      # load model     kwargs = {"device_map": "au...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `VideoLlavaForConditionalGeneration`

Occurrences: 2

Context: ...fig,     AutoTokenizer,     VideoLlavaConfig,     VideoLlavaForConditionalGeneration,     VideoLlavaImageProcessor,     VideoLlavaProc...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `VideoLlavaImageProcessor`

Occurrences: 2

Context: ...nfig,     VideoLlavaForConditionalGeneration,     VideoLlavaImageProcessor,     VideoLlavaProcessor, )   EPILOG_TXT = """Exa...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `VideoLlavaProcessor`

Occurrences: 2

Context: ...onalGeneration,     VideoLlavaImageProcessor,     VideoLlavaProcessor, )   EPILOG_TXT = """Example:     python transfor...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...rse.RawDescriptionHelpFormatter,     )     parser.add_argument(         "--text_model_id",         help="Hub loc...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...alized=False), special_tokens=True)     tokenizer.add_special_tokens({"pad_token": "<pad>"})     tokenizer.padding_sid...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...izer.from_pretrained(text_model_id)     tokenizer.add_tokens(AddedToken("<image>", special=True, normalized=Fa...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...sions and # limitations under the License. import argparse  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 2

Context: ...tor.2": "multi_modal_projector.linear_2", }   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key,...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `convert_video_llava_llama_to_hf`

Occurrences: 2

Context: ...dict[key] = value     return new_state_dict   def convert_video_llava_llama_to_hf(text_model_id, vision_model_id, output_hub_path, ...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `convert_video_llava_weights_to_hf`

Occurrences: 1

Context: ... transformers/src/transformers/models/video_llava/convert_video_llava_weights_to_hf.py --text_model_id lmsys/vicuna-7b-v1.5 --vision_...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `covariance_matrix`

Occurrences: 1

Context: ...utions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)      # We add an image and video to...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...LlavaForCausalLM      # load model     kwargs = {"device_map": "auto", "dtype": torch.float16}     model = Vid...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...expansion_embeddings = model.language_model.model.embed_tokens.weight.data     mu = torch.mean(pre_expansion_emb...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `formatter_class`

Occurrences: 1

Context: ...rgumentParser(         epilog=EPILOG_TXT,         formatter_class=argparse.RawDescriptionHelpFormatter,     )     p...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ... torch.float16}     model = VideoLlavaForCausalLM.from_pretrained("LanguageBind/Video-LLaVA-7B-hf", **kwargs)      ...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `get_vision_tower`

Occurrences: 1

Context: ...hf", **kwargs)      # load vision tower     model.get_vision_tower().load_model()      # Save state dict     torch.s...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rgparse  import torch from huggingface_hub import hf_hub_download  from transformers import (     AddedToken,     A...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `hf_models`

Occurrences: 1

Context: ...tate dict     torch.save(model.state_dict(), "tmp/hf_models/video_llava-7b/model_state_dict.bin") """  KEYS_T...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...r the License. import argparse  import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...<pad>"})     tokenizer.padding_side = "left"      image_processor = VideoLlavaImageProcessor.from_pretrained(vision...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `image_tower`

Occurrences: 5

Context: ...deo_tower.video_tower": "video_tower",     "model.image_tower.image_tower": "image_tower",     "model.mm_projec...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `inv_freq`

Occurrences: 1

Context: ... in state_dict.items():         if key.endswith(".inv_freq"):             continue         for key_to_modify...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...th(".inv_freq"):             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 8

Context: ...hon:      import torch     from video_llava.model.language_model.video_llava import VideoLlavaForCausalLM      # l...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...ector",     "model": "language_model.model",     "lm_head": "language_model.lm_head",     "video_tower": "v...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `load_model`

Occurrences: 1

Context: ... # load vision tower     model.get_vision_tower().load_model()      # Save state dict     torch.save(model.sta...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...onvert_state_dict_to_hf(state_dict)         model.load_state_dict(state_dict, strict=False, assign=True)         mo...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...         state_dict = torch.load(state_dict_path, map_location="cpu", weights_only=True)         state_dict = co...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `mm_projector`

Occurrences: 1

Context: ...age_tower.image_tower": "image_tower",     "model.mm_projector": "multi_modal_projector",     "model": "language...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 6

Context: ...model.state_dict(), "tmp/hf_models/video_llava-7b/model_state_dict.bin") """  KEYS_TO_MODIFY_MAPPING = {     "model....

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 5

Context: ...tower": "image_tower",     "model.mm_projector": "multi_modal_projector",     "model": "language_model.model",     "lm_he...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `multivariate_normal`

Occurrences: 1

Context: ...eddings - mu)) / n     dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * s...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ...:             continue         for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():             if...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ...}   def convert_state_dict_to_hf(state_dict):     new_state_dict = {}     for key, value in state_dict.items():   ...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `old_state_dict_id`

Occurrences: 5

Context: ...ge-patch14 --output_hub_path org/video_llava-7b --old_state_dict_id LanguageBind/Video-LLaVA-7B  Example for creating...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `output_hub_path`

Occurrences: 6

Context: ...--vision_model_id openai/clip-vit-large-patch14 --output_hub_path org/video_llava-7b --old_state_dict_id LanguageBi...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ...s())      # Pad to 64 for performance reasons     pad_shape = 64     state_dict_temp = "pytorch_model-0000{i}...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...l_tokens=True)     tokenizer.add_special_tokens({"pad_token": "<pad>"})     tokenizer.padding_side = "left"  ...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...eoLlavaConfig(text_config=text_config)     config.pad_token_id = 32002      with torch.device("meta"):         m...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...cial_tokens({"pad_token": "<pad>"})     tokenizer.padding_side = "left"      image_processor = VideoLlavaImagePr...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... `model_state_dict.bin`",     )     args = parser.parse_args()     convert_video_llava_llama_to_hf(         ar...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `pre_expansion_embeddings`

Occurrences: 5

Context: ...ing keys in state dict: {model_state_dict}")      pre_expansion_embeddings = model.language_model.model.embed_tokens.weight....

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...000:].shape[0])),         dim=0,     )      model.push_to_hub(output_hub_path)     processor.push_to_hub(output...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...reasons     pad_shape = 64     state_dict_temp = "pytorch_model-0000{i}-of-00002.bin"     for shard in range(1, 3...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ... and video token so we resize the model     model.resize_token_embeddings(config.text_config.vocab_size + 3, pad_shape)    ...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `set_default_dtype`

Occurrences: 1

Context: ...d, output_hub_path, old_state_dict_id):     torch.set_default_dtype(torch.float16)     text_config = AutoConfig.from_...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...Token("<image>", special=True, normalized=False), special_tokens=True)     tokenizer.add_tokens(AddedToken("<video...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 9

Context: ...del()      # Save state dict     torch.save(model.state_dict(), "tmp/hf_models/video_llava-7b/model_state_dict...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `state_dict_path`

Occurrences: 2

Context: ...-00002.bin"     for shard in range(1, 3):         state_dict_path = hf_hub_download(old_state_dict_id, state_dict_t...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `state_dict_temp`

Occurrences: 2

Context: ...64 for performance reasons     pad_shape = 64     state_dict_temp = "pytorch_model-0000{i}-of-00002.bin"     for sh...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...):     torch.set_default_dtype(torch.float16)     text_config = AutoConfig.from_pretrained(text_model_id)      ...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `text_model_id`

Occurrences: 6

Context: ...ideo_llava/convert_video_llava_weights_to_hf.py --text_model_id lmsys/vicuna-7b-v1.5 --vision_model_id openai/cli...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 12

Context: ...ations under the License. import argparse  import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...from huggingface_hub import hf_hub_download  from transformers import (     AddedToken,     AutoConfig,     Auto...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `video_llava`

Occurrences: 5

Context: ...:     python transformers/src/transformers/models/video_llava/convert_video_llava_weights_to_hf.py --text_model...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `video_llava.model.language_model.video_llava`

Occurrences: 1

Context: ...dict file with Python:      import torch     from video_llava.model.language_model.video_llava import VideoLlavaForCausalLM      # load model   ...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `video_tower`

Occurrences: 5

Context: ....bin") """  KEYS_TO_MODIFY_MAPPING = {     "model.video_tower.video_tower": "video_tower",     "model.image_tow...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...e_model.lm_head",     "video_tower": "video_tower.vision_model",     "image_tower": "image_tower.vision_model", ...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `vision_model_id`

Occurrences: 5

Context: ...s_to_hf.py --text_model_id lmsys/vicuna-7b-v1.5 --vision_model_id openai/clip-vit-large-patch14 --output_hub_path o...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ... model.resize_token_embeddings(config.text_config.vocab_size + 3, pad_shape)     model.language_model.model.em...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(state_dict_path, map_location="cpu", weights_only=True)         state_dict = convert_state_dict_to_...

[View in documentation](convert_video_llava_weights_to_hf.py_docs.md)

