# Keywords: convert_paligemma2_weights_to_hf.py

**File**: `src/transformers/models/paligemma/convert_paligemma2_weights_to_hf.py`
**Keywords extracted**: 149

---

## Keyword Index

### `AddedToken`

Occurrences: 2

Context: ... from transformers.tokenization_utils_base import AddedToken from transformers.utils import logging   device =...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--checkpoint_...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...s np import torch  from transformers import (     AutoTokenizer,     Gemma2Config,     PaliGemmaConfig,     PaliG...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `MultivariateNormal`

Occurrences: 1

Context: ...   dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)          # We...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `MutableMapping`

Occurrences: 1

Context: ... else k          if isinstance(v, collections.abc.MutableMapping):             items.extend(flatten_nested_dict(v,...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `PaliGemmaConfig`

Occurrences: 2

Context: ...import (     AutoTokenizer,     Gemma2Config,     PaliGemmaConfig,     PaliGemmaForConditionalGeneration,     PaliG...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `PaliGemmaForConditionalGeneration`

Occurrences: 3

Context: ...nizer,     Gemma2Config,     PaliGemmaConfig,     PaliGemmaForConditionalGeneration,     PaliGemmaProcessor,     SiglipImageProcessor...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `PaliGemmaProcessor`

Occurrences: 3

Context: ...onfig,     PaliGemmaForConditionalGeneration,     PaliGemmaProcessor,     SiglipImageProcessor, ) from transformers.to...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `SiglipImageProcessor`

Occurrences: 2

Context: ...onditionalGeneration,     PaliGemmaProcessor,     SiglipImageProcessor, ) from transformers.tokenization_utils_base impo...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...=vision_config, **config)     else:         raise ValueError(f"Identifier {variant} not supported. Available: ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--checkpoint_path",         required=Tr...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...special_tokens": [image_token]}         tokenizer.add_special_tokens(tokens_to_add)          # tokenizer.padding_side ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `additional_special_tokens`

Occurrences: 1

Context: ...ed=False, special=True)         tokens_to_add = {"additional_special_tokens": [image_token]}         tokenizer.add_special_to...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ckpoints from the original repository."""  import argparse import collections  import jax.numpy as jnp impor...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...eration.from_pretrained(pytorch_dump_folder_path, attn_implementation="sdpa")             .to(device)             .eval...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `attn_vec_einsum`

Occurrences: 1

Context: ...attn_vec_einsum = state_dict.pop("llm/layers/attn/attn_vec_einsum/w")     #  (26, 2, 4, 2304, 256) for 2b-224, 4 kv...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `base_variant`

Occurrences: 2

Context: ...oken_id": 2,         "eos_token_id": 1,     }     base_variant = variant.split("-")[0]      if variant in PALIGE...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `bfloat16`

Occurrences: 8

Context: ...8b     }, }  DTYPES = {"float32": torch.float32, "bfloat16": torch.bfloat16, "float16": torch.float16}   def...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...en_id": None,         "pad_token_id": 0,         "bos_token_id": 2,         "eos_token_id": 1,     }     base_va...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ....no_grad() def convert_paligemma2_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     variant: str, ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `collections`

Occurrences: 2

Context: ...e original repository."""  import argparse import collections  import jax.numpy as jnp import ml_dtypes import ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `convert_paligemma2_checkpoint`

Occurrences: 2

Context: ...v))     return dict(items)   @torch.no_grad() def convert_paligemma2_checkpoint(     checkpoint_path,     pytorch_dump_folder_pat...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `covariance_matrix`

Occurrences: 1

Context: ...utions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * sigma)          # We add an image token so...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `do_convert_weights`

Occurrences: 5

