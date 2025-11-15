# Keywords: convert_flava_original_pytorch_to_hf.py

**File**: `src/transformers/models/flava/convert_flava_original_pytorch_to_hf.py`
**Keywords extracted**: 56

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `FlavaConfig`

Occurrences: 3

Context: ...import os  import torch  from transformers import FlavaConfig, FlavaForPreTraining from transformers.models.fla...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `FlavaForPreTraining`

Occurrences: 2

Context: ...port torch  from transformers import FlavaConfig, FlavaForPreTraining from transformers.models.flava.convert_dalle_to_f...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2022 Meta Platforms authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--checkpoint_pa...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--pytorch_dump_folder_path", default=None, type=...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import os  import torch  from transformers import...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 6

Context: ...e   @torch.no_grad() def convert_flava_checkpoint(checkpoint_path, codebook_path, pytorch_dump_folder_path, config_...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `clip_head`

Occurrences: 1

Context: ...ead.pooler")         key = key.replace("heads.cmd.clip_head.logit_scale", "flava.logit_scale")         key = ...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `cls_token`

Occurrences: 2

Context: ...     key = key.replace("mm_encoder.module.encoder.cls_token", "flava.multimodal_model.cls_token")         key...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `codebook_path`

Occurrences: 4

Context: ...d() def convert_flava_checkpoint(checkpoint_path, codebook_path, pytorch_dump_folder_path, config_path=None):    ...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `codebook_state_dict`

Occurrences: 5

Context: ...ict.items())   def upgrade_state_dict(state_dict, codebook_state_dict):     upgrade = {}      for key, value in state_d...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `config_path`

Occurrences: 5

Context: ...nt_path, codebook_path, pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak model's weigh...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `convert_dalle_checkpoint`

Occurrences: 2

Context: ...dels.flava.convert_dalle_to_flava_codebook import convert_dalle_checkpoint   def count_parameters(state_dict):     # encoder...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `convert_dalle_to_flava_codebook`

Occurrences: 1

Context: ...lavaForPreTraining from transformers.models.flava.convert_dalle_to_flava_codebook import convert_dalle_checkpoint   def count_param...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `convert_flava_checkpoint`

Occurrences: 2

Context: ... value      return upgrade   @torch.no_grad() def convert_flava_checkpoint(checkpoint_path, codebook_path, pytorch_dump_fold...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `count_parameters`

Occurrences: 4

Context: ...va_codebook import convert_dalle_checkpoint   def count_parameters(state_dict):     # encoder.embeddings are double ...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `fairseq_mlm`

Occurrences: 1

Context: ...va.logit_scale")         key = key.replace("heads.fairseq_mlm.cls.predictions", "mlm_head")         key = key.r...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ig_path is not None:         config = FlavaConfig.from_pretrained(config_path)     else:         config = FlavaConf...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `hf_count`

Occurrences: 2

Context: ...ct)     hf_state_dict = hf_model.state_dict()     hf_count = count_parameters(hf_state_dict)     state_dict_...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `hf_model`

Occurrences: 4

Context: ...th)     else:         config = FlavaConfig()      hf_model = FlavaForPreTraining(config).eval()      codeboo...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `hf_state_dict`

Occurrences: 4

