# Keywords: convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py

**File**: `src/transformers/models/kosmos2/convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py`
**Keywords extracted**: 46

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `Kosmos2Config`

Occurrences: 2

Context: ... load_checkpoint_to_cpu  from transformers import Kosmos2Config, Kosmos2ForConditionalGeneration   KEYS_TO_MODIFY...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ... type=str, required=True, help="Path the official PyTorch dump."     )     parser.add_argument(         "--...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--kosmos2_checkpoint_path", default=Non...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse  from fairseq.checkpoint_utils import load_checkp...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `c_fc`

Occurrences: 1

Context: ...": "layer_norm1",     "ln_2": "layer_norm2",     "c_fc": "fc1",     "c_proj": "fc2", }   KEYS_TO_IGNORE ...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ...   "ln_2": "layer_norm2",     "c_fc": "fc1",     "c_proj": "fc2", }   KEYS_TO_IGNORE = [     # this buffer...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_path`

Occurrences: 2

Context: ...n key   def convert_kosmos2_checkpoint_to_pytorch(checkpoint_path, pytorch_dump_folder_path):     state = load_chec...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `checkpoint_utils`

Occurrences: 1

Context: ...import argparse  from fairseq.checkpoint_utils import load_checkpoint_to_cpu  from transformers ...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `class_embedding`

Occurrences: 2

Context: ..."image_to_text_projection",     "img_model.visual.class_embedding": "vision_model.model.embeddings.class_embedding"...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `convert_kosmos2_checkpoint_to_pytorch`

Occurrences: 2

Context: ...ace(key_to_modify, new_key)      return key   def convert_kosmos2_checkpoint_to_pytorch(checkpoint_path, pytorch_dump_folder_path):     s...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `converted_state_dict`

Occurrences: 3

Context: ...ion(config)      # convert (by renaming keys)     converted_state_dict = {}     for key in state_dict_keys:         if k...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `embed_positions`

Occurrences: 1

Context: ...ghts to the desired device     "gpt_model.decoder.embed_positions._float_tensor",     # this weight is never used i...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `fairseq.checkpoint_utils`

Occurrences: 1

Context: ...import argparse  from fairseq.checkpoint_utils import load_checkpoint_to_cpu  from transformers ...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `gpt_model`

Occurrences: 4

Context: ...ionalGeneration   KEYS_TO_MODIFY_MAPPING = {     "gpt_model.decoder.output_projection": "text_model.lm_head",...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `image_to_text_projection`

Occurrences: 1

Context: ...coder": "text_model.model",     "img_connector": "image_to_text_projection",     "img_model.visual.class_embedding": "vision...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `img_connector`

Occurrences: 1

Context: ...    "gpt_model.decoder": "text_model.model",     "img_connector": "image_to_text_projection",     "img_model.visu...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `img_model`

Occurrences: 4

Context: ..."img_connector": "image_to_text_projection",     "img_model.visual.class_embedding": "vision_model.model.embe...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `key_to_modify`

Occurrences: 3

Context: ...ttn_sope.scale", ]   def rename_key(key):     for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():      ...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...gpt_model.decoder.output_projection": "text_model.lm_head",     "gpt_model.decoder": "text_model.model",   ...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ln_post`

Occurrences: 1

Context: ..._model.model",     "ln_pre": "pre_layrnorm",     "ln_post": "post_layernorm",     "transformer.resblocks": ...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ln_pre`

Occurrences: 1

Context: ...   "img_model.visual": "vision_model.model",     "ln_pre": "pre_layrnorm",     "ln_post": "post_layernorm"...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_checkpoint_to_cpu`

Occurrences: 2

Context: ...rt argparse  from fairseq.checkpoint_utils import load_checkpoint_to_cpu  from transformers import Kosmos2Config, Kosmos2F...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...e_dict[key]      # check weight loading     model.load_state_dict(converted_state_dict, strict=True)     # save the...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `new_key`

Occurrences: 2

Context: ..., ]   def rename_key(key):     for key_to_modify, new_key in KEYS_TO_MODIFY_MAPPING.items():         if key...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `no_repeat_ngram_size`

Occurrences: 1

Context: ...given by the original demo     config.text_config.no_repeat_ngram_size = 3     model = Kosmos2ForConditionalGeneration(c...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `output_projection`

Occurrences: 1

Context: ...KEYS_TO_MODIFY_MAPPING = {     "gpt_model.decoder.output_projection": "text_model.lm_head",     "gpt_model.decoder": ...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he output PyTorch model."     )     args = parser.parse_args()     convert_kosmos2_checkpoint_to_pytorch(args....

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ...del.visual.conv1": "vision_model.model.embeddings.patch_embedding",     "img_model.visual": "vision_model.model",  ...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ...tional_embedding": "vision_model.model.embeddings.position_embedding.weight",     "img_model.visual.conv1": "vision_mo...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `positional_embedding`

Occurrences: 1

Context: ...mbeddings.class_embedding",     "img_model.visual.positional_embedding": "vision_model.model.embeddings.position_embeddi...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `post_layernorm`

Occurrences: 1

Context: ...l",     "ln_pre": "pre_layrnorm",     "ln_post": "post_layernorm",     "transformer.resblocks": "encoder.layers", ...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pre_layrnorm`

Occurrences: 1

Context: ...del.visual": "vision_model.model",     "ln_pre": "pre_layrnorm",     "ln_post": "post_layernorm",     "transform...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 4

Context: ...rt_kosmos2_checkpoint_to_pytorch(checkpoint_path, pytorch_dump_folder_path):     state = load_checkpoint_to_cpu(checkpoint_p...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `rename_key`

Occurrences: 2

Context: ..."gpt_model.decoder.self_attn_sope.scale", ]   def rename_key(key):     for key_to_modify, new_key in KEYS_TO_M...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `renamed_key`

Occurrences: 2

Context: ...y in KEYS_TO_IGNORE:             continue         renamed_key = rename_key(key)         converted_state_dict[re...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...ict, strict=True)     # save the result     model.save_pretrained(pytorch_dump_folder_path)   if __name__ == "__mai...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...mer.resblocks": "encoder.layers",     "ts_attn": "self_attn",     "ln_1": "layer_norm1",     "ln_2": "layer_n...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `self_attn_sope`

Occurrences: 1

Context: ... in the original KOSMOS-2)     "gpt_model.decoder.self_attn_sope.scale", ]   def rename_key(key):     for key_to_m...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...ate = load_checkpoint_to_cpu(checkpoint_path)     state_dict = state["model"]     state_dict_keys = list(state...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `state_dict_keys`

Occurrences: 2

Context: ...ckpoint_path)     state_dict = state["model"]     state_dict_keys = list(state_dict.keys())      config = Kosmos2Co...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...the results given by the original demo     config.text_config.no_repeat_ngram_size = 3     model = Kosmos2ForCo...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `text_model`

Occurrences: 2

Context: ...G = {     "gpt_model.decoder.output_projection": "text_model.lm_head",     "gpt_model.decoder": "text_model.mo...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ckpoint_utils import load_checkpoint_to_cpu  from transformers import Kosmos2Config, Kosmos2ForConditionalGenera...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `ts_attn`

Occurrences: 1

Context: ...  "transformer.resblocks": "encoder.layers",     "ts_attn": "self_attn",     "ln_1": "layer_norm1",     "ln...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

### `vision_model`

Occurrences: 4

Context: ...ection",     "img_model.visual.class_embedding": "vision_model.model.embeddings.class_embedding",     "img_model...

[View in documentation](convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py_docs.md)