Context: ...r_path,     variant: str,     precision: str,     do_convert_weights=False, ):     """     Read checkpoints from flax ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `do_rescale`

Occurrences: 1

Context: ...ocessor.from_pretrained(pytorch_dump_folder_path, do_rescale=False)         model = (             PaliGemmaFor...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ... state_dict[f"language_model.model.layers.{i}.mlp.down_proj.weight"] = llm_mlp_linear[i].transpose()         ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ..._embedding")     state_dict["language_model.model.embed_tokens.weight"] = embedding_vector      # pop the einsum...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `embedding_vector`

Occurrences: 3

Context: ..."img/head/bias")      # text decoder (gemma)      embedding_vector = state_dict.pop("llm/embedder/input_embedding") ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `encoder_norm`

Occurrences: 2

Context: ...ernorm.weight"] = state_dict.pop("img/Transformer/encoder_norm/scale").transpose()     state_dict["vision_tower....

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...token_id": 0,         "bos_token_id": 2,         "eos_token_id": 1,     }     base_variant = variant.split("-")[...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `final_config`

Occurrences: 2

Context: ...      "vision_use_head": False,         }         final_config = PaliGemmaConfig(text_config=text_config, vision...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `final_norm`

Occurrences: 1

Context: ...e_model.model.norm.weight"] = state_dict.pop("llm/final_norm/scale")     state_dict["language_model.lm_head.we...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `flatten_nested_dict`

Occurrences: 3

Context: ... Check your inputs.")     return state_dict   def flatten_nested_dict(params, parent_key="", sep="/", precision: int = ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `flax`

Occurrences: 1

Context: ...ights=False, ):     """     Read checkpoints from flax npz files, rename/reshape, send result to state d...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...alue)                     state_dict[key] = torch.from_numpy(value).to(torch.bfloat16)                 else:  ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...# For generate         text_config = Gemma2Config.from_pretrained("google/gemma-2-2b-it").to_dict()         sup_tex...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ... state_dict[f"language_model.model.layers.{i}.mlp.gate_proj.weight"] = gate_proj_weight.transpose()         u...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `gate_proj_weight`

Occurrences: 2

Context: ...proj_weight_reshaped         # mlp layers         gate_proj_weight = llm_mlp_gating_einsum[i, 0]         state_dict[...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `gating_einsum`

Occurrences: 1

