# Keywords: convert_metaclip_2_to_hf.py

**File**: `src/transformers/models/metaclip_2/convert_metaclip_2_to_hf.py`
**Keywords extracted**: 111

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...to hub: {e}")   def main():     parser = argparse.ArgumentParser(description="Convert MetaCLIP 2 to Hugging Face f...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...el_and_transforms  from transformers import (     AutoTokenizer,     CLIPImageProcessor,     CLIPProcessor,     M...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ing import Optional  import torch from PIL import Image  # Import MetaCLIP modules from src.mini_clip.fac...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `MetaCLIP`

Occurrences: 15

Context: ...""" This script allows you to convert MetaCLIP 2 (worldwide) checkpoints from the original repos...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `Optional`

Occurrences: 2

Context: ..."""  import argparse import os from typing import Optional  import torch from PIL import Image  # Import Met...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...rt MetaCLIP 2 to Hugging Face format")     parser.add_argument("--checkpoint_path", required=True, help="Path to...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...name ViT-H-14-quickgelu-worldwide ``` """  import argparse import os from typing import Optional  import tor...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `base_key`

Occurrences: 16

Context: ...         v_weight = value[2 * dim :]              base_key = key.replace("attn.in_proj_weight", "")         ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `c_fc`

Occurrences: 4

Context: ...("ln_2", "layer_norm2")                 elif "mlp.c_fc" in new_key:                     new_key = new_ke...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `c_proj`

Occurrences: 4

Context: ...("mlp.c_fc", "mlp.fc1")                 elif "mlp.c_proj" in new_key:                     new_key = new_ke...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ... cd MetaCLIP python convert_metaclip_2_to_hf.py --checkpoint_path /path/to/checkpoint --model_name ViT-H-14-quickge...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ..., "embeddings.patch_embedding")             elif "class_embedding" in new_key:                 new_key = new_key.re...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `convert_state_dict`

Occurrences: 2

Context: ...n_dim,     )      return config, image_size   def convert_state_dict(metaclip_state_dict: dict[str, torch.Tensor]) -> ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `converted_models`

Occurrences: 1

Context: ...   parser.add_argument("--output_dir", default="./converted_models", help="Output directory for converted model")   ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `converted_state_dict`

Occurrences: 2

Context: ...aClip2Model(config)      # Convert state dict     converted_state_dict = convert_state_dict(original_model.state_dict())...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `create_hf_config`

Occurrences: 2

Context: ...  model.eval()     return model, preprocess   def create_hf_config(tokenizer: AutoTokenizer, model_name: str) -> tup...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `create_model_and_transforms`

Occurrences: 2

Context: ...etaCLIP modules from src.mini_clip.factory import create_model_and_transforms  from transformers import (     AutoTokenizer,   ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...size={"height": image_size, "width": image_size}, crop_size={"height": image_size, "width": image_size}     )...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `encode_image`

Occurrences: 1

Context: ...puts         orig_image_features = original_model.encode_image(processed_image)         orig_text_features = ori...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `encode_text`

Occurrences: 1

Context: ...mage)         orig_text_features = original_model.encode_text(input_ids)          # Normalize and compute logit...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 9

Context: ...7,             "vocab_size": 901629,             "eos_token_id": tokenizer.eos_token_id,             "hidden_act...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ....output_dir:         os.makedirs(args.output_dir, exist_ok=True)         hf_model.save_pretrained(args.outpu...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ..._final.weight":             new_key = "text_model.final_layer_norm.weight"         elif key == "ln_final.bias":     ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...or the eos token id     tokenizer = AutoTokenizer.from_pretrained("facebook/xlm-v-base")     config, image_size = c...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `hf_logits`

Occurrences: 6

Context: ...ids=input_ids, pixel_values=pixel_values)         hf_logits = hf_outputs.logits_per_image          # Debug: C...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `hf_model`

Occurrences: 12

Context: ...dict   def verify_conversion(     original_model, hf_model, preprocess, image_processor, tokenizer, test_ima...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `hf_outputs`

Occurrences: 4

Context: ...5].tolist()}")      with torch.no_grad():         hf_outputs = hf_model(input_ids=input_ids, pixel_values=pixe...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `hf_state_dict`

