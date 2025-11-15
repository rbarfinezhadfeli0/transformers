# Keywords: convert_perceiver_haiku_to_pytorch.py

**File**: `src/transformers/models/perceiver/convert_perceiver_haiku_to_pytorch.py`
**Keywords extracted**: 126

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `FlatMapping`

Occurrences: 1

Context: ...to allow it."         )      # load parameters as FlatMapping data structure     with open(pickle_file, "rb") a...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `HuggingFace`

Occurrences: 4

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `Image`

Occurrences: 2

Context: ...ngface_hub import hf_hub_download from PIL import Image  from transformers import (     PerceiverConfig, ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `NielsRogge`

Occurrences: 1

Context: ...izer = PerceiverTokenizer.from_pretrained("/Users/NielsRogge/Documents/Perceiver/Tokenizer files")         tex...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `Path`

Occurrences: 4

Context: ... json import os import pickle from pathlib import Path  import haiku as hk import numpy as np import req...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `PerceiverConfig`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     PerceiverConfig,     PerceiverForImageClassificationConvProcessin...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `PerceiverForImageClassificationConvProcessing`

Occurrences: 2

Context: ...om transformers import (     PerceiverConfig,     PerceiverForImageClassificationConvProcessing,     PerceiverForImageClassificationFourier,     ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `PerceiverForImageClassificationFourier`

Occurrences: 2

Context: ...erceiverForImageClassificationConvProcessing,     PerceiverForImageClassificationFourier,     PerceiverForImageClassificationLearned,     ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `PerceiverForImageClassificationLearned`

Occurrences: 2

Context: ...,     PerceiverForImageClassificationFourier,     PerceiverForImageClassificationLearned,     PerceiverForMaskedLM,     PerceiverForMultim...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `PerceiverForMultimodalAutoencoding`

Occurrences: 2

Context: ...ssificationLearned,     PerceiverForMaskedLM,     PerceiverForMultimodalAutoencoding,     PerceiverForOpticalFlow,     PerceiverImageP...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `PerceiverForOpticalFlow`

Occurrences: 2

Context: ...edLM,     PerceiverForMultimodalAutoencoding,     PerceiverForOpticalFlow,     PerceiverImageProcessor,     PerceiverTokeni...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `PerceiverImageProcessor`

Occurrences: 2

Context: ...dalAutoencoding,     PerceiverForOpticalFlow,     PerceiverImageProcessor,     PerceiverTokenizer, ) from transformers.util...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `PerceiverTokenizer`

Occurrences: 2

Context: ...rForOpticalFlow,     PerceiverImageProcessor,     PerceiverTokenizer, ) from transformers.utils import logging  from ....

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...  required=True,         help="Path to the output PyTorch model directory, provided as a string.",     )   ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...get("TRUST_REMOTE_CODE", "False")):         raise ValueError(             "This part uses `pickle.load` which ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--pickle_file",         type=str,      ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...oints originally implemented in Haiku."""  import argparse import json import os import pickle from pathlib ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ... encoding.input_ids         input_mask = encoding.attention_mask     elif architecture in ["image_classification",...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `audio_chunk_size`

Occurrences: 3

Context: ...size = np.prod((16, 224, 224)) // nchunks         audio_chunk_size = audio.shape[1] // config.samples_per_patch // n...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `audio_mask_token`

Occurrences: 1

Context: ...     name = name.replace("multimodal_preprocessor/audio_mask_token/pos_embs", "input_preprocessor.mask.audio")      ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `audio_padding`

Occurrences: 2

Context: ...     name = name.replace("multimodal_preprocessor/audio_padding/pos_embs", "input_preprocessor.padding.audio")   ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `audio_postprocessor`

Occurrences: 2

Context: ...er.weight"         )         name = name.replace("audio_postprocessor/linear/b", "output_postprocessor.modalities.audio...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `basic_decoder`

Occurrences: 15

Context: ...= name.replace(             "multimodal_decoder/~/basic_decoder/cross_attention/", "decoder.decoder.decoding_cros...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `chunk_idx`

Occurrences: 5

Context: ...nchunks         # process the first chunk         chunk_idx = 0         subsampling = {             "image": ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `classification_conv`

Occurrences: 1

Context: ..._classification_conv",     ]:         # the image classification_conv checkpoint also has batchnorm states (running_mea...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `classification_decoder`

Occurrences: 6

Context: ...            name = name.replace(                 "classification_decoder/~/basic_decoder/~/trainable_position_encoding/pos...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `classification_postprocessor`

Occurrences: 2

Context: ...      )         name = name.replace(             "classification_postprocessor/linear/b", "output_postprocessor.modalities.label...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `conv_after_patches`

Occurrences: 2

Context: ...eprocessor/patches_linear/b", "input_preprocessor.conv_after_patches.bias")         name = name.replace("image_preproc...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `convert_perceiver_checkpoint`

Occurrences: 2

Context: ... = torch.from_numpy(param)   @torch.no_grad() def convert_perceiver_checkpoint(pickle_file, pytorch_dump_folder_path, architectu...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `cross_attention`

Occurrences: 8

Context: ...(             "multimodal_decoder/~/basic_decoder/cross_attention/", "decoder.decoder.decoding_cross_attention."   ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `d_latents`

Occurrences: 3

Context: ...:         config.num_latents = 512         config.d_latents = 1024         config.d_model = 512         confi...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...12         config.d_latents = 1024         config.d_model = 512         config.num_blocks = 8         confi...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `data_structures`

Occurrences: 2

Context: ...te_dict = {}     for scope_name, parameters in hk.data_structures.to_mutable_dict(params).items():         for para...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `decoder_query`

Occurrences: 3

Context: ...         name = name.replace("multimodal_decoder/~decoder_query/audio_padding/pos_embs", "decoder.padding.audio")...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `decoding_cross_attention`

Occurrences: 4

Context: ...basic_decoder/cross_attention/", "decoder.decoder.decoding_cross_attention."         )         name = name.replace("multimod...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `embedding_decoder`

Occurrences: 1

Context: ...           param = np.squeeze(param)          if "embedding_decoder" not in name:             state_dict["perceiver."...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...ve files     Path(pytorch_dump_folder_path).mkdir(exist_ok=True)     print(f"Saving model to {pytorch_dump_f...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `expected_list`

Occurrences: 2

Context: ... logits[0, 51:60].argmax(dim=-1).tolist()         expected_list = [38, 115, 111, 121, 121, 111, 116, 109, 52]    ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `expected_slice`

Occurrences: 2

Context: ..., v.shape)      if architecture == "MLM":         expected_slice = torch.tensor(             [[-11.8336, -11.6850,...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `final_layer`

Occurrences: 6

Context: ...coder/~/basic_decoder/output/b", "decoder.decoder.final_layer.bias")         name = name.replace("multimodal_de...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `flow_decoder`

Occurrences: 3

Context: ...w model         name = name.replace(             "flow_decoder/~/basic_decoder/cross_attention/", "decoder.decod...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...          state_dict["perceiver." + name] = torch.from_numpy(param)         else:             state_dict[name]...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ... == "MLM":         tokenizer = PerceiverTokenizer.from_pretrained("/Users/NielsRogge/Documents/Perceiver/Tokenizer ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...l   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def prepare_img():     # We will veri...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `haiku`

Occurrences: 1

Context: ...os import pickle from pathlib import Path  import haiku as hk import numpy as np import requests import t...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `hf_hub_download`

Occurrences: 3

Context: ...requests import torch from huggingface_hub import hf_hub_download from PIL import Image  from transformers import (...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ort numpy as np import requests import torch from huggingface_hub import hf_hub_download from PIL import Image  fro...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `image_chunk_size`

Occurrences: 3

Context: ...andn((1, 30720, 1))         nchunks = 128         image_chunk_size = np.prod((16, 224, 224)) // nchunks         audi...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `image_classification`

Occurrences: 6

Context: ...(checkpoint, dict) and architecture in [         "image_classification",         "image_classification_fourier",        ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `image_classification_conv`

Occurrences: 4

Context: ...         "image_classification_fourier",         "image_classification_conv",     ]:         # the image classification_conv ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `image_classification_fourier`

Occurrences: 6

Context: ...ure in [         "image_classification",         "image_classification_fourier",         "image_classification_conv",     ]:    ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `image_mask_token`

Occurrences: 1

Context: ...     name = name.replace("multimodal_preprocessor/image_mask_token/pos_embs", "input_preprocessor.mask.image")      ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `image_padding`

Occurrences: 2

Context: ...     name = name.replace("multimodal_preprocessor/image_padding/pos_embs", "input_preprocessor.padding.image")   ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `image_preprocessor`

Occurrences: 12

Context: ...position embeddings)         name = name.replace("image_preprocessor/~/conv2_d/w", "input_preprocessor.convnet_1x1.wei...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...n_fourier", "image_classification_conv"]:         image_processor = PerceiverImageProcessor()         image = prepa...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...ure == "image_classification":             config.image_size = 224             model = PerceiverForImageClassi...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...asked chunk starts with a space.         encoding.input_ids[0, 51:60] = tokenizer.mask_token_id         input...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `input_mask`

Occurrences: 4

Context: ...e_dict(state_dict)      # prepare dummy input     input_mask = None     if architecture == "MLM":         toke...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `input_preprocessor`

Occurrences: 20

Context: ...         name = name.replace("embed/embeddings", "input_preprocessor.embeddings.weight")         if name.startswith("t...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `json`

Occurrences: 5

Context: ... implemented in Haiku."""  import argparse import json import os import pickle from pathlib import Path ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `label_mask_token`

Occurrences: 1

Context: ...     name = name.replace("multimodal_preprocessor/label_mask_token/pos_embs", "input_preprocessor.mask.label")      ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `label_padding`

Occurrences: 2

Context: ...     name = name.replace("multimodal_preprocessor/label_padding/pos_embs", "input_preprocessor.padding.label")   ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...norm2")         if "cross_attention" in name and "layer_norm" in name:             name = name.replace("layer_...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...")     model.eval()      # load weights     model.load_state_dict(state_dict)      # prepare dummy input     input_...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ceiverTokenizer, ) from transformers.utils import logging  from ...utils import strtobool   logging.set_ver...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `mask_token_id`

Occurrences: 1

Context: ...         encoding.input_ids[0, 51:60] = tokenizer.mask_token_id         inputs = encoding.input_ids         input...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `masked_tokens_predictions`

Occurrences: 4

Context: ...lclose(logits[0, :3, :3], expected_slice)         masked_tokens_predictions = logits[0, 51:60].argmax(dim=-1).tolist()       ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...ing."         encoding = tokenizer(text, padding="max_length", return_tensors="pt")         # mask " missing."...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `mean_ema`

Occurrences: 1

Context: ...e_preprocessor/~/conv2_d_downsample/~/batchnorm/~/mean_ema/average",             "input_preprocessor.convnet...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `multimodal_autoencoding`

Occurrences: 5

Context: ....final_layer.weight")         if architecture == "multimodal_autoencoding":             name = name.replace(               ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `multimodal_decoder`

Occurrences: 6

Context: ...g model         name = name.replace(             "multimodal_decoder/~/basic_decoder/cross_attention/", "decoder.decod...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `multimodal_preprocessor`

Occurrences: 6

Context: ...processor embeddings         name = name.replace("multimodal_preprocessor/audio_mask_token/pos_embs", "input_preprocessor.m...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ate_dict[name] = torch.from_numpy(param)   @torch.no_grad() def convert_perceiver_checkpoint(pickle_file, p...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `num_blocks`

Occurrences: 3

Context: ... 1024         config.d_model = 512         config.num_blocks = 8         config.num_self_attends_per_block = 6...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `num_cross_attention_heads`

Occurrences: 3

Context: ...fig.num_self_attends_per_block = 6         config.num_cross_attention_heads = 1         config.num_self_attention_heads = 8  ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...annels = None         # set labels         config.num_labels = 1000         filename = "imagenet-1k-id2label.j...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `num_latents`

Occurrences: 3

Context: ...e_classification" in architecture:         config.num_latents = 512         config.d_latents = 1024         con...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `num_self_attends_per_block`

Occurrences: 3

Context: ... 512         config.num_blocks = 8         config.num_self_attends_per_block = 6         config.num_cross_attention_heads = 1 ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `num_self_attention_heads`

Occurrences: 3

Context: ...nfig.num_cross_attention_heads = 1         config.num_self_attention_heads = 8         config.qk_channels = None         con...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...om pathlib import Path  import haiku as hk import numpy as np import requests import torch from huggingfa...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `optical_flow`

Occurrences: 3

Context: ...ecture} not supported")     elif architecture == "optical_flow":         config.num_latents = 2048         confi...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `output_position_encodings`

Occurrences: 3

Context: ...                "decoder.modalities.label.decoder.output_position_encodings.position_embeddings",             )         # flo...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `output_postprocessor`

Occurrences: 6

Context: ...            "projection_postprocessor/linear/b", "output_postprocessor.modalities.image.classifier.bias"         )      ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `param_name`