Context: ...rom_url(checkpoint_path, map_location="cpu")      hf_state_dict = upgrade_state_dict(state_dict, codebook_state_d...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `image_codebook`

Occurrences: 1

Context: ...in codebook_state_dict.items():         upgrade[f"image_codebook.{key}"] = value      return upgrade   @torch.no_g...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `image_encoder`

Occurrences: 2

Context: ...:         if "text_encoder.embeddings" in key or "image_encoder.embeddings" in key:             continue         ...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `image_model`

Occurrences: 1

Context: ... key = key.replace("image_encoder.module", "flava.image_model")         key = key.replace("text_encoder.module"...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `image_projection`

Occurrences: 2

Context: ...lava.text_projection")         key = key.replace("image_projection", "flava.image_projection")          upgrade[key]...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `image_to_mm_projection`

Occurrences: 1

Context: ...  key = key.replace("mm_image_projection", "flava.image_to_mm_projection")         key = key.replace("image_encoder.module...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `itm_head`

Occurrences: 4

Context: ..._text_head")         key = key.replace("heads.cmd.itm_head.cls", "itm_head")         key = key.replace("head...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ict(state_dict, codebook_state_dict)     hf_model.load_state_dict(hf_state_dict)     hf_state_dict = hf_model.state...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `load_state_dict_from_url`

Occurrences: 1

Context: ...ly=True)     else:         state_dict = torch.hub.load_state_dict_from_url(checkpoint_path, map_location="cpu")      hf_stat...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `logit_scale`

Occurrences: 2

Context: ...")         key = key.replace("heads.cmd.clip_head.logit_scale", "flava.logit_scale")         key = key.replace(...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `map_location`

Occurrences: 2

Context: ...         state_dict = torch.load(checkpoint_path, map_location="cpu", weights_only=True)     else:         state...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `mim_head`

Occurrences: 3

Context: ...   continue          key = key.replace("heads.cmd.mim_head.cls.predictions", "mmm_image_head")         key =...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `mlm_head`

Occurrences: 2

Context: ...image_head")         key = key.replace("heads.cmd.mlm_head.cls.predictions", "mmm_text_head")         key = ...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `mm_encoder`

Occurrences: 2

Context: ...", "flava.text_model")         key = key.replace("mm_encoder.module.encoder.cls_token", "flava.multimodal_mode...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `mm_image_projection`

Occurrences: 1

Context: ...ext_to_mm_projection")         key = key.replace("mm_image_projection", "flava.image_to_mm_projection")         key = k...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `mm_text_projection`

Occurrences: 1

Context: ...dictions", "mim_head")         key = key.replace("mm_text_projection", "flava.text_to_mm_projection")         key = ke...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `mmm_image_head`

Occurrences: 1

Context: ...ey.replace("heads.cmd.mim_head.cls.predictions", "mmm_image_head")         key = key.replace("heads.cmd.mlm_head.c...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `mmm_text_head`

Occurrences: 1

Context: ...ey.replace("heads.cmd.mlm_head.cls.predictions", "mmm_text_head")         key = key.replace("heads.cmd.itm_head.c...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `multimodal_model`

Occurrences: 2

Context: ...ace("mm_encoder.module.encoder.cls_token", "flava.multimodal_model.cls_token")         key = key.replace("mm_encoder...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...book.{key}"] = value      return upgrade   @torch.no_grad() def convert_flava_checkpoint(checkpoint_path, c...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nfig.json of model to convert")     args = parser.parse_args()      convert_flava_checkpoint(args.checkpoint_p...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ..._flava_checkpoint(checkpoint_path, codebook_path, pytorch_dump_folder_path, config_path=None):     """     Copy/paste/tweak ...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `save_checkpoint`

Occurrences: 1

Context: ...t = convert_dalle_checkpoint(codebook_path, None, save_checkpoint=False)      if os.path.exists(checkpoint_path):  ...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...count, state_dict_count, atol=1e-3)      hf_model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `state_dict`

Occurrences: 9

Context: ...t convert_dalle_checkpoint   def count_parameters(state_dict):     # encoder.embeddings are double copied in o...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `state_dict_count`

Occurrences: 2

Context: ...   hf_count = count_parameters(hf_state_dict)     state_dict_count = count_parameters(state_dict) + count_parameters...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `text_encoder`

Occurrences: 2

Context: ...for key, value in state_dict.items():         if "text_encoder.embeddings" in key or "image_encoder.embeddings" ...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...  key = key.replace("text_encoder.module", "flava.text_model")         key = key.replace("mm_encoder.module.en...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `text_projection`

Occurrences: 2

Context: ...ava.multimodal_model")         key = key.replace("text_projection", "flava.text_projection")         key = key.repl...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `text_to_mm_projection`

Occurrences: 1

Context: ...   key = key.replace("mm_text_projection", "flava.text_to_mm_projection")         key = key.replace("mm_image_projection"...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `torch`

Occurrences: 5

Context: ...r the License.  import argparse import os  import torch  from transformers import FlavaConfig, FlavaForPr...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...e.  import argparse import os  import torch  from transformers import FlavaConfig, FlavaForPreTraining from tran...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `transformers.models.flava.convert_dalle_to_flava_codebook`

Occurrences: 1

Context: ...mers import FlavaConfig, FlavaForPreTraining from transformers.models.flava.convert_dalle_to_flava_codebook import convert_dalle_checkpoint   def count_param...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `upgrade_state_dict`

Occurrences: 2

Context: ...lse 0 for key, param in state_dict.items())   def upgrade_state_dict(state_dict, codebook_state_dict):     upgrade = {...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...= torch.load(checkpoint_path, map_location="cpu", weights_only=True)     else:         state_dict = torch.hub.lo...

[View in documentation](convert_flava_original_pytorch_to_hf.py_docs.md)