Context: ...lp_gating_einsum = state_dict.pop("llm/layers/mlp/gating_einsum")     llm_mlp_linear = state_dict.pop("llm/layers...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ..."hidden_size"],             "hidden_activation": "gelu_pytorch_tanh",             "num_attention_heads": variant_conf...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...u"  logging.set_verbosity_info() logger = logging.get_logger(__name__)  # TODO add sequence length variations ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `get_paligemma2_config`

Occurrences: 2

Context: ...: torch.bfloat16, "float16": torch.float16}   def get_paligemma2_config(variant: str, precision: str):     config = {    ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...s": 4,         "num_attention_heads": 8,         "head_dim": 256,         "query_pre_attn_scalar": 256,     ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...dim": variant_config["hidden_size"],             "hidden_act": "gelu_pytorch_tanh",             "vision_use_he...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `hidden_activation`

Occurrences: 1

Context: ...ize": variant_config["hidden_size"],             "hidden_activation": "gelu_pytorch_tanh",             "num_attention...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 24

Context: ...   "2b": {         "num_positions": 256,         "hidden_size": 2304,         "num_hidden_layers": 26,         ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...' # uncomment for testing purposes only.          image_processor = SiglipImageProcessor.from_pretrained("google/pa...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `image_seq_length`

Occurrences: 1

Context: ...vision_config.image_size}         image_processor.image_seq_length = config.vision_config.num_image_tokens          ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...]      if variant in PALIGEMMA2_VARIANTS:         image_size = int(variant.split("-")[1])         variant_conf...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...toTokenizer.from_pretrained(tokenizer_id)         image_token = AddedToken("<image>", normalized=False, special...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...nt: str, precision: str):     config = {         "image_token_id": None,         "pad_token_id": 0,         "bos_t...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `initial_exception`

Occurrences: 4

Context: ...from_numpy(value)             except Exception as initial_exception:                 raise ValueError(f"Conversion fa...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `input_embedding`

Occurrences: 1

Context: ...  embedding_vector = state_dict.pop("llm/embedder/input_embedding")     state_dict["language_model.model.embed_toke...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...     state_dict[f"language_model.model.layers.{i}.input_layernorm.weight"] = llm_input_layernorm[i]         state_d...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...: 2304,         "num_hidden_layers": 26,         "intermediate_size": 9216,         "num_key_value_heads": 4,        ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...variant_config["intermediate_size"],             "is_encoder_decoder": False,             "query_pre_attn_scalar": var...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `jax.numpy`

Occurrences: 1

Context: ...y."""  import argparse import collections  import jax.numpy as jnp import ml_dtypes import numpy as np import...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...n_tower.vision_model.encoder.layers.{i}.self_attn.k_proj.weight"] = encoderblock_attention_0_key_kernel[i]...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `k_proj_weight_reshaped`

Occurrences: 2

Context: ...n_kv_einsum[i, 0].transpose(*k_transpose)         k_proj_weight_reshaped = k_weight_matrices.reshape(             config.t...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `k_transpose`

Occurrences: 2

Context: ...      """         q_transpose = (0, 2, 1)         k_transpose = (0, 2, 1)         v_transpose = (0, 2, 1)      ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `k_weight_matrices`

Occurrences: 2

Context: ..._reshaped         # Shape: (4, 2304, 256)         k_weight_matrices = llm_attention_kv_einsum[i, 0].transpose(*k_tran...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `kv_einsum`

Occurrences: 1

Context: ...ntion_kv_einsum = state_dict.pop("llm/layers/attn/kv_einsum/w")     llm_attention_q_einsum = state_dict.pop("...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `language_model`

Occurrences: 19

Context: ...p("llm/embedder/input_embedding")     state_dict["language_model.model.embed_tokens.weight"] = embedding_vector   ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `llm_attention_attn_vec_einsum`

Occurrences: 3

Context: ...entations. There are 26 layers in gemma2-2b.      llm_attention_attn_vec_einsum = state_dict.pop("llm/layers/attn/attn_vec_einsum...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `llm_attention_kv_einsum`

Occurrences: 4

Context: ...04, 256) for 2b-224, 4 kv heads and 26 layers     llm_attention_kv_einsum = state_dict.pop("llm/layers/attn/kv_einsum/w")  ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `llm_attention_q_einsum`

Occurrences: 4

Context: ...state_dict.pop("llm/layers/attn/kv_einsum/w")     llm_attention_q_einsum = state_dict.pop("llm/layers/attn/q_einsum/w")   ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `llm_input_layernorm`

Occurrences: 2

Context: ...TODO verify correctness of layer norm loading     llm_input_layernorm = state_dict.pop("llm/layers/pre_attention_norm/s...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `llm_mlp_gating_einsum`

Occurrences: 3

Context: ... state_dict.pop("llm/layers/attn/q_einsum/w")     llm_mlp_gating_einsum = state_dict.pop("llm/layers/mlp/gating_einsum") ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `llm_mlp_linear`

Occurrences: 2

Context: ...tate_dict.pop("llm/layers/mlp/gating_einsum")     llm_mlp_linear = state_dict.pop("llm/layers/mlp/linear")     # T...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `llm_post_attention_layernorm`

Occurrences: 2

Context: ...te_dict.pop("llm/layers/pre_ffw_norm/scale")      llm_post_attention_layernorm = state_dict.pop("llm/layers/post_attention_norm/...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `llm_post_feedforward_layernorm`

Occurrences: 2

Context: ...t.pop("llm/layers/post_attention_norm/scale")     llm_post_feedforward_layernorm = state_dict.pop("llm/layers/post_ffw_norm/scale"...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `llm_pre_feedforward_layernorm`

Occurrences: 2

Context: ...ct.pop("llm/layers/pre_attention_norm/scale")     llm_pre_feedforward_layernorm = state_dict.pop("llm/layers/pre_ffw_norm/scale")...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...final_norm/scale")     state_dict["language_model.lm_head.weight"] = embedding_vector # weights are tied.  ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...eneration(config).to(device).eval()         model.load_state_dict(state_dict_transformers)         del state_dict_t...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `logging`

Occurrences: 3

Context: ... import AddedToken from transformers.utils import logging   device = "cpu"  logging.set_verbosity_info() lo...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `ml_dtypes`

Occurrences: 2

Context: ...mport collections  import jax.numpy as jnp import ml_dtypes import numpy as np import torch  from transformer...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...o_dict()         sup_text_config = {             "model_type": "gemma2",             "vocab_size": 257152,    ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...as")      # multimodal projector      state_dict['multi_modal_projector.linear.weight'] = state_dict.pop("img/head/kernel...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `multivariate_normal`

Occurrences: 1

Context: ...ngs - mu)) / n         dist = torch.distributions.multivariate_normal.MultivariateNormal(mu, covariance_matrix=1e-5 * s...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `new_key`

Occurrences: 3

Context: ...():         k = k.removeprefix("params/")         new_key = parent_key + sep + k if parent_key else k      ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...end((new_key, v))     return dict(items)   @torch.no_grad() def convert_paligemma2_checkpoint(     checkpoi...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ... 9216,         "num_key_value_heads": 4,         "num_attention_heads": 8,         "head_dim": 256,         "query_pre_...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...ions": 256,         "hidden_size": 2304,         "num_hidden_layers": 26,         "intermediate_size": 9216,         ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `num_image_tokens`

Occurrences: 4

Context: ...IGS[base_variant]         patch_size = 14         num_image_tokens = (image_size**2) // (patch_size**2)         conf...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...: 26,         "intermediate_size": 9216,         "num_key_value_heads": 4,         "num_attention_heads": 8,         "h...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `num_positions`

Occurrences: 5

Context: ...7b-896"] VARIANT_CONFIGS = {     "2b": {         "num_positions": 256,         "hidden_size": 2304,         "num_...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `numpy`

Occurrences: 2

Context: ..."  import argparse import collections  import jax.numpy as jnp import ml_dtypes import numpy as np import...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ..._dict[f"language_model.model.layers.{i}.self_attn.o_proj.weight"] = o_proj_weight_reshaped         # mlp l...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `o_proj_weight_reshaped`

Occurrences: 2

Context: ...attn_vec_einsum[i].shape = (8, 256, 2304)         o_proj_weight_reshaped = llm_attention_attn_vec_einsum[i].transpose(*o_t...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `o_transpose`

Occurrences: 2

Context: ...(0, 2, 1)         v_transpose = (0, 2, 1)         o_transpose = (2, 0, 1)          q_weight_matrices = llm_atte...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...n_tower.vision_model.encoder.layers.{i}.self_attn.out_proj.weight"] = encoderblock_attention_0_out_kernel[i]...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `pad_shape`

Occurrences: 2

Context: ...sion to get random embeds of image tokens         pad_shape = 64  # for performance reasons         pre_expan...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...nfig = {         "image_token_id": None,         "pad_token_id": 0,         "bos_token_id": 2,         "eos_toke...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...pecial_tokens(tokens_to_add)          # tokenizer.padding_side = 'right' # uncomment for testing purposes only. ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `parent_key`

Occurrences: 4

Context: ...turn state_dict   def flatten_nested_dict(params, parent_key="", sep="/", precision: int = "float32"):     ite...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...nd convert the weights."     )      args = parser.parse_args()     convert_paligemma2_checkpoint(         chec...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ... state_dict["vision_tower.vision_model.embeddings.patch_embedding.weight"] = state_dict.pop("img/embedding/kernel")...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...nt_config = VARIANT_CONFIGS[base_variant]         patch_size = 14         num_image_tokens = (image_size**2) /...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `pos_embedding`

Occurrences: 1

Context: ...position_embedding.weight"] = state_dict.pop("img/pos_embedding").reshape(         -1, config.vision_config.hidde...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `position_embedding`

Occurrences: 1

Context: ... state_dict["vision_tower.vision_model.embeddings.position_embedding.weight"] = state_dict.pop("img/pos_embedding").re...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...     state_dict[f"language_model.model.layers.{i}.post_attention_layernorm.weight"] = llm_post_attention_layernorm[i]       ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `post_attention_norm`

Occurrences: 1

Context: ..._attention_layernorm = state_dict.pop("llm/layers/post_attention_norm/scale")     llm_post_feedforward_layernorm = stat...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 1

Context: ...     state_dict[f"language_model.model.layers.{i}.post_feedforward_layernorm.weight"] = llm_post_feedforward_layernorm[i]     ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `post_ffw_norm`

Occurrences: 1

Context: ...eedforward_layernorm = state_dict.pop("llm/layers/post_ffw_norm/scale")      for i in range(config.text_config.nu...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...pe(-1)      state_dict["vision_tower.vision_model.post_layernorm.weight"] = state_dict.pop("img/Transformer/encode...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `pre_attention_norm`

Occurrences: 1

Context: ... llm_input_layernorm = state_dict.pop("llm/layers/pre_attention_norm/scale")     llm_pre_feedforward_layernorm = state...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `pre_expansion_embeddings`

Occurrences: 5

Context: ...pad_shape = 64  # for performance reasons         pre_expansion_embeddings = model.language_model.model.embed_tokens.weight....

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `pre_feedforward_layernorm`

Occurrences: 1

Context: ...     state_dict[f"language_model.model.layers.{i}.pre_feedforward_layernorm.weight"] = llm_pre_feedforward_layernorm[i]      ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `pre_ffw_norm`

Occurrences: 1

Context: ...eedforward_layernorm = state_dict.pop("llm/layers/pre_ffw_norm/scale")      llm_post_attention_layernorm = state...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `projection_dim`

Occurrences: 2

Context: ...image_size**2) // (patch_size**2)         config["projection_dim"] = variant_config["hidden_size"]         config[...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...t_paligemma2_checkpoint(     checkpoint_path,     pytorch_dump_folder_path,     variant: str,     precision: str,     do_con...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `q_einsum`

Occurrences: 1

Context: ...ention_q_einsum = state_dict.pop("llm/layers/attn/q_einsum/w")     llm_mlp_gating_einsum = state_dict.pop("l...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...n_tower.vision_model.encoder.layers.{i}.self_attn.q_proj.weight"] = encoderblock_attention_0_query_kernel[...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `q_proj_weight_reshaped`

Occurrences: 5

Context: ...tion_q_einsum[i].shape = (8, 2048, 256)         # q_proj_weight_reshaped = llm_attention_q_einsum[i].transpose(0, 2, 1).re...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `q_transpose`

Occurrences: 2

Context: ...      o shape (8, 256, 2304)          """         q_transpose = (0, 2, 1)         k_transpose = (0, 2, 1)      ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `q_weight_matrices`

Occurrences: 2

Context: ...0, 2, 1)         o_transpose = (2, 0, 1)          q_weight_matrices = llm_attention_q_einsum[i].transpose(*q_transpos...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `query_pre_attn_scalar`

Occurrences: 5

Context: ...tion_heads": 8,         "head_dim": 256,         "query_pre_attn_scalar": 256,     },     "9b": {         "num_positions"...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ... image token so we resize the model         model.resize_token_embeddings(config.text_config.vocab_size + 2, pad_shape)    ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...  model.save_pretrained(pytorch_dump_folder_path, safe_serialization=True)         processor.save_pretrained(pytorch_d...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...        model.to(DTYPES[precision])         model.save_pretrained(pytorch_dump_folder_path, safe_serialization=True...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `self_attn`

Occurrences: 12

Context: ...ct[f"vision_tower.vision_model.encoder.layers.{i}.self_attn.k_proj.weight"] = encoderblock_attention_0_key_ke...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...rs.utils import logging   device = "cpu"  logging.set_verbosity_info() logger = logging.get_logger(__name__)  # TODO a...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `slice_state_dict`

Occurrences: 2

Context: ...IGEMMA2_VARIANTS}")     return final_config   def slice_state_dict(state_dict, config):     # fmt: off     # patch e...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 80

Context: ...")     return final_config   def slice_state_dict(state_dict, config):     # fmt: off     # patch embeddings  ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `state_dict_transformers`

Occurrences: 3

Context: ...ta, precision=precision)         del data         state_dict_transformers = slice_state_dict(state_dict, config)         de...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...argument(         "--do_convert_weights", action="store_true", help="Whether or not to reload and convert the ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `sup_text_config`

Occurrences: 2

Context: ...trained("google/gemma-2-2b-it").to_dict()         sup_text_config = {             "model_type": "gemma2",          ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 22

Context: ...nfig["num_hidden_layers"]  # For generate         text_config = Gemma2Config.from_pretrained("google/gemma-2-2b...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ma2Config.from_pretrained("google/gemma-2-2b-it").to_dict()         sup_text_config = {             "model_...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...or,     SiglipImageProcessor, ) from transformers.tokenization_utils_base import AddedToken from transformers.utils import ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `tokenizer_id`

Occurrences: 2

Context: ...ion=precision)     if do_convert_weights:         tokenizer_id = "google/paligemma-3b-pt-224"  # same tokenizer ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `tokens_to_add`

Occurrences: 2

Context: ...<image>", normalized=False, special=True)         tokens_to_add = {"additional_special_tokens": [image_token]}   ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 13

Context: ...as jnp import ml_dtypes import numpy as np import torch  from transformers import (     AutoTokenizer,   ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...t ml_dtypes import numpy as np import torch  from transformers import (     AutoTokenizer,     Gemma2Config,    ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ...iGemmaProcessor,     SiglipImageProcessor, ) from transformers.tokenization_utils_base import AddedToken from transformers.utils import ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...rs.tokenization_utils_base import AddedToken from transformers.utils import logging   device = "cpu"  logging.set_verb...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ... state_dict[f"language_model.model.layers.{i}.mlp.up_proj.weight"] = up_proj_weight.transpose()         sta...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `up_proj_weight`

Occurrences: 2

Context: ...j.weight"] = gate_proj_weight.transpose()         up_proj_weight = llm_mlp_gating_einsum[i, 1]         state_dict[...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...n_tower.vision_model.encoder.layers.{i}.self_attn.v_proj.weight"] = encoderblock_attention_0_value_kernel[...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `v_proj_weight_reshaped`

Occurrences: 2

Context: ...ose(*v_transpose) # Shape: (4, 2304, 256)         v_proj_weight_reshaped = v_weight_matrices.reshape(             config.t...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `v_transpose`

Occurrences: 2

Context: ...(0, 2, 1)         k_transpose = (0, 2, 1)         v_transpose = (0, 2, 1)         o_transpose = (2, 0, 1)      ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `v_weight_matrices`

Occurrences: 2

Context: ...m_key_value_heads, hidden_size, head_dim)         v_weight_matrices = llm_attention_kv_einsum[i, 1].transpose(*v_tran...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `variant_config`

Occurrences: 12

Context: ...  image_size = int(variant.split("-")[1])         variant_config = VARIANT_CONFIGS[base_variant]         patch_siz...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `vision_config`

Occurrences: 16

Context: ...     text_config.update(sup_text_config)          vision_config = {             "num_positions": variant_config["...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `vision_model`

Occurrences: 21

Context: ...  # patch embeddings     state_dict["vision_tower.vision_model.embeddings.patch_embedding.weight"] = state_dict....

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `vision_tower`

Occurrences: 21

Context: ...# fmt: off     # patch embeddings     state_dict["vision_tower.vision_model.embeddings.patch_embedding.weight"] ...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `vision_use_head`

Occurrences: 1

Context: ...  "hidden_act": "gelu_pytorch_tanh",             "vision_use_head": False,         }         final_config = PaliGem...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...             "model_type": "gemma2",             "vocab_size": 257152,             "num_hidden_layers": varian...

[View in documentation](convert_paligemma2_weights_to_hf.py_docs.md)

