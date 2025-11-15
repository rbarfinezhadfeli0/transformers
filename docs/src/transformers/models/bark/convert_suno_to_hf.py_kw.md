# Keywords: convert_suno_to_hf.py

**File**: `src/transformers/models/bark/convert_suno_to_hf.py`
**Keywords extracted**: 126

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters      parser.add_argum...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkCoarseConfig`

Occurrences: 3

Context: ...rmers.models.bark.configuration_bark import (     BarkCoarseConfig,     BarkConfig,     BarkFineConfig,     BarkSema...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkCoarseGenerationConfig`

Occurrences: 2

Context: ...s.bark.generation_configuration_bark import (     BarkCoarseGenerationConfig,     BarkFineGenerationConfig,     BarkGeneration...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkCoarseModel`

Occurrences: 3

Context: ...rom transformers.models.bark.modeling_bark import BarkCoarseModel, BarkFineModel, BarkModel, BarkSemanticModel from...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkConfig`

Occurrences: 2

Context: ...iguration_bark import (     BarkCoarseConfig,     BarkConfig,     BarkFineConfig,     BarkSemanticConfig, ) fr...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkFineConfig`

Occurrences: 3

Context: ...mport (     BarkCoarseConfig,     BarkConfig,     BarkFineConfig,     BarkSemanticConfig, ) from transformers.mode...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkFineGenerationConfig`

Occurrences: 2

Context: ...bark import (     BarkCoarseGenerationConfig,     BarkFineGenerationConfig,     BarkGenerationConfig,     BarkSemanticGenera...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkFineModel`

Occurrences: 3

Context: ...models.bark.modeling_bark import BarkCoarseModel, BarkFineModel, BarkModel, BarkSemanticModel from transformers.u...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkGenerationConfig`

Occurrences: 2

Context: ...nerationConfig,     BarkFineGenerationConfig,     BarkGenerationConfig,     BarkSemanticGenerationConfig, ) from transfo...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkModel`

Occurrences: 2

Context: ...eling_bark import BarkCoarseModel, BarkFineModel, BarkModel, BarkSemanticModel from transformers.utils import...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkSemanticConfig`

Occurrences: 3

Context: ...seConfig,     BarkConfig,     BarkFineConfig,     BarkSemanticConfig, ) from transformers.models.bark.generation_confi...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkSemanticGenerationConfig`

Occurrences: 2

Context: ...neGenerationConfig,     BarkGenerationConfig,     BarkSemanticGenerationConfig, ) from transformers.models.bark.modeling_bark im...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `BarkSemanticModel`

Occurrences: 3

Context: ...import BarkCoarseModel, BarkFineModel, BarkModel, BarkSemanticModel from transformers.utils import logging   logging....

[View in documentation](convert_suno_to_hf.py_docs.md)

### `ConfigClass`

Occurrences: 4

Context: ...":         ModelClass = BarkSemanticModel         ConfigClass = BarkSemanticConfig         GenerationConfigClas...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `EncodecConfig`

Occurrences: 2

Context: ... import hf_hub_download  from transformers import EncodecConfig, EncodecModel, set_seed from transformers.models....

[View in documentation](convert_suno_to_hf.py_docs.md)

### `EncodecModel`

Occurrences: 2

Context: ...download  from transformers import EncodecConfig, EncodecModel, set_seed from transformers.models.bark.configura...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `GenerationConfigClass`

Occurrences: 4

Context: ...         ConfigClass = BarkSemanticConfig         GenerationConfigClass = BarkSemanticGenerationConfig     elif model_typ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `ModelClass`

Occurrences: 4

Context: ...ype="text"):     if model_type == "text":         ModelClass = BarkSemanticModel         ConfigClass = BarkSem...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ... BarkFineGenerationConfig     else:         raise NotImplementedError()     model_key = f"{model_type}_small" if use_sm...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `Path`

Occurrences: 4

Context: ...""  import argparse import os from pathlib import Path  import torch from bark.generation import _load_m...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument("--is_small", ac...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...ias")}     if len(extra_keys) != 0:         raise ValueError(f"extra keys found: {extra_keys}")     if len(mis...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `_download`

Occurrences: 2

Context: ..._DIR, REMOTE_MODEL_PATHS[key]["file_name"])   def _download(from_hf_path, file_name):     os.makedirs(CACHE_D...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `_get_ckpt_path`

Occurrences: 2

Context: ...ME", default_cache_dir), "suno", "bark_v0")   def _get_ckpt_path(model_type, use_small=False):     key = model_typ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `_load_model`

Occurrences: 3

Context: ...rt Path  import torch from bark.generation import _load_model as _bark_load_model from huggingface_hub import h...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...entParser()     # Required parameters      parser.add_argument("model_type", type=str, help="text, coarse or fin...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `append_text`

Occurrences: 2

Context: ...emantic_path,     coarse_path,     fine_path,     append_text,     hub_path,     folder_path, ):     pytorch_du...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ..."""Convert Bark checkpoint."""  import argparse import os from pathlib import Path  import torch ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `att_proj`

Occurrences: 1

Context: ...eed(770)   new_layer_name_dict = {     "c_attn": "att_proj",     "c_proj": "out_proj",     "c_fc": "in_proj"...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `bark.generation`

Occurrences: 1

Context: ...rt os from pathlib import Path  import torch from bark.generation import _load_model as _bark_load_model from huggi...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `bark_config`

Occurrences: 2

Context: ...el.from_pretrained("facebook/encodec_24khz")      bark_config = BarkConfig(semanticConfig, coarseAcousticConfig...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `bark_generation_config`

Occurrences: 2

Context: ...sticConfig, fineAcousticConfig, codecConfig)      bark_generation_config = BarkGenerationConfig(         semantic.generati...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `bark_model`

Occurrences: 6

Context: ...all=use_small)      # load bark initial model     bark_model = _bark_load_model(ckpt_path, "cpu", model_type=m...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...     # check if same output as the bark model     batch_size = 5     sequence_length = 10      if model_type i...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `best_val_loss`

Occurrences: 1

Context: ...clude_embeddings=True)     val_loss = checkpoint["best_val_loss"].item()     logger.info(f"model loaded: {round(n...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `c_attn`

Occurrences: 1

Context: ...__)  set_seed(770)   new_layer_name_dict = {     "c_attn": "att_proj",     "c_proj": "out_proj",     "c_fc...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `c_fc`

Occurrences: 1

Context: ...attn": "att_proj",     "c_proj": "out_proj",     "c_fc": "in_proj",     "transformer.": "",     "h.": "l...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `c_proj`

Occurrences: 1

Context: ...ayer_name_dict = {     "c_attn": "att_proj",     "c_proj": "out_proj",     "c_fc": "in_proj",     "transfo...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `ckpt_path`

Occurrences: 6

Context: ...file_name, local_dir=CACHE_DIR)   def _load_model(ckpt_path, device, use_small=False, model_type="text"):    ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `coarse_acoustics`

Occurrences: 1

Context: ...rk_config)      bark.semantic = semantic     bark.coarse_acoustics = coarseAcoustic     bark.fine_acoustics = fineAc...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `coarse_path`

Occurrences: 3

Context: ...def load_whole_bark_model(     semantic_path,     coarse_path,     fine_path,     append_text,     hub_path,   ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `coarse_small`

Occurrences: 1

Context: ...ark",         "file_name": "text.pt",     },     "coarse_small": {         "repo_id": "suno/bark",         "file...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `codec_model`

Occurrences: 1

Context: ...c     bark.fine_acoustics = fineAcoustic     bark.codec_model = codec      bark.generation_config = bark_genera...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `configuration_bark`

Occurrences: 1

Context: ...odecModel, set_seed from transformers.models.bark.configuration_bark import (     BarkCoarseConfig,     BarkConfig,   ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `default_cache_dir`

Occurrences: 2

Context: ...PATH = os.path.dirname(os.path.abspath(__file__)) default_cache_dir = os.path.join(os.path.expanduser("~"), ".cache")...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `exclude_embeddings`

Occurrences: 2

Context: ...strict=False)     n_params = model.num_parameters(exclude_embeddings=True)     val_loss = checkpoint["best_val_loss"]....

[View in documentation](convert_suno_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...m_hf_path, file_name):     os.makedirs(CACHE_DIR, exist_ok=True)     hf_hub_download(repo_id=from_hf_path, f...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `extra_keys`

Occurrences: 5

Context: ...       state_dict[new_k] = state_dict.pop(k)      extra_keys = set(state_dict.keys()) - set(model.state_dict()...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `file_name`

Occurrences: 10

Context: ...mall": {         "repo_id": "suno/bark",         "file_name": "text.pt",     },     "coarse_small": {        ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `fine_acoustics`

Occurrences: 1

Context: ...  bark.coarse_acoustics = coarseAcoustic     bark.fine_acoustics = fineAcoustic     bark.codec_model = codec      ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `fine_path`

Occurrences: 3

Context: ...rk_model(     semantic_path,     coarse_path,     fine_path,     append_text,     hub_path,     folder_path, ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `fine_small`

Occurrences: 1

Context: ...k",         "file_name": "coarse.pt",     },     "fine_small": {         "repo_id": "suno/bark",         "file...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `folder_path`

Occurrences: 2

Context: ...    fine_path,     append_text,     hub_path,     folder_path, ):     pytorch_dump_folder_path = os.path.join(f...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `from_hf_path`

Occurrences: 2

Context: ...TE_MODEL_PATHS[key]["file_name"])   def _download(from_hf_path, file_name):     os.makedirs(CACHE_DIR, exist_ok=...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...nd_text)      semanticConfig = BarkSemanticConfig.from_pretrained(os.path.join(semantic_path, "config.json"))     c...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `generation_config`

Occurrences: 5

Context: ...ation_config = GenerationConfigClass()      model.generation_config = model_generation_config     state_dict = checkp...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `generation_configuration_bark`

Occurrences: 1

Context: ...rkSemanticConfig, ) from transformers.models.bark.generation_configuration_bark import (     BarkCoarseGenerationConfig,     Bark...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g   logging.set_verbosity_info() logger = logging.get_logger(__name__)  set_seed(770)   new_layer_name_dict = ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `get_num_params`

Occurrences: 1

Context: ...parameters(exclude_embeddings=True) != bark_model.get_num_params():         raise ValueError("initial and new mode...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...l as _bark_load_model from huggingface_hub import hf_hub_download  from transformers import EncodecConfig, EncodecM...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...eads"] = model_args.pop("n_head")     model_args["hidden_size"] = model_args.pop("n_embd")     model_args["num_...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `hub_path`

Occurrences: 2

Context: ... coarse_path,     fine_path,     append_text,     hub_path,     folder_path, ):     pytorch_dump_folder_path...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ation import _load_model as _bark_load_model from huggingface_hub import hf_hub_download  from transformers import ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `in_proj`

Occurrences: 1

Context: ...att_proj",     "c_proj": "out_proj",     "c_fc": "in_proj",     "transformer.": "",     "h.": "layers.",   ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `input_embeds_layer`

Occurrences: 1

Context: ...,     "wpe": "position_embeds_layer",     "wte": "input_embeds_layer", }   REMOTE_MODEL_PATHS = {     "text_small": { ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `input_vocab_size`

Occurrences: 2

Context: ...    model_args = checkpoint["model_args"]     if "input_vocab_size" not in model_args:         model_args["input_voc...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...utput PyTorch model.")     parser.add_argument("--is_small", action="store_true", help="convert the small ve...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `layernorm_final`

Occurrences: 1

Context: ...rnorm_1",     "ln_2": "layernorm_2",     "ln_f": "layernorm_final",     "wpe": "position_embeds_layer",     "wte": ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `ln_f`

Occurrences: 1

Context: ...": "layernorm_1",     "ln_2": "layernorm_2",     "ln_f": "layernorm_final",     "wpe": "position_embeds_...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `load_model`

Occurrences: 2

Context: ...el checkpoint, state_dict      return model   def load_model(pytorch_dump_folder_path, use_small=False, model_...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...eError(f"missing keys: {missing_keys}")     model.load_state_dict(state_dict, strict=False)     n_params = model.nu...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `load_whole_bark_model`

Occurrences: 1

Context: ...l.save_pretrained(pytorch_dump_folder_path)   def load_whole_bark_model(     semantic_path,     coarse_path,     fine_pat...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `local_dir`

Occurrences: 1

Context: ...ownload(repo_id=from_hf_path, filename=file_name, local_dir=CACHE_DIR)   def _load_model(ckpt_path, device, u...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ... BarkSemanticModel from transformers.utils import logging   logging.set_verbosity_info() logger = logging.g...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...le_name"])     checkpoint = torch.load(ckpt_path, map_location=device, weights_only=True)     # this is a hack  ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 5

Context: ...n extra_keys if not k.endswith(".attn.bias")}     missing_keys = set(model.state_dict().keys()) - set(state_dict...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `model_args`

Occurrences: 15

Context: ...vice, weights_only=True)     # this is a hack     model_args = checkpoint["model_args"]     if "input_vocab_si...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `model_config`

Occurrences: 2

Context: ...gs["num_layers"] = model_args.pop("n_layer")      model_config = ConfigClass(**checkpoint["model_args"])     mod...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `model_generation_config`

Occurrences: 2

Context: ...)     model = ModelClass(config=model_config)     model_generation_config = GenerationConfigClass()      model.generation_c...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `model_info`

Occurrences: 3

Context: ...del_type}_small" if use_small else model_type     model_info = REMOTE_MODEL_PATHS[model_key]     if not os.pat...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `model_key`

Occurrences: 2

Context: ...    else:         raise NotImplementedError()     model_key = f"{model_type}_small" if use_small else model_t...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `model_type`

Occurrences: 21

Context: ...che_dir), "suno", "bark_v0")   def _get_ckpt_path(model_type, use_small=False):     key = model_type     if us...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `modeling_bark`

Occurrences: 1

Context: ...GenerationConfig, ) from transformers.models.bark.modeling_bark import BarkCoarseModel, BarkFineModel, BarkModel,...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `n_codes_total`

Occurrences: 2

Context: ...:         prediction_codebook_channel = 3         n_codes_total = 8         vec = torch.randint(256, (batch_size,...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...)     model_args["hidden_size"] = model_args.pop("n_embd")     model_args["num_layers"] = model_args.pop("...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...nts     model_args["num_heads"] = model_args.pop("n_head")     model_args["hidden_size"] = model_args.pop(...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...")     model_args["num_layers"] = model_args.pop("n_layer")      model_config = ConfigClass(**checkpoint["m...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `n_params`

Occurrences: 2

Context: ...del.load_state_dict(state_dict, strict=False)     n_params = model.num_parameters(exclude_embeddings=True)  ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `new_k`

Occurrences: 4

Context: ...nding layer name in HF implementation             new_k = k[len(unwanted_prefix) :]             for old_l...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `new_layer_name`

Occurrences: 2

Context: ...wanted_prefix) :]             for old_layer_name, new_layer_name in new_layer_name_dict.items():                 n...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `new_layer_name_dict`

Occurrences: 2

Context: ...r = logging.get_logger(__name__)  set_seed(770)   new_layer_name_dict = {     "c_attn": "att_proj",     "c_proj": "out_...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...uments to HF Bark model arguments     model_args["num_heads"] = model_args.pop("n_head")     model_args["hidd...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...size"] = model_args.pop("n_embd")     model_args["num_layers"] = model_args.pop("n_layer")      model_config =...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `num_parameters`

Occurrences: 2

Context: ...ct(state_dict, strict=False)     n_params = model.num_parameters(exclude_embeddings=True)     val_loss = checkpoin...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `old_layer_name`

Occurrences: 2

Context: ...new_k = k[len(unwanted_prefix) :]             for old_layer_name, new_layer_name in new_layer_name_dict.items():  ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...dict = {     "c_attn": "att_proj",     "c_proj": "out_proj",     "c_fc": "in_proj",     "transformer.": "", ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `output_new_model`

Occurrences: 4

Context: ... = model(vec)          # take last logits         output_new_model = output_new_model_total.logits[:, [-1], :]      ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `output_new_model_total`

Occurrences: 4

Context: ...   output_old_model = bark_model(vec)[0]          output_new_model_total = model(vec)          # take last logits         ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `output_old_model`

Occurrences: 4

Context: ..._size, sequence_length), dtype=torch.int)         output_old_model = bark_model(vec)[0]          output_new_model_to...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `output_vocab_size`

Occurrences: 1

Context: ..."] = model_args["vocab_size"]         model_args["output_vocab_size"] = model_args["vocab_size"]         del model_ar...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ersion instead of the large.")      args = parser.parse_args()      load_model(args.pytorch_dump_folder_path, ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...rk checkpoint."""  import argparse import os from pathlib import Path  import torch from bark.generation im...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `position_embeds_layer`

Occurrences: 1

Context: ...rm_2",     "ln_f": "layernorm_final",     "wpe": "position_embeds_layer",     "wte": "input_embeds_layer", }   REMOTE_MOD...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `prediction_codebook_channel`

Occurrences: 3

Context: ...model_total.logits[:, [-1], :]      else:         prediction_codebook_channel = 3         n_codes_total = 8         vec = torch...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 1

Context: ...ained(pytorch_dump_folder_path, repo_id=hub_path, push_to_hub=True)   if __name__ == "__main__":     parser = a...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...nt, state_dict      return model   def load_model(pytorch_dump_folder_path, use_small=False, model_type="text"):     if mode...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `repo_id`

Occurrences: 9

Context: ...MOTE_MODEL_PATHS = {     "text_small": {         "repo_id": "suno/bark",         "file_name": "text.pt",   ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ..._dump_folder_path).mkdir(exist_ok=True)     model.save_pretrained(pytorch_dump_folder_path)   def load_whole_bark_m...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `semantic_path`

Occurrences: 3

Context: ...ump_folder_path)   def load_whole_bark_model(     semantic_path,     coarse_path,     fine_path,     append_text,...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...e output as the bark model     batch_size = 5     sequence_length = 10      if model_type in ["text", "coarse"]:   ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ... transformers import EncodecConfig, EncodecModel, set_seed from transformers.models.bark.configuration_bark ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... from transformers.utils import logging   logging.set_verbosity_info() logger = logging.get_logger(__name__)  set_seed...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `state_dict`

Occurrences: 10

Context: ...l.generation_config = model_generation_config     state_dict = checkpoint["model"]     # fixup checkpoint     ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ....")     parser.add_argument("--is_small", action="store_true", help="convert the small version instead of the ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `text_small`

Occurrences: 1

Context: ...ut_embeds_layer", }   REMOTE_MODEL_PATHS = {     "text_small": {         "repo_id": "suno/bark",         "file...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ...gparse import os from pathlib import Path  import torch from bark.generation import _load_model as _bark_...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...from huggingface_hub import hf_hub_download  from transformers import EncodecConfig, EncodecModel, set_seed from...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `transformers.models.bark.configuration_bark`

Occurrences: 1

Context: ...import EncodecConfig, EncodecModel, set_seed from transformers.models.bark.configuration_bark import (     BarkCoarseConfig,     BarkConfig,   ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `transformers.models.bark.generation_configuration_bark`

Occurrences: 1

Context: ...   BarkFineConfig,     BarkSemanticConfig, ) from transformers.models.bark.generation_configuration_bark import (     BarkCoarseGenerationConfig,     Bark...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `transformers.models.bark.modeling_bark`

Occurrences: 1

Context: ...nConfig,     BarkSemanticGenerationConfig, ) from transformers.models.bark.modeling_bark import BarkCoarseModel, BarkFineModel, BarkModel,...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... BarkFineModel, BarkModel, BarkSemanticModel from transformers.utils import logging   logging.set_verbosity_info() log...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `unwanted_prefix`

Occurrences: 3

Context: ... = checkpoint["model"]     # fixup checkpoint     unwanted_prefix = "_orig_mod."     for k in state_dict:         i...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `use_small`

Occurrences: 12

Context: ...uno", "bark_v0")   def _get_ckpt_path(model_type, use_small=False):     key = model_type     if use_small:   ...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `val_loss`

Occurrences: 2

Context: ...model.num_parameters(exclude_embeddings=True)     val_loss = checkpoint["best_val_loss"].item()     logger.i...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...     model_args["input_vocab_size"] = model_args["vocab_size"]         model_args["output_vocab_size"] = model...

[View in documentation](convert_suno_to_hf.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...oint = torch.load(ckpt_path, map_location=device, weights_only=True)     # this is a hack     model_args = check...

[View in documentation](convert_suno_to_hf.py_docs.md)

