# Keywords: convert_cvt_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/cvt/convert_cvt_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 66

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--cvt_model",...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ... import hf_hub_download  from transformers import AutoImageProcessor, CvtConfig, CvtForImageClassification   def embed...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `CvtConfig`

Occurrences: 2

Context: ...oad  from transformers import AutoImageProcessor, CvtConfig, CvtForImageClassification   def embeddings(idx):...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `CvtForImageClassification`

Occurrences: 2

Context: ...ransformers import AutoImageProcessor, CvtConfig, CvtForImageClassification   def embeddings(idx):     """     The function h...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `OrderedDict`

Occurrences: 2

Context: ...port argparse import json from collections import OrderedDict from pathlib import Path  import torch from huggi...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Path`

Occurrences: 3

Context: ...ollections import OrderedDict from pathlib import Path  import torch from huggingface_hub import hf_hub_...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model directory."     )      args = parser.parse_...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--cvt_model",         default="cvt-w24"...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... URL: https://github.com/microsoft/CvT"""  import argparse import json from collections import OrderedDict f...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention`

Occurrences: 53

Context: ...orm.bias",         )     )     return embed   def attention(idx, cnt):     """     The function helps in rena...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `attention_weights`

Occurrences: 36

Context: ...   cnt: count of blocks in each stage     """     attention_weights = []     attention_weights.append(         (     ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cls_token`

Occurrences: 6

Context: ...2.bias")     )     return attention_weights   def cls_token(idx):     """     Function helps in renaming cls_...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `collections`

Occurrences: 1

Context: ...icrosoft/CvT"""  import argparse import json from collections import OrderedDict from pathlib import Path  impo...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_proj_k`

Occurrences: 6

Context: ...ight",             f"stage{idx}.blocks.{cnt}.attn.conv_proj_k.conv.weight",         )     )     attention_weigh...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_proj_q`

Occurrences: 6

Context: ...ight",             f"stage{idx}.blocks.{cnt}.attn.conv_proj_q.conv.weight",         )     )     attention_weigh...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `conv_proj_v`

Occurrences: 6

Context: ...ight",             f"stage{idx}.blocks.{cnt}.attn.conv_proj_v.conv.weight",         )     )     attention_weigh...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_cvt_checkpoint`

Occurrences: 2

Context: ...sifier.bias", "head.bias"))     return head   def convert_cvt_checkpoint(cvt_model, image_size, cvt_file_name, pytorch_dum...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convolution_embeddings`

Occurrences: 4

Context: ...             f"cvt.encoder.stages.{idx}.embedding.convolution_embeddings.projection.weight",             f"stage{idx}.patc...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convolution_projection`

Occurrences: 18

Context: ....attention.attention.convolution_projection_query.convolution_projection.convolution.weight",             f"stage{idx}.blo...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convolution_projection_key`

Occurrences: 6

Context: ...der.stages.{idx}.layers.{cnt}.attention.attention.convolution_projection_key.convolution_projection.convolution.weight",      ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convolution_projection_query`

Occurrences: 6

Context: ...der.stages.{idx}.layers.{cnt}.attention.attention.convolution_projection_query.convolution_projection.convolution.weight",      ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convolution_projection_value`

Occurrences: 6

Context: ...der.stages.{idx}.layers.{cnt}.attention.attention.convolution_projection_value.convolution_projection.convolution.weight",      ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cvt_file_name`

Occurrences: 4

Context: ...def convert_cvt_checkpoint(cvt_model, image_size, cvt_file_name, pytorch_dump_folder):     """     Function to co...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `cvt_model`

Occurrences: 5

Context: ...s"))     return head   def convert_cvt_checkpoint(cvt_model, image_size, cvt_file_name, pytorch_dump_folder):...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...    config.num_heads = [3, 12, 16]         config.embed_dim = [192, 768, 1024]      model = CvtForImageClassi...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embeddings`

Occurrences: 2

Context: ...essor, CvtConfig, CvtForImageClassification   def embeddings(idx):     """     The function helps in renaming ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `final`

Occurrences: 3

Context: ...ken", "stage2.cls_token"))     return token   def final():     """     Function helps in renaming final c...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...(config)     image_processor = AutoImageProcessor.from_pretrained("facebook/convnext-base-224-22k-1k")     image_pr...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...rt Path  import torch from huggingface_hub import hf_hub_download  from transformers import AutoImageProcessor, Cvt...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...dDict from pathlib import Path  import torch from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `huggingface_weights`

Occurrences: 3