Occurrences: 9

Context: ...at."""     print("Converting state dict...")      hf_state_dict = {}      for key, value in metaclip_state_dict.i...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...            "num_hidden_layers": 32,             "hidden_act": "quick_gelu",             "projection_dim": 102...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...: 224,             "patch_size": 14,             "hidden_size": 1280,             "intermediate_size": 1280 * 4...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `hub_repo_name`

Occurrences: 3

Context: ... to Hugging Face Hub")     parser.add_argument("--hub_repo_name", help="Hub repository name")     parser.add_argu...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `image_embeds`

Occurrences: 1

Context: ...")         print(f"HF image features: {hf_outputs.image_embeds[0][:5].tolist()}")         print(f"HF model EOS t...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...ersion(     original_model, hf_model, preprocess, image_processor, tokenizer, test_image_path: Optional[str] = None...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `image_size`

Occurrences: 12

Context: ...   "ViT-H-14-quickgelu-worldwide": {             "image_size": 224,             "patch_size": 14,             ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `in_proj`

Occurrences: 4

Context: ...ithin transformer blocks                 if "attn.in_proj" in new_key:                     # Split the in_p...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `in_proj_bias`

Occurrences: 2

Context: ...tn.v_proj.weight"] = v_weight          elif "attn.in_proj_bias" in key:             # Split the combined qkv bia...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `in_proj_weight`

Occurrences: 2

Context: ... in metaclip_state_dict.items():         if "attn.in_proj_weight" in key:             # Split the combined qkv wei...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...ues, processed_image)      # Use tokenizer to get input_ids     texts = ["a cat", "a dog", "a bird"]     toke...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...14,             "hidden_size": 1280,             "intermediate_size": 1280 * 4,             "num_attention_heads": 16...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `k_bias`

Occurrences: 2

Context: ...// 3             q_bias = value[:dim]             k_bias = value[dim : 2 * dim]             v_bias = value...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...t             hf_state_dict[f"{base_key}self_attn.k_proj.weight"] = k_weight             hf_state_dict[f"{...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `k_weight`

Occurrences: 2

Context: ... 3             q_weight = value[:dim]             k_weight = value[dim : 2 * dim]             v_weight = val...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `ln_final`

Occurrences: 2

Context: ...s.position_embedding.weight"         elif key == "ln_final.weight":             new_key = "text_model.final_...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `ln_post`

Occurrences: 2

Context: ...place("ln_pre", "pre_layrnorm")             elif "ln_post" in new_key:                 new_key = new_key.re...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `ln_pre`

Occurrences: 2

Context: ...ngs.position_embedding.weight")             elif "ln_pre" in new_key:                 new_key = new_key.re...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `load_metaclip2_checkpoint`

Occurrences: 2

Context: ...     MetaClip2Config,     MetaClip2Model, )   def load_metaclip2_checkpoint(checkpoint_path: str, model_name: str) -> torch.n...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...shape)      # Load converted weights     hf_model.load_state_dict(converted_state_dict)      # Verify conversion   ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `logit_scale`

Occurrences: 3

Context: ...eepdim=True)         orig_logits = original_model.logit_scale.exp() * orig_image_features @ orig_text_features....

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `logits_per_image`

Occurrences: 1

Context: ...lues=pixel_values)         hf_logits = hf_outputs.logits_per_image          # Debug: Check HF model features        ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `max_length`

Occurrences: 2

Context: ... = tokenizer(texts, return_tensors="pt", padding="max_length", truncation=True, max_length=77)     input_ids =...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...            "num_hidden_layers": 24,             "max_position_embeddings": 77,             "vocab_size": 901629,          ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `metaclip_state_dict`

Occurrences: 3

Context: ...eturn config, image_size   def convert_state_dict(metaclip_state_dict: dict[str, torch.Tensor]) -> dict[str, torch.Tens...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `mini_clip`

Occurrences: 2

Context: ... import Image  # Import MetaCLIP modules from src.mini_clip.factory import create_model_and_transforms  from ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `model_configs`

Occurrences: 1

Context: ...facebookresearch/MetaCLIP/tree/main/src/mini_clip/model_configs.     """     print("Creating Hugging Face config....

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `model_name`

Occurrences: 13

Context: ..._to_hf.py --checkpoint_path /path/to/checkpoint --model_name ViT-H-14-quickgelu-worldwide ``` """  import argp...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `model_name_with_class`

Occurrences: 3

Context: ...For worldwide models, use WorldWideCLIP class     model_name_with_class = model_name     if "worldwide" in model_name.low...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...el.state_dict())      for name, param in hf_model.named_parameters():         print(name, param.shape)      # Load c...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `new_key`

Occurrences: 65

Context: ...ey, value in metaclip_state_dict.items():         new_key = key          # Handle specific mappings first b...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ... shape: {processed_image.shape}")      with torch.no_grad():         # Original model outputs         orig_...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...      "intermediate_size": 1280 * 4,             "num_attention_heads": 16,             "num_hidden_layers": 32,       ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...          "num_attention_heads": 16,             "num_hidden_layers": 32,             "hidden_act": "quick_gelu",    ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `orig_image_features`

Occurrences: 6

Context: ..._grad():         # Original model outputs         orig_image_features = original_model.encode_image(processed_image)   ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `orig_logits`

Occurrences: 6

Context: ..._text_features.norm(dim=-1, keepdim=True)         orig_logits = original_model.logit_scale.exp() * orig_image_f...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `orig_text_features`

Occurrences: 6

Context: ...ginal_model.encode_image(processed_image)         orig_text_features = original_model.encode_text(input_ids)          ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `original_model`

Occurrences: 8

Context: ...return hf_state_dict   def verify_conversion(     original_model, hf_model, preprocess, image_processor, tokenizer...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...              continue                 elif "attn.out_proj" in new_key:                     new_key = new_ke...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...quickgelu-worldwide)")     parser.add_argument("--output_dir", default="./converted_models", help="Output dire...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... test image for verification")      args = parser.parse_args()      # Load original model     original_model, ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...   new_key = new_key.replace("conv1", "embeddings.patch_embedding")             elif "class_embedding" in new_key: ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...e": {             "image_size": 224,             "patch_size": 14,             "hidden_size": 1280,           ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...cessed_image = preprocess(image).unsqueeze(0)     pixel_values = image_processor(image, return_tensors="pt").pix...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...ng":             new_key = "text_model.embeddings.position_embedding.weight"         elif key == "ln_final.weight":   ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 3

Context: ...ings.token_embedding.weight"         elif key == "positional_embedding":             new_key = "text_model.embeddings.po...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...            new_key = new_key.replace("ln_post", "post_layernorm")             elif "transformer.resblocks" in new...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `pre_layrnorm`

Occurrences: 1

Context: ...             new_key = new_key.replace("ln_pre", "pre_layrnorm")             elif "ln_post" in new_key:         ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `processed_image`

Occurrences: 6

Context: ...), color="red")      # Verify image processor     processed_image = preprocess(image).unsqueeze(0)     pixel_values...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `projection_dim`

Occurrences: 12

Context: ...         "hidden_act": "quick_gelu",             "projection_dim": 1024,         },         "ViT-H-14-378-worldwid...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...logits).abs().max()}")         return False   def push_to_hub(hf_model: MetaClip2Model, processor: CLIPProcesso...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `q_bias`

Occurrences: 2

Context: ...            dim = value.shape[0] // 3             q_bias = value[:dim]             k_bias = value[dim : 2 ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...              hf_state_dict[f"{base_key}self_attn.q_proj.weight"] = q_weight             hf_state_dict[f"{...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `q_weight`

Occurrences: 2

Context: ...            dim = value.shape[0] // 3             q_weight = value[:dim]             k_weight = value[dim : ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `quick_gelu`

Occurrences: 2

Context: ...um_hidden_layers": 32,             "hidden_act": "quick_gelu",             "projection_dim": 1024,         }, ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ..._model: MetaClip2Model, processor: CLIPProcessor, repo_name: str):     """Push the converted model to Hugging...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...eeze(0)     pixel_values = image_processor(image, return_tensors="pt").pixel_values     print("Shape of pixel_valu...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...(args.output_dir, exist_ok=True)         hf_model.save_pretrained(args.output_dir)         processor.save_pretraine...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `self_attn`

Occurrences: 8

Context: ...      new_key = new_key.replace("attn.out_proj", "self_attn.out_proj")                 elif "ln_1" in new_key...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `src.mini_clip.factory`

Occurrences: 1

Context: ... PIL import Image  # Import MetaCLIP modules from src.mini_clip.factory import create_model_and_transforms  from transfor...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...ed_state_dict = convert_state_dict(original_model.state_dict())      for name, param in hf_model.named_paramet...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...     parser.add_argument("--push_to_hub", action="store_true", help="Push to Hugging Face Hub")     parser.add...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `test_image`

Occurrences: 2

Context: ..."Hub repository name")     parser.add_argument("--test_image", help="Path to test image for verification")    ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `test_image_path`

Occurrences: 4

Context: ...hf_model, preprocess, image_processor, tokenizer, test_image_path: Optional[str] = None ) -> bool:     """Verify th...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `text_config`

Occurrences: 5

Context: ...    "projection_dim": 1280,         },     }      text_config = text_configs[model_name]     projection_dim = t...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `text_configs`

Occurrences: 2

Context: ...ision_config["image_size"]      # Text config     text_configs = {         "ViT-H-14-quickgelu-worldwide": {    ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `text_embeds`

Occurrences: 1

Context: ...res         print(f"HF text features: {hf_outputs.text_embeds[0][:5].tolist()}")         print(f"HF image featu...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `text_model`

Occurrences: 7

Context: ... "token_embedding.weight":             new_key = "text_model.embeddings.token_embedding.weight"         elif k...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `text_projection`

Occurrences: 2

Context: ...orientation for Linear layer         elif key == "text_projection":             new_key = "text_projection.weight" ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 2

Context: ...             value = value.T         elif key == "token_embedding.weight":             new_key = "text_model.embedd...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `token_inputs`

Occurrences: 2

Context: ..._ids     texts = ["a cat", "a dog", "a bird"]     token_inputs = tokenizer(texts, return_tensors="pt", padding="...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `torch`

Occurrences: 8

Context: ...rse import os from typing import Optional  import torch from PIL import Image  # Import MetaCLIP modules ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `transformers`

Occurrences: 1

Context: ....factory import create_model_and_transforms  from transformers import (     AutoTokenizer,     CLIPImageProcesso...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...worldwide ``` """  import argparse import os from typing import Optional  import torch from PIL import Ima...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `v_bias`

Occurrences: 2

Context: ...        k_bias = value[dim : 2 * dim]             v_bias = value[2 * dim :]              base_key = key.re...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...t             hf_state_dict[f"{base_key}self_attn.v_proj.weight"] = v_weight          elif "attn.in_proj_b...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `v_weight`

Occurrences: 2

Context: ...      k_weight = value[dim : 2 * dim]             v_weight = value[2 * dim :]              base_key = key.re...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `verify_conversion`

Occurrences: 2

Context: ...j.bias"] = v_bias      return hf_state_dict   def verify_conversion(     original_model, hf_model, preprocess, image_...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...    "projection_dim": 1280,         },     }      vision_config = vision_configs[model_name]     image_size = vis...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `vision_configs`

Occurrences: 2

Context: ...Hugging Face config...")      # Vision config     vision_configs = {         "ViT-H-14-quickgelu-worldwide": {    ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ..."):             new_key = key.replace("visual.", "vision_model.")              # Handle specific vision model co...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `visual_projection`

Occurrences: 1

Context: ...  if key == "visual.proj":             new_key = "visual_projection.weight"             # Don't transpose! MetaCLIP: ...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...      "max_position_embeddings": 77,             "vocab_size": 901629,             "eos_token_id": tokenizer.e...

[View in documentation](convert_metaclip_2_to_hf.py_docs.md)

