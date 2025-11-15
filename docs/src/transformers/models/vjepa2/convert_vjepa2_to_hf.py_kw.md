# Keywords: convert_vjepa2_to_hf.py

**File**: `src/transformers/models/vjepa2/convert_vjepa2_to_hf.py`
**Keywords extracted**: 96

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...requests import torch from huggingface_hub import HfApi from PIL import Image  from transformers import V...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `Image`

Occurrences: 2

Context: ...from huggingface_hub import HfApi from PIL import Image  from transformers import VJEPA2Config, VJEPA2Mod...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `NamedTemporaryFile`

Occurrences: 1

Context: ..._name} to {hf_repo}/original/")     with tempfile.NamedTemporaryFile() as fn:         local_path = fn.name         tor...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `Path`

Occurrences: 3

Context: ...rse import os import tempfile from pathlib import Path  import numpy as np import requests import torch ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `VJEPA2Config`

Occurrences: 5

Context: ...i from PIL import Image  from transformers import VJEPA2Config, VJEPA2Model, VJEPA2VideoProcessor from transform...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...mask_tokens=10,         )     else:         raise ValueError("Model not supported")   def convert_encoder_keys...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--model_name",         default="vit_lar...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `apply_masks`

Occurrences: 2

Context: ...transformers.models.vjepa2.modeling_vjepa2 import apply_masks   HUB_REPO = "https://github.com/facebookresearch...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import os import tempfile from pathlib import Pat...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `context_mask`

Occurrences: 10

Context: ...er_outputs.shape         # test full mask         context_mask = [torch.arange(N, device=pixel_values_videos.dev...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `convert_and_test_vjepa2_checkpoint`

Occurrences: 2

Context: ...rint("Uploading complete")   @torch.no_grad() def convert_and_test_vjepa2_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `convert_encoder_keys`

Occurrences: 2

Context: ...    raise ValueError("Model not supported")   def convert_encoder_keys(model_state_dict, og_encoder_state_dict, config):...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `convert_predictor_keys`

Occurrences: 2

Context: ...key] = val     return og_encoder_state_dict   def convert_predictor_keys(model_state_dict, og_predictor_state_dict, config...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `crop_size`

Occurrences: 10

Context: ..._large":         return VJEPA2Config(             crop_size=256,             frames_per_clip=64,             ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `decoder_state_dict`

Occurrences: 2

Context: ...er_state_dict = original_encoder.state_dict()     decoder_state_dict = original_predictor.state_dict()      model = VJ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `download_url_to_file`

Occurrences: 1

Context: ...n:         local_path = fn.name         torch.hub.download_url_to_file(original_ckpt, local_path)         api = HfApi() ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `emb_dim`

Occurrences: 18

Context: ...l_state_dict, og_encoder_state_dict, config):     emb_dim = config.hidden_size     for key, val in og_encod...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `encoder_state_dict`

Occurrences: 2

Context: ...f original model, remove and rename some keys     encoder_state_dict = original_encoder.state_dict()     decoder_state...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...one:         Path(pytorch_dump_folder_path).mkdir(exist_ok=True)         print(f"Saving model {model_name} t...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `frames_per_clip`

Occurrences: 5

Context: ...PA2Config(             crop_size=256,             frames_per_clip=64,             hidden_size=1024,             num...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `get_vjepa2_config`

Occurrences: 2

Context: ...}  TOKEN = os.environ.get("HF_TOKEN", None)   def get_vjepa2_config(model_name):     # size of the architecture     i...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `hf_repo`

Occurrences: 3

Context: ...mage   def upload_original_ckpts(model_name):     hf_repo = HUB_MODELS[model_name]     original_ckpt = S3_M...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...=256,             frames_per_clip=64,             hidden_size=1024,             num_attention_heads=16,        ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort numpy as np import requests import torch from huggingface_hub import HfApi from PIL import Image  from transfor...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...ictor_mask)         assert torch.allclose(outputs.last_hidden_state, original_encoder_outputs, atol=1e-3)         pre...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...  og_state_dict.update(og_predictor_sd)     model.load_state_dict(og_state_dict)      # load image     image = prep...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `local_path`

Occurrences: 3