Context: ...tion=torch.device("cpu"), weights_only=True)      huggingface_weights = OrderedDict()     list_of_state_dict = []      ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...    model = CvtForImageClassification(config)     image_processor = AutoImageProcessor.from_pretrained("facebook/co...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...turn head   def convert_cvt_checkpoint(cvt_model, image_size, cvt_file_name, pytorch_dump_folder):     """    ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `img_labels_file`

Occurrences: 2

Context: ... checkpoint to huggingface checkpoint     """     img_labels_file = "imagenet-1k-id2label.json"     num_labels = 10...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `json`

Occurrences: 3

Context: ...thub.com/microsoft/CvT"""  import argparse import json from collections import OrderedDict from pathlib ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...         (f"cvt.encoder.stages.{idx}.layers.{cnt}.layernorm_after.weight", f"stage{idx}.blocks.{cnt}.norm2.weight")...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...         (f"cvt.encoder.stages.{idx}.layers.{cnt}.layernorm_before.weight", f"stage{idx}.blocks.{cnt}.norm1.weight")...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `list_of_state_dict`

Occurrences: 13

Context: ...rue)      huggingface_weights = OrderedDict()     list_of_state_dict = []      for idx in range(len(config.depth)):   ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...inal_weights[list_of_state_dict[i][1]]      model.load_state_dict(huggingface_weights)     model.save_pretrained(py...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...     original_weights = torch.load(cvt_file_name, map_location=torch.device("cpu"), weights_only=True)      hugg...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_batches_tracked`

Occurrences: 6

Context: ...ection_query.convolution_projection.normalization.num_batches_tracked",             f"stage{idx}.blocks.{cnt}.attn.conv...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...         config.depth = [2, 2, 20]         config.num_heads = [3, 12, 16]         config.embed_dim = [192, 76...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...img_labels_file = "imagenet-1k-id2label.json"     num_labels = 1000      repo_id = "huggingface/label-files"  ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `original_weights`

Occurrences: 2

Context: ..._processor.size["shortest_edge"] = image_size     original_weights = torch.load(cvt_file_name, map_location=torch.de...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...yTorch model directory."     )      args = parser.parse_args()     convert_cvt_checkpoint(args.cvt_model, args...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_embed`

Occurrences: 4

Context: ...ings.projection.weight",             f"stage{idx}.patch_embed.proj.weight",         )     )     embed.append(  ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ort json from collections import OrderedDict from pathlib import Path  import torch from huggingface_hub im...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `proj_k`

Occurrences: 2

Context: ...ight",             f"stage{idx}.blocks.{cnt}.attn.proj_k.weight",         )     )     attention_weights.ap...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `proj_q`

Occurrences: 2

Context: ...ight",             f"stage{idx}.blocks.{cnt}.attn.proj_q.weight",         )     )     attention_weights.ap...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `proj_v`

Occurrences: 2

Context: ...ight",             f"stage{idx}.blocks.{cnt}.attn.proj_v.weight",         )     )     attention_weights.ap...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `projection_key`

Occurrences: 2

Context: ...der.stages.{idx}.layers.{cnt}.attention.attention.projection_key.weight",             f"stage{idx}.blocks.{cnt}.at...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `projection_query`

Occurrences: 2

Context: ...der.stages.{idx}.layers.{cnt}.attention.attention.projection_query.weight",             f"stage{idx}.blocks.{cnt}.at...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `projection_value`

Occurrences: 2

Context: ...der.stages.{idx}.layers.{cnt}.attention.attention.projection_value.weight",             f"stage{idx}.blocks.{cnt}.at...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder`

Occurrences: 3

Context: ..._checkpoint(cvt_model, image_size, cvt_file_name, pytorch_dump_folder):     """     Function to convert the microsoft c...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 2

Context: ... Size",     )     parser.add_argument(         "--pytorch_dump_folder_path", default=None, type=str, help="Path to the outpu...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...d(repo_id, img_labels_file, repo_type="dataset")).read_text())     id2label = {int(k): v for k, v in id2label...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...enet-1k-id2label.json"     num_labels = 1000      repo_id = "huggingface/label-files"     id2label = json.l...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...ds(Path(hf_hub_download(repo_id, img_labels_file, repo_type="dataset")).read_text())     id2label = {int(k): ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `running_mean`

Occurrences: 6

Context: ...ection_query.convolution_projection.normalization.running_mean",             f"stage{idx}.blocks.{cnt}.attn.conv...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `running_var`

Occurrences: 6

Context: ...ection_query.convolution_projection.normalization.running_var",             f"stage{idx}.blocks.{cnt}.attn.conv...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...el.load_state_dict(huggingface_weights)     model.save_pretrained(pytorch_dump_folder)     image_processor.save_pre...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...vnext-base-224-22k-1k")     image_processor.size["shortest_edge"] = image_size     original_weights = torch.load(...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `torch`

Occurrences: 3

Context: ...port OrderedDict from pathlib import Path  import torch from huggingface_hub import hf_hub_download  from...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...from huggingface_hub import hf_hub_download  from transformers import AutoImageProcessor, CvtConfig, CvtForImage...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...(cvt_file_name, map_location=torch.device("cpu"), weights_only=True)      huggingface_weights = OrderedDict()   ...

[View in documentation](convert_cvt_original_pytorch_checkpoint_to_pytorch.py_docs.md)

