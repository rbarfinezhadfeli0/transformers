# Keywords: convert_align_tf_to_hf.py

**File**: `src/transformers/models/align/convert_align_tf_to_hf.py`
**Keywords extracted**: 115

---

## Keyword Index

### `AlignConfig`

Occurrences: 2

Context: ... import Tokenizer  from transformers import (     AlignConfig,     AlignModel,     AlignProcessor,     BertConf...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `AlignModel`

Occurrences: 2

Context: ...  from transformers import (     AlignConfig,     AlignModel,     AlignProcessor,     BertConfig,     BertToke...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `AlignProcessor`

Occurrences: 2

Context: ...ers import (     AlignConfig,     AlignModel,     AlignProcessor,     BertConfig,     BertTokenizer,     Efficient...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `BertConfig`

Occurrences: 2

Context: ...gnConfig,     AlignModel,     AlignProcessor,     BertConfig,     BertTokenizer,     EfficientNetConfig,     E...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...ignModel,     AlignProcessor,     BertConfig,     BertTokenizer,     EfficientNetConfig,     EfficientNetImagePro...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `EfficientNet`

Occurrences: 1

Context: ...ght) def rename_keys(original_param_names):     # EfficientNet image encoder     block_names = [v.split("_")[0]....

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `EfficientNetConfig`

Occurrences: 2

Context: ...Processor,     BertConfig,     BertTokenizer,     EfficientNetConfig,     EfficientNetImageProcessor, ) from transform...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `EfficientNetImageProcessor`

Occurrences: 3

Context: ...g,     BertTokenizer,     EfficientNetConfig,     EfficientNetImageProcessor, ) from transformers.utils import logging   loggi...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `Image`

Occurrences: 4

Context: ...ort tensorflow as tf import torch from PIL import Image from tokenizer import Tokenizer  from transformer...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...     f"{old}/encoder/layer_._{i}/attention/output/LayerNorm/gamma:0",                 f"{new}.encoder.layer.{...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...       type=str,         help="Path to the output PyTorch model directory.",     )     parser.add_argument(...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `Tokenizer`

Occurrences: 2

Context: ...torch from PIL import Image from tokenizer import Tokenizer  from transformers import (     AlignConfig,     ...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...res, hf_image_features, atol=1e-3):         raise ValueError("The predicted image features are not the same.")...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--checkpoint_path",         default="./...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `align`

Occurrences: 4

Context: ...repository."""  import argparse import os  import align import numpy as np import requests import tensorf...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ckpoints from the original repository."""  import argparse import os  import align import numpy as np import...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `block_name_mapping`

Occurrences: 2