Context: ...with tempfile.NamedTemporaryFile() as fn:         local_path = fn.name         torch.hub.download_url_to_file(...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `mask_token_keys_to_delete`

Occurrences: 3

Context: ...update predictor weights     mask_tokens = {}     mask_token_keys_to_delete = []     for key, val in og_predictor_state_dict....

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `mask_tokens`

Occurrences: 11

Context: ...or_pos_embed"]     # update predictor weights     mask_tokens = {}     mask_token_keys_to_delete = []     for k...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...16,             num_hidden_layers=24,             mlp_ratio=4,             pred_hidden_size=384,             ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `model_name`

Occurrences: 17

Context: ...ron.get("HF_TOKEN", None)   def get_vjepa2_config(model_name):     # size of the architecture     if model_nam...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 2

Context: ..."Model not supported")   def convert_encoder_keys(model_state_dict, og_encoder_state_dict, config):     emb_dim = co...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...   )         print("Uploading complete")   @torch.no_grad() def convert_and_test_vjepa2_checkpoint(model_na...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...lip=64,             hidden_size=1024,             num_attention_heads=16,             num_hidden_layers=24,            ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...,             num_attention_heads=16,             num_hidden_layers=24,             mlp_ratio=4,             pred_hid...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... import tempfile from pathlib import Path  import numpy as np import requests import torch from huggingfa...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `og_encoder_sd`

Occurrences: 2

Context: ...).eval()     state_dict = model.state_dict()      og_encoder_sd = convert_encoder_keys(state_dict, encoder_state_...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `og_encoder_state_dict`

Occurrences: 8

Context: ...ed")   def convert_encoder_keys(model_state_dict, og_encoder_state_dict, config):     emb_dim = config.hidden_size     fo...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `og_predictor_sd`

Occurrences: 2

Context: ..._keys(state_dict, encoder_state_dict, config)     og_predictor_sd = convert_predictor_keys(state_dict, decoder_stat...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `og_predictor_state_dict`

Occurrences: 12

Context: ...ct   def convert_predictor_keys(model_state_dict, og_predictor_state_dict, config):     emb_dim = config.pred_hidden_size  ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `og_state_dict`

Occurrences: 3

Context: ...keys(state_dict, decoder_state_dict, config)      og_state_dict = og_encoder_sd     og_state_dict.update(og_predi...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `original_ckpt`

Occurrences: 2

Context: ...l_name):     hf_repo = HUB_MODELS[model_name]     original_ckpt = S3_MODELS[model_name]     print(f"Uploading ori...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `original_encoder`

Occurrences: 6

Context: ...me)      # load original model from torch hub     original_encoder, original_predictor = torch.hub.load(HUB_REPO, "v...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `original_encoder_outputs`

Occurrences: 6

Context: ...", dtype=torch.float32)         # forward         original_encoder_outputs = original_encoder(pixel_values_videos.permute(0,...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `original_pixel_values`

Occurrences: 3

Context: ...values_videos     # run original preprocessor     original_pixel_values = original_preprocessor(image)     assert origina...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `original_predictor`

Occurrences: 7

Context: ...iginal model from torch hub     original_encoder, original_predictor = torch.hub.load(HUB_REPO, "vjepa2_" + model_name...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `original_predictor_outputs`

Occurrences: 4

Context: ...))]         predictor_mask = context_mask         original_predictor_outputs = original_predictor(original_encoder_outputs, co...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `original_preprocessor`

Occurrences: 2

Context: ..._encoder.eval()     original_predictor.eval()     original_preprocessor = torch.hub.load(         HUB_REPO, "vjepa2_prepr...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...load the original checkpoint")      args = parser.parse_args()     convert_and_test_vjepa2_checkpoint(args.mod...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...coder.embeddings.position_embeddings"         if "patch_embed." in key:             key = key.replace("patch_em...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `patch_embeddings`

Occurrences: 1

Context: ...= key.replace("patch_embed.", "encoder.embeddings.patch_embeddings.")         if key.startswith("norm."):           ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `path_in_repo`

Occurrences: 1

Context: ...          path_or_fileobj=local_path,             path_in_repo="original/model.pth",             repo_type="mode...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `path_or_fileobj`

Occurrences: 1

Context: ...ad_file(             repo_id=hf_repo,             path_or_fileobj=local_path,             path_in_repo="original/mo...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ....  import argparse import os import tempfile from pathlib import Path  import numpy as np import requests i...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `pixel_values_videos`

Occurrences: 16

Context: ...r_out = processor(image, return_tensors="pt")     pixel_values_videos = pr_out.pixel_values_videos     # run original p...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `pos_embed`

Occurrences: 1

Context: ...replace("attn.", "attention.")         if key == "pos_embed":             key = "encoder.embeddings.position_...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...pos_embed":             key = "encoder.embeddings.position_embeddings"         if "patch_embed." in key:             ke...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `pr_out`

Occurrences: 2

Context: ...r = VJEPA2VideoProcessor(crop_size=crop_size)     pr_out = processor(image, return_tensors="pt")     pixel...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `pred_hidden_size`

Occurrences: 5

Context: ...n_layers=24,             mlp_ratio=4,             pred_hidden_size=384,             pred_num_attention_heads=12,    ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `pred_num_attention_heads`

Occurrences: 4

Context: ...=4,             pred_hidden_size=384,             pred_num_attention_heads=12,             pred_num_hidden_layers=12,       ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `pred_num_hidden_layers`

Occurrences: 4

Context: ...         pred_num_attention_heads=12,             pred_num_hidden_layers=12,             pred_num_mask_tokens=10,         ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `pred_num_mask_tokens`

Occurrences: 4

Context: ...           pred_num_hidden_layers=12,             pred_num_mask_tokens=10,         )     elif model_name == "vit_huge": ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `predictor_blocks`

Occurrences: 2

Context: ...module.backbone.", "")         if key.startswith("predictor_blocks."):             key = key.replace("predictor_bloc...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `predictor_embed`

Occurrences: 2

Context: ...ictor.embeddings.position_embeddings"         if "predictor_embed." in key:             key = key.replace("predicto...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `predictor_embeddings`

Occurrences: 1

Context: ...replace("predictor_embed.", "predictor.embeddings.predictor_embeddings.")         if "mask_tokens." in key:             ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `predictor_mask`

Occurrences: 6

Context: ...deos.device).unsqueeze(0).repeat((B, 1))]         predictor_mask = context_mask         original_predictor_outputs...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `predictor_norm`