Occurrences: 4

Context: ...ures.to_mutable_dict(params).items():         for param_name, param in parameters.items():             state_d...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...oencoding'.         """,     )      args = parser.parse_args()     convert_perceiver_checkpoint(args.pickle_fi...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `patches_linear`

Occurrences: 2

Context: ...)         name = name.replace("image_preprocessor/patches_linear/b", "input_preprocessor.conv_after_patches.bias")...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...argparse import json import os import pickle from pathlib import Path  import haiku as hk import numpy as n...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `perceiver_encoder`

Occurrences: 3

Context: ...me latent embeddings         name = name.replace("perceiver_encoder/~/trainable_position_encoding/pos_embs", "embeddi...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `perceiver_io`

Occurrences: 1

Context: ...f a dog     url = "https://storage.googleapis.com/perceiver_io/dalmation.jpg"     im = Image.open(requests.get(u...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `pickle`

Occurrences: 6

Context: ..."""  import argparse import json import os import pickle from pathlib import Path  import haiku as hk impo...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `pickle_file`

Occurrences: 4

Context: ...@torch.no_grad() def convert_perceiver_checkpoint(pickle_file, pytorch_dump_folder_path, architecture="MLM"):  ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...e, return_tensors="pt")         inputs = encoding.pixel_values     elif architecture == "optical_flow":         ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `pos_embs`

Occurrences: 17

Context: ...  if name.startswith("trainable_position_encoding/pos_embs"):             name = name.replace(              ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ..._position_encoding/pos_embs", "input_preprocessor.position_embeddings.weight"             )          # rename image pre...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `position_encoding_projector`

Occurrences: 2

Context: ...       "image_preprocessor/~_build_network_inputs/position_encoding_projector/linear/w",             "input_preprocessor.positi...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `positions_projection`

Occurrences: 2

Context: ...jector/linear/w",             "input_preprocessor.positions_projection.weight",         )         name = name.replace(  ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `prepare_img`

Occurrences: 2

Context: ...nfo() logger = logging.get_logger(__name__)   def prepare_img():     # We will verify our results on an image o...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `projection_postprocessor`

Occurrences: 2

Context: ...CESSORS         name = name.replace(             "projection_postprocessor/linear/b", "output_postprocessor.modalities.image...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 6

Context: ...d() def convert_perceiver_checkpoint(pickle_file, pytorch_dump_folder_path, architecture="MLM"):     """     Copy/paste/twea...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `qk_channels`

Occurrences: 2

Context: ...les"     if architecture == "MLM":         config.qk_channels = 8 * 32         config.v_channels = 1280        ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `rename_keys`

Occurrences: 2

Context: ...ts.get(url, stream=True).raw)     return im   def rename_keys(state_dict, architecture):     for name in list(s...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...ig = PerceiverConfig()     subsampling = None     repo_id = "huggingface/label-files"     if architecture =...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset"), "r"))         id2label = {int(k): v f...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `requests`

Occurrences: 2

Context: ...ath  import haiku as hk import numpy as np import requests import torch from huggingface_hub import hf_hub_d...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... encoding = tokenizer(text, padding="max_length", return_tensors="pt")         # mask " missing.". Note that the m...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `running_mean`

Occurrences: 2

Context: ...            "input_preprocessor.convnet.batchnorm.running_mean",         )         name = name.replace(         ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `running_var`

Occurrences: 2

Context: ...            "input_preprocessor.convnet.batchnorm.running_var",         )          # rename image preprocessor ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `samples_per_patch`

Occurrences: 1

Context: ...      audio_chunk_size = audio.shape[1] // config.samples_per_patch // nchunks         # process the first chunk     ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...g model to {pytorch_dump_folder_path}")     model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `scope_name`

Occurrences: 4

Context: ...to initial state dict     state_dict = {}     for scope_name, parameters in hk.data_structures.to_mutable_dict...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `self_attends`

Occurrences: 2

Context: ...elf_attention" in name:                 suffix = "self_attends."             else:                 suffix = ""  ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `self_attention`

Occurrences: 7

Context: ...artswith("perceiver_encoder/~/"):             if "self_attention" in name:                 suffix = "self_attends....

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `self_attention_`

Occurrences: 2

Context: ...("linear_3.w", "output.dense.weight")         if "self_attention_" in name:             name = name.replace("self_a...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...logging  from ...utils import strtobool   logging.set_verbosity_info() logger = logging.get_logger(__name__)   def pre...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 10

Context: ...stream=True).raw)     return im   def rename_keys(state_dict, architecture):     for name in list(state_dict):...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `strtobool`

Occurrences: 2

Context: ...ormers.utils import logging  from ...utils import strtobool   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `subsampled_output_points`

Occurrences: 1

Context: ...= model(inputs=inputs, attention_mask=input_mask, subsampled_output_points=subsampling)     else:         outputs = model(in...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `to_mutable_dict`

Occurrences: 2

Context: ... for scope_name, parameters in hk.data_structures.to_mutable_dict(params).items():         for param_name, param in...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `torch`

Occurrences: 14

Context: ...u as hk import numpy as np import requests import torch from huggingface_hub import hf_hub_download from ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `trainable_position_encoding`

Occurrences: 8

Context: ...r.embeddings.weight")         if name.startswith("trainable_position_encoding/pos_embs"):             name = name.replace(     ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mport hf_hub_download from PIL import Image  from transformers import (     PerceiverConfig,     PerceiverForIma...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...verImageProcessor,     PerceiverTokenizer, ) from transformers.utils import logging  from ...utils import strtobool   ...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `v_channels`

Occurrences: 2

Context: ...       config.qk_channels = 8 * 32         config.v_channels = 1280         model = PerceiverForMaskedLM(confi...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

### `var_ema`

Occurrences: 1

Context: ...e_preprocessor/~/conv2_d_downsample/~/batchnorm/~/var_ema/average",             "input_preprocessor.convnet...

[View in documentation](convert_perceiver_haiku_to_pytorch.py_docs.md)