Context: ...lock_names)     num_blocks = len(block_names)     block_name_mapping = {b: str(i) for b, i in zip(block_names, range(n...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `block_names`

Occurrences: 8

Context: ...aram_names):     # EfficientNet image encoder     block_names = [v.split("_")[0].split("block")[1] for v in ori...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...=prepare_img(), return_tensors="tf", data_format="channels_last")["pixel_values"]     text = tok(tf.constant(["A ...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...)   @torch.no_grad() def convert_align_checkpoint(checkpoint_path, pytorch_dump_folder_path, save_model, push_to_hu...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `convert_align_checkpoint`

Occurrences: 2

Context: ...f_key].copy_(new_hf_value)   @torch.no_grad() def convert_align_checkpoint(checkpoint_path, pytorch_dump_folder_path, save_m...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `crop_to_bounding_box`

Occurrences: 1

Context: ...ge.resize(image, (346, 346))     image = tf.image.crop_to_bounding_box(image, (346 - 289) // 2, (346 - 289) // 2, 289, 2...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `data_format`

Occurrences: 1

Context: ...cessor(images=prepare_img(), return_tensors="tf", data_format="channels_last")["pixel_values"]     text = tok(t...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `depthwise_conv`

Occurrences: 6

Context: ...conv/depthwise_kernel:0", f"encoder.blocks.{hf_b}.depthwise_conv.depthwise_conv.weight")         )         rename_...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `depthwise_kernel`

Occurrences: 2

Context: ...ename_keys.append(             (f"block{b}_dwconv/depthwise_kernel:0", f"encoder.blocks.{hf_b}.depthwise_conv.depthw...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `depthwise_norm`

Occurrences: 4

Context: .../gamma:0", f"encoder.blocks.{hf_b}.depthwise_conv.depthwise_norm.weight"))         rename_keys.append((f"block{b}_...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `depthwise_padding`

Occurrences: 1

Context: ... = {"LABEL_0": 0, "LABEL_1": 1}     vision_config.depthwise_padding = []      text_config = BertConfig()     config =...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `do_center_crop`

Occurrences: 2

Context: ...e_processor = EfficientNetImageProcessor(         do_center_crop=True,         rescale_factor=1 / 127.5,         r...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...r=1 / 127.5,         rescale_offset=True,         do_normalize=False,         include_top=False,         resampl...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...geProcessor(         do_center_crop=True,         do_rescale=False,         do_normalize=False,         includ...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `expand_bn`

Occurrences: 4

Context: ...nd_bn/gamma:0", f"encoder.blocks.{hf_b}.expansion.expand_bn.weight"))         rename_keys.append((f"block{b}_...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `expand_conv`

Occurrences: 1

Context: ...conv/kernel:0", f"encoder.blocks.{hf_b}.expansion.expand_conv.weight"))         rename_keys.append((f"block{b}_...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `from_numpy`

Occurrences: 6

Context: ..."kernel" in key:             new_hf_value = torch.from_numpy(value).permute(3, 2, 0, 1)         elif "embeddin...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ..._config():     vision_config = EfficientNetConfig.from_pretrained("google/efficientnet-b7")     vision_config.image...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `get_align_config`

Occurrences: 2

Context: ...346 - 289) // 2, 289, 289)     return image   def get_align_config():     vision_config = EfficientNetConfig.from_pr...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def preprocess(image):     image = tf...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `get_processor`

Occurrences: 2

Context: ...ts.get(url, stream=True).raw)     return im   def get_processor():     image_processor = EfficientNetImageProcess...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `get_vocab_size`

Occurrences: 1

Context: ...ficientnet-b7", "bert-base", 640, seq_length, tok.get_vocab_size())     original_model.compile()     original_mode...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `hf_b`

Occurrences: 20

Context: ...running_var"))      for b in block_names:         hf_b = block_name_mapping[b]         rename_keys.appen...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `hf_image_features`

Occurrences: 2

Context: ...grad():         outputs = hf_model(**inputs)      hf_image_features = outputs.image_embeds.detach().numpy()     hf_te...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `hf_key`

Occurrences: 2

Context: ...not in key_mapping:             continue          hf_key = key_mapping[key]         if "_conv" in key and ...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `hf_model`

Occurrences: 7

Context: ...ingFace model     config = get_align_config()     hf_model = AlignModel(config).eval()     hf_params = hf_mo...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `hf_params`

Occurrences: 5

Context: ...em[1]     return key_mapping   def replace_params(hf_params, tf_params, key_mapping):     list(hf_params.keys...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `hf_text_features`

Occurrences: 2

Context: ...tures = outputs.image_embeds.detach().numpy()     hf_text_features = outputs.text_embeds.detach().numpy()      # Ori...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ... vision_config.image_size = 289     vision_config.hidden_dim = 640     vision_config.id2label = {"0": "LABEL_0...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `image_embeds`

Occurrences: 1

Context: ..._model(**inputs)      hf_image_features = outputs.image_embeds.detach().numpy()     hf_text_features = outputs.t...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `image_encoder`

Occurrences: 1

Context: ...of a cat"]))      image_features = original_model.image_encoder(image, training=False)     text_features = origin...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...t = tok(tf.constant(["A picture of a cat"]))      image_features = original_model.image_encoder(image, training=Fa...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...ue).raw)     return im   def get_processor():     image_processor = EfficientNetImageProcessor(         do_center_c...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...ained("google/efficientnet-b7")     vision_config.image_size = 289     vision_config.hidden_dim = 640     visi...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `include_top`

Occurrences: 2

Context: ..._offset=True,         do_normalize=False,         include_top=False,         resample=Image.BILINEAR,     )    ...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `key_mapping`

Occurrences: 9

Context: ...rojection.project_bn.running_var")         )      key_mapping = {}     for item in rename_keys:         if item...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `load_weights`

Occurrences: 1

Context: ...)     original_model.compile()     original_model.load_weights(checkpoint_path)      tf_params = original_model....

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ...tImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...repare_img(), text="A picture of a cat", padding="max_length", max_length=64, return_tensors="pt"     )      #...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...ed("google-bert/bert-base-uncased")     tokenizer.model_max_length = 64     processor = AlignProcessor(image_process...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `moving_mean`

Occurrences: 4

Context: ...atchnorm.bias"))     rename_keys.append(("stem_bn/moving_mean:0", "embeddings.batchnorm.running_mean"))     ren...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `moving_variance`

Occurrences: 4

Context: ....running_mean"))     rename_keys.append(("stem_bn/moving_variance:0", "embeddings.batchnorm.running_var"))      for...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `new_hf_value`

Occurrences: 8

Context: ...f "_conv" in key and "kernel" in key:             new_hf_value = torch.from_numpy(value).permute(3, 2, 0, 1)    ...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...   hf_params[hf_key].copy_(new_hf_value)   @torch.no_grad() def convert_align_checkpoint(checkpoint_path, p...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `non_trainable_variables`

Occurrences: 1

Context: ...ariables     tf_non_train_params = original_model.non_trainable_variables     tf_params = {param.name: param.numpy() for pa...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...names))     block_names = sorted(block_names)     num_blocks = len(block_names)     block_name_mapping = {b: s...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `numpy`

Occurrences: 5

Context: ..."  import argparse import os  import align import numpy as np import requests import tensorflow as tf imp...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `original_model`

Occurrences: 8

Context: ...q_length = 64     tok = Tokenizer(seq_length)     original_model = align.Align("efficientnet-b7", "bert-base", 640...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `original_param_names`

Occurrences: 4

Context: ... the left, our name on the right) def rename_keys(original_param_names):     # EfficientNet image encoder     block_name...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...d image processor to the hub")      args = parser.parse_args()     convert_align_checkpoint(args.checkpoint_pa...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...eturn_tensors="tf", data_format="channels_last")["pixel_values"]     text = tok(tf.constant(["A picture of a cat...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ...  rename_keys.append(         (f"{old}/embeddings/position_embeddings/embeddings:0", f"{new}.embeddings.position_embedd...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `prepare_img`

Occurrences: 3

Context: ...l verify our results on an image of cute cats def prepare_img():     url = "http://images.cocodataset.org/val20...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...nfo() logger = logging.get_logger(__name__)   def preprocess(image):     image = tf.image.resize(image, (346, ...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `project_bn`

Occurrences: 4

Context: ...t_bn/gamma:0", f"encoder.blocks.{hf_b}.projection.project_bn.weight"))         rename_keys.append((f"block{b}_...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `project_conv`

Occurrences: 1

Context: ...onv/kernel:0", f"encoder.blocks.{hf_b}.projection.project_conv.weight")         )         rename_keys.append((f"...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `projection_dim`

Occurrences: 1

Context: ..._config=text_config, vision_config=vision_config, projection_dim=640)     return config   # We will verify our res...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...point_path, pytorch_dump_folder_path, save_model, push_to_hub):     """     Copy/paste/tweak model's weights to...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 7

Context: ...d() def convert_align_checkpoint(checkpoint_path, pytorch_dump_folder_path, save_model, push_to_hub):     """     Copy/paste...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 57

Context: ...inal name on the left, our name on the right) def rename_keys(original_param_names):     # EfficientNet image e...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `replace_params`

Occurrences: 2

Context: ...g[item[0]] = item[1]     return key_mapping   def replace_params(hf_params, tf_params, key_mapping):     list(hf_p...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ...import os  import align import numpy as np import requests import tensorflow as tf import torch from PIL imp...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...geProcessor(         do_center_crop=True,         rescale_factor=1 / 127.5,         rescale_offset=True,         d...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `rescale_offset`

Occurrences: 1

Context: ...p=True,         rescale_factor=1 / 127.5,         rescale_offset=True,         do_normalize=False,         include...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...e of a cat", padding="max_length", max_length=64, return_tensors="pt"     )      # HF model inference     hf_model...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `running_mean`

Occurrences: 4

Context: ...d(("stem_bn/moving_mean:0", "embeddings.batchnorm.running_mean"))     rename_keys.append(("stem_bn/moving_varian...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `running_var`

Occurrences: 4

Context: ...stem_bn/moving_variance:0", "embeddings.batchnorm.running_var"))      for b in block_names:         hf_b = bloc...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `save_model`

Occurrences: 4

Context: ...kpoint(checkpoint_path, pytorch_dump_folder_path, save_model, push_to_hub):     """     Copy/paste/tweak model...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...verted model and image processor         hf_model.save_pretrained(pytorch_dump_folder_path)         processor.save_...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ... structure.     """     # Load original model     seq_length = 64     tok = Tokenizer(seq_length)     original...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def pre...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `squeeze_excite`

Occurrences: 4

Context: ...k{b}_se_reduce/kernel:0", f"encoder.blocks.{hf_b}.squeeze_excite.reduce.weight"))         rename_keys.append((f"bl...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...lignModel(config).eval()     hf_params = hf_model.state_dict()      # Create src-to-dst parameter name mapping...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `stem_bn`

Occurrences: 4

Context: ...gs.convolution.weight"))     rename_keys.append(("stem_bn/gamma:0", "embeddings.batchnorm.weight"))     ren...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `stem_conv`

Occurrences: 1

Context: ...)}      rename_keys = []     rename_keys.append(("stem_conv/kernel:0", "embeddings.convolution.weight"))     ...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...)     parser.add_argument("--save_model", action="store_true", help="Save model to local")     parser.add_argu...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `tensorflow`

Occurrences: 1

Context: ...t align import numpy as np import requests import tensorflow as tf import torch from PIL import Image from tok...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `text_config`

Occurrences: 3

Context: ... 1}     vision_config.depthwise_padding = []      text_config = BertConfig()     config = AlignConfig(text_conf...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `text_embeds`

Occurrences: 1

Context: ...s.detach().numpy()     hf_text_features = outputs.text_embeds.detach().numpy()      # Original model inference ...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `text_encoder`

Occurrences: 1

Context: ...raining=False)     text_features = original_model.text_encoder(text, training=False)      image_features = tf.nn...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...al_model.image_encoder(image, training=False)     text_features = original_model.text_encoder(text, training=Fals...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...ys = []     old = "tf_bert_model/bert"     new = "text_model"     for i in range(12):         rename_keys.appe...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `text_projection`

Occurrences: 3

Context: ...ias"))     rename_keys.append(("dense/kernel:0", "text_projection.weight"))     rename_keys.append(("dense/bias:0",...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `tf_bert_model`

Occurrences: 1

Context: ...BERT text encoder     rename_keys = []     old = "tf_bert_model/bert"     new = "text_model"     for i in range(1...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `tf_image_processor`

Occurrences: 2

Context: ...nference     original_model.trainable = False     tf_image_processor = EfficientNetImageProcessor(         do_center_c...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `tf_non_train_params`

Occurrences: 2

Context: ...f_params = original_model.trainable_variables     tf_non_train_params = original_model.non_trainable_variables     tf_p...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `tf_param_names`

Occurrences: 2

Context: ...        tf_params[param.name] = param.numpy()     tf_param_names = list(tf_params.keys())      # Load HuggingFace ...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `tf_params`

Occurrences: 8

Context: ...eturn key_mapping   def replace_params(hf_params, tf_params, key_mapping):     list(hf_params.keys())      fo...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `token_type_embeddings`

Occurrences: 2

Context: ...  rename_keys.append(         (f"{old}/embeddings/token_type_embeddings/embeddings:0", f"{new}.embeddings.token_type_embe...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `tokenizer`

Occurrences: 5

Context: ...low as tf import torch from PIL import Image from tokenizer import Tokenizer  from transformers import (     ...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `torch`

Occurrences: 9

Context: ...np import requests import tensorflow as tf import torch from PIL import Image from tokenizer import Token...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `trainable_variables`

Occurrences: 1

Context: ...(checkpoint_path)      tf_params = original_model.trainable_variables     tf_non_train_params = original_model.non_trai...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport Image from tokenizer import Tokenizer  from transformers import (     AlignConfig,     AlignModel,     Ali...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...NetConfig,     EfficientNetImageProcessor, ) from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `vision_config`

Occurrences: 8

Context: ...9)     return image   def get_align_config():     vision_config = EfficientNetConfig.from_pretrained("google/effi...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ..._param_names:             key_mapping[item[0]] = "vision_model." + item[1]      # BERT text encoder     rename_k...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

### `word_embeddings`

Occurrences: 2

Context: ...    )      rename_keys.append((f"{old}/embeddings/word_embeddings/weight:0", f"{new}.embeddings.word_embeddings.wei...

[View in documentation](convert_align_tf_to_hf.py_docs.md)