Occurrences: 2

Context: ...eddings.mask_tokens.")         if key.startswith("predictor_norm."):             key = key.replace("predictor_norm...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `predictor_output`

Occurrences: 2

Context: ...s, atol=1e-3)         predictor_outputs = outputs.predictor_output         assert torch.allclose(predictor_outputs.l...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `predictor_outputs`

Occurrences: 4

Context: ...ate, original_encoder_outputs, atol=1e-3)         predictor_outputs = outputs.predictor_output         assert torch.a...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `predictor_pos_embed`

Occurrences: 3

Context: ...g):     emb_dim = config.pred_hidden_size     if "predictor_pos_embed" in og_predictor_state_dict:         del og_predi...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `predictor_proj`

Occurrences: 2

Context: ...predictor.layernorm.")         if key.startswith("predictor_proj."):             key = key.replace("predictor_proj...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...k_tokens     return og_predictor_state_dict   def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ..._checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak model's weig...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 9

Context: ...ef convert_and_test_vjepa2_checkpoint(model_name, pytorch_dump_folder_path, push_to_hub=False):     """     Copy/paste/tweak...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...pi = HfApi()         api.upload_file(             repo_id=hf_repo,             path_or_fileobj=local_path, ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...   path_in_repo="original/model.pth",             repo_type="model",             token=TOKEN,         )      ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...om pathlib import Path  import numpy as np import requests import torch from huggingface_hub import HfApi fr...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...rop_size=crop_size)     pr_out = processor(image, return_tensors="pt")     pixel_values_videos = pr_out.pixel_valu...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...me} to {pytorch_dump_folder_path}")         model.save_pretrained(pytorch_dump_folder_path)         print(f"Saving ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `state_dict`

Occurrences: 7

Context: ...RCE, crop_size=config.crop_size     )      # load state_dict of original model, remove and rename some keys   ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...rgument(         "--push_to_hub",         action="store_true",         help="Whether or not to push the conver...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `target_mask`

Occurrences: 2

Context: ...l(pixel_values_videos, context_mask=context_mask, target_mask=predictor_mask)         assert torch.allclose(out...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...er the License.  import argparse import os import tempfile from pathlib import Path  import numpy as np impo...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `torch`

Occurrences: 20

Context: ...t Path  import numpy as np import requests import torch from huggingface_hub import HfApi from PIL import...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...face_hub import HfApi from PIL import Image  from transformers import VJEPA2Config, VJEPA2Model, VJEPA2VideoProc...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `transformers.models.vjepa2.modeling_vjepa2`

Occurrences: 1

Context: ...PA2Config, VJEPA2Model, VJEPA2VideoProcessor from transformers.models.vjepa2.modeling_vjepa2 import apply_masks   HUB_REPO = "https://github.c...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `upload_file`

Occurrences: 1

Context: ...pt, local_path)         api = HfApi()         api.upload_file(             repo_id=hf_repo,             path_or...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `upload_original`

Occurrences: 2

Context: ...ging Face hub.",     )     parser.add_argument("--upload_original", action="store_true", help="upload the original ...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `upload_original_ckpts`

Occurrences: 2

Context: ...=True).raw).convert("RGB")     return image   def upload_original_ckpts(model_name):     hf_repo = HUB_MODELS[model_name]...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `vit_giant`

Occurrences: 4

Context: ...vit_huge": "facebook/vjepa2-vith-fpc64-256",     "vit_giant": "facebook/vjepa2-vitg-fpc64-256",     "vit_gian...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `vit_huge`

Occurrences: 4

Context: ...it_large": "facebook/vjepa2-vitl-fpc64-256",     "vit_huge": "facebook/vjepa2-vith-fpc64-256",     "vit_gian...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `vit_large`

Occurrences: 5

Context: ...jepa2" HUB_SOURCE = "github"  HUB_MODELS = {     "vit_large": "facebook/vjepa2-vitl-fpc64-256",     "vit_huge...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...s, atol=1e-3)         # test partial mask         window_size = 256         mask = torch.arange(N, device=pixel...

[View in documentation](convert_vjepa2_to_hf.py_docs.md)

