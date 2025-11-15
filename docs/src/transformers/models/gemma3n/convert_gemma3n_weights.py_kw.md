# Keywords: convert_gemma3n_weights.py

**File**: `src/transformers/models/gemma3n/convert_gemma3n_weights.py`
**Keywords extracted**: 248

---

## Keyword Index

### `AudioEncoder`

Occurrences: 1

Context: ...G_WINDOW_PATTERN = 5  _AUDIO_ENCODER_PARAMETER = "AudioEncoder/encoder" _AUDIO_ENCODER_CONFORMER = f"{_AUDIO_ENC...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `GemmaTokenizer`

Occurrences: 1

Context: ...e_pretrained(output_path)     logging.info("Saved GemmaTokenizer for %s to %s", variant, output_path)      feature...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `GemmaTokenizerFast`

Occurrences: 2

Context: ...  Gemma3nTextConfig,     Gemma3nVisionConfig,     GemmaTokenizerFast,     GenerationConfig,     SiglipImageProcessorFa...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ... Gemma3nVisionConfig,     GemmaTokenizerFast,     GenerationConfig,     SiglipImageProcessorFast, ) from transformer...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `Iterable`

Occurrences: 4

Context: ...n import os import re from collections.abc import Iterable, Mapping from typing import Any  import accelerat...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `Orbax`

Occurrences: 4

Context: ...icense.  r"""Utility to convert Gemma models from Orbax to HF Transformers checkpoint.  python src/transf...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `PILImageResampling`

Occurrences: 2

Context: ...essorFast, ) from transformers.image_utils import PILImageResampling   # ==== Internal Constants and Classes ====   _C...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `PyTreeCheckpointer`

Occurrences: 1

Context: ...converts it to HF tree."""     checkpointer = obc.PyTreeCheckpointer()     ckpt = checkpointer.restore(checkpoint_path...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `SafeTensors`

Occurrences: 1

Context: ...     logging.info(         "Saved Gemma 3 (%s) to SafeTensors in %s using %s",         variant,         output_...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `SentencePiece`

Occurrences: 1

Context: ...er_path",     default=None,     help="Path to the SentencePiece model file.",     required=True, )  _VARIANT = fl...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `SiglipImageProcessorFast`

Occurrences: 2

Context: ...    GemmaTokenizerFast,     GenerationConfig,     SiglipImageProcessorFast, ) from transformers.image_utils import PILImageR...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...!= (cwl := len(converted_weights)):         raise ValueError(             "The `converted_paths` and `converte...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `absl`

Occurrences: 1

Context: ... import numpy as np import torch import tree from absl import app, flags, logging from orbax import chec...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ... Iterable, Mapping from typing import Any  import accelerate import numpy as np import torch import tree from ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `activation_sparsity_pattern`

Occurrences: 1

Context: ... 4,             num_hidden_layers=30,             activation_sparsity_pattern=(0.95,) * 10 + (0.0,) * 20,             num_kv_sh...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ...nizerFast(         _TOKENIZER_PATH.value,         add_bos_token=True,         extra_special_tokens={             ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...    {{ '<end_of_turn>\n' }} {%- endfor -%} {%- if add_generation_prompt -%}     {{'<start_of_turn>model\n'}} {%- endif -%...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `altup_coef_clip`

Occurrences: 2

Context: ....transpose(),                             -config.altup_coef_clip,                             config.altup_coef_cl...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `altup_num_inputs`

Occurrences: 2

Context: ...                            matrix.reshape(config.altup_num_inputs, config.altup_num_inputs**2).transpose(),        ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `altup_path`

Occurrences: 6

Context: ...              if "altup" in path:                 altup_path = f"{base_path}.altup"                  if param ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `altup_projection_`

Occurrences: 1

Context: ...ANSFORMER_ALTUP_PROJ = f"{_TRANSFORMER_PARAMETER}/altup_projection_" _TRANSFORMER_ALTUP_UNEMB = f"{_TRANSFORMER_PARAM...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `altup_projections`

Occurrences: 1

Context: ... = int(path[-1])         converted_paths.append(f"altup_projections.{index}.weight")         converted_weights.append...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `altup_unembed_projection_`

Occurrences: 1

Context: ...NSFORMER_ALTUP_UNEMB = f"{_TRANSFORMER_PARAMETER}/altup_unembed_projection_" _TRANSFORMER_DECODER_BLOCK = f"{_TRANSFORMER_PAR...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `altup_unembed_projections`

Occurrences: 1

Context: ... = int(path[-1])         converted_paths.append(f"altup_unembed_projections.{index}.weight")         converted_weights.append...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `attention_type_`

Occurrences: 1

Context: ...BLOCK = f"{_TRANSFORMER_PARAMETER}/stacked_layers/attention_type_" _TRANSFORMER_DECODER_BLOCK_LEN = len(_TRANSFORME...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `attention_type_index`

Occurrences: 2

Context: ...h.startswith(_TRANSFORMER_DECODER_BLOCK):         attention_type_index = int(path[_TRANSFORMER_DECODER_BLOCK_LEN])      ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `attn_vec_einsum`

Occurrences: 1

Context: ...pend(matrix)             elif path.endswith("attn/attn_vec_einsum"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `audio_config`

Occurrences: 9

Context: ...     vision_config=Gemma3nVisionConfig(),         audio_config=Gemma3nAudioConfig(),     ),     _VARIANT_GEMMA_3...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `audio_dtype`

Occurrences: 1

Context: ...====  _AUDIO_DTYPE = flags.DEFINE_enum(     name="audio_dtype",     default="bfloat16",     help="The floating ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `audio_embedding_norm`

Occurrences: 1

Context: ...g.audio_config.dtype)         elif path.endswith("audio_embedding_norm"):             update_tree("model.embed_audio.har...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `audio_input_embedding_extra`

Occurrences: 1

Context: ...ree.flatten_with_path(ckpt):         if param == "audio_input_embedding_extra":             update_tree("model.embed_audio.embe...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `audio_input_projection`

Occurrences: 1

Context: ...g.audio_config.dtype)         elif path.endswith("audio_input_projection"):             update_tree("model.embed_audio.emb...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `audio_soft_embedding_norm`

Occurrences: 1

Context: ...g.audio_config.dtype)         elif path.endswith("audio_soft_embedding_norm"):             update_tree("model.embed_audio.sof...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `audio_soft_token`

Occurrences: 2

Context: ... item['type'] == 'audio' -%}                 {{ '<audio_soft_token>' }}             {%- elif item['type'] == 'image'...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `audio_token`

Occurrences: 1

Context: ..._of_image>",  # Should be ID=262_144             "audio_token": "<audio_soft_token>",  # Should be ID=262_273  ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `audio_tower`

Occurrences: 1

Context: ...aram, value):                 update_tree(f"model.audio_tower.{path}", weights, config.audio_config.dtype)     ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `base_path`

Occurrences: 21

Context: ...OW_PATTERN * i + attention_type_index             base_path = f"layers.{layer_idx}"              if "altup" i...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `block_adapter_`

Occurrences: 1

Context: ...NET_MQA = "block_group_mmqa_" _MOBILE_NET_MSFA = "block_adapter_" _MOBILE_NET_UIB = "block_group_uib_" _MOBILE_NET...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `block_group_fused_ib_`

Occurrences: 1

Context: ...T_CONV = "block_group_conv2d_" _MOBILE_NET_FIB = "block_group_fused_ib_" _MOBILE_NET_MQA = "block_group_mmqa_" _MOBILE_NE...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `block_group_mmqa_`

Occurrences: 1

Context: ..._FIB = "block_group_fused_ib_" _MOBILE_NET_MQA = "block_group_mmqa_" _MOBILE_NET_MSFA = "block_adapter_" _MOBILE_NET_...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `block_group_uib_`

Occurrences: 1

Context: ...LE_NET_MSFA = "block_adapter_" _MOBILE_NET_UIB = "block_group_uib_" _MOBILE_NET_UIB_HAS_DW_START = {     (1, 0),    ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `block_idx`

Occurrences: 5

Context: ...1)         idx = abs(int(match)) - 1          for block_idx, v in enumerate(_MOBILE_NET_TIMM_SUMMED_BLOCK_SIZ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `block_type`

Occurrences: 2

Context: ....ndarray]]:     def generate_base_path(path: str, block_type: str) -> tuple[str, tuple[int, int]]:         re_...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `boa_token`

Occurrences: 1

Context: ...oft_token>",  # Should be ID=262_273             "boa_token": "<start_of_audio>",  # Should be ID=256_000    ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `boi_token`

Occurrences: 1

Context: ...oft_token>",  # Should be ID=262_145             "boi_token": "<start_of_image>",  # Should be ID=255_999    ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `bos_token`

Occurrences: 1

Context: ...nstants and Classes ====   _CHAT_TEMPLATE = """{{ bos_token }} {%- if messages[0]['role'] == 'system' -%}    ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...token_id=config.text_config.pad_token_id,         bos_token_id=config.text_config.bos_token_id,         eos_toke...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...onfig.text_config.eos_token_id         ),         cache_implementation="hybrid",         temperature=1.0,         do_sam...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...     del state_tree      chat_template_kwargs = {"chat_template": _CHAT_TEMPLATE} if _INCLUDE_CHAT_TEMPLATE.value...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `chat_template_kwargs`

Occurrences: 3

Context: ...me__,     )     del model     del state_tree      chat_template_kwargs = {"chat_template": _CHAT_TEMPLATE} if _INCLUDE_C...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `checkpoint`

Occurrences: 5

Context: ...onvert Gemma models from Orbax to HF Transformers checkpoint.  python src/transformers/models/gemma3n/convert_...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `checkpoint_path`

Occurrences: 4

Context: ...HOME/tokenizers/gemma-3n-tokenizer.model" \     --checkpoint_path="$HOME/checkpoints/gemma-3n-orbax/" \     --outpu...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...nsors/" """  import json import os import re from collections.abc import Iterable, Mapping from typing import Any  ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `conf_num_hidden_layers`

Occurrences: 1

Context: ...ORMER):         assert weights.shape[0] == config.conf_num_hidden_layers          for i, matrix in enumerate(weights):    ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `conv_exp`

Occurrences: 1

Context: ...nd_conv" in path:             converted_path += ".conv_exp.weight"             converted_weight = weights.tr...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `conv_norm`

Occurrences: 2

Context: ...r.{i}.lconv1d"                  if path.endswith("conv_norm"):                     converted_paths.append(f"{...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `conv_pwl`

Occurrences: 1

Context: ... 1)         else:             converted_path += ".conv_pwl.weight"             converted_weight = weights.tr...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `conv_stem`

Occurrences: 3

Context: ... "Conv_0" in path:             converted_path = ("conv_stem.conv.weight", "conv_stem.conv.bias")             ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `convert`

Occurrences: 4

Context: ... # limitations under the License.  r"""Utility to convert Gemma models from Orbax to HF Transformers checkp...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `convert_audio_encoder_weights`

Occurrences: 2

Context: ... of the model.",     enum_values=_DTYPES, )   def convert_audio_encoder_weights(     config: Gemma3nAudioConfig,     path: str,  ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `convert_transformer_weights`

Occurrences: 2

Context: ...urn zip(converted_paths, converted_weights)   def convert_transformer_weights(     config: Gemma3nTextConfig,     path: str,   ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `convert_vision_weights`

Occurrences: 2

Context: ...urn zip(converted_paths, converted_weights)   def convert_vision_weights(     config: Gemma3nVisionConfig,     path: str, ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `converted_path`

Occurrences: 37

Context: ...path}")      if _MOBILE_NET_MSFA in path:         converted_path = "msfa"          if "ffn/Normalize_0" in path:  ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `converted_paths`

Occurrences: 60

Context: ...array, ) -> Iterable[tuple[str, np.ndarray]]:     converted_paths: list[str] = []     converted_weights: list[Any] ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `converted_weight`

Occurrences: 35

Context: ...erted_path += ".ffn.pw_exp.bn.weight"             converted_weight = weights         elif "ffn/Normalize_1" in path:...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `converted_weights`

Occurrences: 60

Context: ...darray]]:     converted_paths: list[str] = []     converted_weights: list[Any] = []      if path.startswith(_AUDIO_EN...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `correct_output_scale`

Occurrences: 2

Context: ..."{base_path}.altup"                  if param == "correct_output_scale":                     converted_paths.append(f"{a...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `correction_coefs`

Occurrences: 2

Context: ...hts.append(matrix)                 elif param == "correction_coefs":                     converted_paths.append(f"{a...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...    resample=PILImageResampling.BILINEAR,         do_normalize=False,     )     processor = Gemma3nProcessor(   ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...tation="hybrid",         temperature=1.0,         do_sample=True,         top_k=64,         top_p=0.95,     )...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `down_conv`

Occurrences: 2

Context: ...in path:             converted_path += ".attn.key.down_conv.weight"             converted_weight = weights.tr...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...         converted_paths.append(f"{base_path}.mlp.down_proj.weight")                 converted_weights.append...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `dw_mid`

Occurrences: 2

Context: ...alize_2" in path:             converted_path += ".dw_mid.bn.weight" if has_dw_mid else ".pw_proj.bn.weight...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `dw_start`

Occurrences: 2

Context: ...alize_0" in path:             converted_path += ".dw_start.bn.weight" if has_dw_start else ".pw_exp.bn.weigh...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `embed_audio`

Occurrences: 4

Context: ..._embedding_extra":             update_tree("model.embed_audio.embedding.weight", value, config.audio_config.dty...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...t_embedding":             converted_paths.append("embed_tokens.weight")             # Gemma 3n model doesn't hav...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `embed_tokens_per_layer`

Occurrences: 1

Context: ..._embeddings":             converted_paths.append("embed_tokens_per_layer.weight")             converted_weights.append(   ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `embed_vision`

Occurrences: 4

Context: ..._embedding_extra":             update_tree("model.embed_vision.embedding.weight", value, config.vision_config.dt...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `embedding_projection`

Occurrences: 2

Context: ...ion"):             update_tree("model.embed_audio.embedding_projection.weight", value.transpose(), config.audio_config.d...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `end_of_audio`

Occurrences: 1

Context: ...# Should be ID=256_000             "eoa_token": "<end_of_audio>",  # Should be ID=262_272         },         **c...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `end_of_image`

Occurrences: 1

Context: ...# Should be ID=255_999             "eoi_token": "<end_of_image>",  # Should be ID=262_144             "audio_tok...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `end_of_turn`

Occurrences: 2

Context: ...alid content type") }}     {%- endif -%}     {{ '<end_of_turn>\n' }} {%- endfor -%} {%- if add_generation_promp...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `enum_values`

Occurrences: 4

Context: ...g point precision (aka dtype) of the model.",     enum_values=_DTYPES, )  _CHECKPOINT_PATH = flags.DEFINE_strin...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `eoa_token`

Occurrences: 1

Context: ..._of_audio>",  # Should be ID=256_000             "eoa_token": "<end_of_audio>",  # Should be ID=262_272      ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ..._of_image>",  # Should be ID=255_999             "eoi_token": "<end_of_image>",  # Should be ID=262_144      ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ..._of_turn>" as generation stoppers.         config.eos_token_id = [1, 106]      logging.info(         "Converting...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `expand_conv`

Occurrences: 1

Context: ...         converted_weight = weights         elif "expand_conv" in path:             converted_path += ".conv_ex...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `extra_special_tokens`

Occurrences: 1

Context: ...R_PATH.value,         add_bos_token=True,         extra_special_tokens={             "image_token": "<image_soft_token>"...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `feature_extractor`

Occurrences: 6

Context: ...kenizer for %s to %s", variant, output_path)      feature_extractor = Gemma3nAudioFeatureExtractor()     image_proces...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `feature_extractor_config`

Occurrences: 2

Context: ...fig.json file, so we do that explicitly here.     feature_extractor_config = json.loads(feature_extractor.to_json_string()) ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `fflayer_end`

Occurrences: 1

Context: ... i, matrix in enumerate(weights):             if "fflayer_end" in path:                 base = f"conformer.{i}....

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `fflayer_start`

Occurrences: 1

Context: ...onverted_weights.append(matrix)             elif "fflayer_start" in path:                 base = f"conformer.{i}....

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `ffw_layer_end`

Occurrences: 1

Context: ..." in path:                 base = f"conformer.{i}.ffw_layer_end"                  if path.endswith("ffn_layer1"):...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `ffw_layer_start`

Occurrences: 1

Context: ..." in path:                 base = f"conformer.{i}.ffw_layer_start"                  if path.endswith("ffn_layer1"):...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `final_ln`

Occurrences: 1

Context: ...ts.append(matrix)             elif path.endswith("final_ln"):                 converted_paths.append(f"confo...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `final_norm`

Occurrences: 1

Context: .../embedder" _TRANSFORMER_FINAL_NORM = "transformer/final_norm" _TRANSFORMER_POST_TRAINING_PREFIX = "rlx_network...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `first_user_prefix`

Occurrences: 4

Context: ...sages[0]['content'] is string -%}         {%- set first_user_prefix = messages[0]['content'] + '\n\n' -%}     {%- els...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `flatten_with_path`

Occurrences: 1

Context: ...          )      for (path, param), value in tree.flatten_with_path(ckpt):         if param == "audio_input_embedding...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...rch.dtype) -> None:         hf_tree[path] = torch.from_numpy(weights.astype("float32")).type(target_dtype)    ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...EFIX)  # _MOBILE_NET_CONFIG = Gemma3nVisionConfig.from_pretrained("")  _MOBILE_NET_PREFIX = "mobilenet" _MOBILE_NET...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...        converted_paths.extend([f"{base_path}.mlp.gate_proj.weight", f"{base_path}.mlp.up_proj.weight"])     ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `gate_proj_weight`

Occurrences: 2

Context: ...{base_path}.mlp.up_proj.weight"])                 gate_proj_weight, up_proj_weight = matrix                 converte...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `gating_einsum`

Occurrences: 1

Context: ....transpose())             elif path.endswith("mlp/gating_einsum"):                 converted_paths.extend([f"{bas...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `generate_base_path`

Occurrences: 4

Context: ...y, ) -> Iterable[tuple[str, np.ndarray]]:     def generate_base_path(path: str, block_type: str) -> tuple[str, tuple[i...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `generation_config`

Occurrences: 2

Context: ...actor, image_processor, processor, tokenizer      generation_config = GenerationConfig(         pad_token_id=config.t...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `hard_embedding_norm`

Occurrences: 2

Context: ...orm"):             update_tree("model.embed_audio.hard_embedding_norm.weight", value, config.audio_config.dtype)       ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `has_dw_mid`

Occurrences: 2

Context: ...= idx_key in _MOBILE_NET_UIB_HAS_DW_START         has_dw_mid = idx_key in _MOBILE_NET_UIB_HAS_DW_MID          ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `has_dw_start`

Occurrences: 3

Context: ...enerate_base_path(path, _MOBILE_NET_UIB)          has_dw_start = idx_key in _MOBILE_NET_UIB_HAS_DW_START        ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `head_dim`

Occurrences: 3

Context: ....hidden_size, config.num_attention_heads * config.head_dim)                 )             elif path.endswith...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `hf_tree`

Occurrences: 5

Context: ... ckpt = checkpointer.restore(checkpoint_path)     hf_tree: dict[str, torch.Tensor] = {}      def update_tre...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `hidden_size`

Occurrences: 11

Context: ...   [                             m.reshape(config.hidden_size, config.hidden_size).transpose()                 ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `hidden_size_per_layer_input`

Occurrences: 2

Context: ...er_layer_input, config.num_hidden_layers * config.hidden_size_per_layer_input                 )             )     elif path.sta...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `idx_key`

Occurrences: 3

Context: ... _MOBILE_NET_UIB in path:         converted_path, idx_key = generate_base_path(path, _MOBILE_NET_UIB)      ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...cessorFast(         image_seq_length=256,         image_mean=(0.5,) * 3,         image_std=(0.5,) * 3,        ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ...re_extractor = Gemma3nAudioFeatureExtractor()     image_processor = SiglipImageProcessorFast(         image_seq_len...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `image_processor_config`

Occurrences: 2

Context: ...son.loads(feature_extractor.to_json_string())     image_processor_config = json.loads(image_processor.to_json_string())   ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `image_seq_length`

Occurrences: 1

Context: ...age_processor = SiglipImageProcessorFast(         image_seq_length=256,         image_mean=(0.5,) * 3,         image...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `image_soft_token`

Occurrences: 2

Context: ... item['type'] == 'image' -%}                 {{ '<image_soft_token>' }}             {%- elif item['type'] == 'text' ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ength=256,         image_mean=(0.5,) * 3,         image_std=(0.5,) * 3,         size={"height": 768, "width":...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...True,         extra_special_tokens={             "image_token": "<image_soft_token>",  # Should be ID=262_145  ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...    SiglipImageProcessorFast, ) from transformers.image_utils import PILImageResampling   # ==== Internal Const...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `include_chat_template`

Occurrences: 1

Context: ...LUDE_CHAT_TEMPLATE = flags.DEFINE_bool(     name="include_chat_template", default=False, help="If true, will save the def...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `init_empty_weights`

Occurrences: 1

Context: ... to Hugging Face.", variant)      with accelerate.init_empty_weights():         model = Gemma3nForConditionalGeneratio...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `input_embedding`

Occurrences: 1

Context: ...th == _TRANSFORMER_EMBEDDER:         if param == "input_embedding":             converted_paths.append("embed_token...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...             converted_paths.append(f"{base_path}.input_layernorm.weight")                 converted_weights.append...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `input_path`

Occurrences: 1

Context: ...orch.Tensor]:     """Loads Orbax checkpoint from `input_path` and converts it to HF tree."""     checkpointer ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `input_proj`

Occurrences: 1

Context: ...h(_AUDIO_ENCODER_SSCP):         if path.endswith("input_proj"):             converted_paths.append("subsample_...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `input_proj_linear`

Occurrences: 1

Context: ...converted_paths.append("subsample_conv_projection.input_proj_linear.weight")             converted_weights.append(   ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...       text_config=Gemma3nTextConfig(             intermediate_size=2048 * 4,             num_hidden_layers=30,      ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `json`

Occurrences: 8

Context: ...ME/checkpoints/gemma-3n-safetensors/" """  import json import os import re from collections.abc import I...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `k_norm`

Occurrences: 1

Context: ...   converted_paths.append(f"{base_path}.self_attn.k_norm.weight")                 converted_weights.append...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...     [f"{base}.attn.q_proj.weight", f"{base}.attn.k_proj.weight", f"{base}.attn.v_proj.weight"]           ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `k_proj_weights`

Occurrences: 2

Context: ...              ]                 )                 k_proj_weights, v_proj_weights = matrix.transpose(0, 2, 1, 3)   ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `key_dwconv`

Occurrences: 1

Context: ...         converted_weight = weights         elif "key_dwconv" in path:             converted_path += ".attn.ke...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `key_norm`

Occurrences: 1

Context: ...pend(matrix)             elif path.endswith("attn/key_norm"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `key_proj`

Occurrences: 1

Context: ...ght = weights.transpose(3, 2, 0, 1)         elif "key_proj" in path:             converted_path += ".attn.ke...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `kv_einsum`

Occurrences: 1

Context: ...           )             elif path.endswith("attn/kv_einsum"):                 converted_paths.extend(       ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `kv_proj_shape`

Occurrences: 3

Context: ...ts = matrix.transpose(0, 2, 1, 3)                 kv_proj_shape = (config.hidden_size, config.num_key_value_heads...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `language_model`

Occurrences: 2

Context: ...aram, value):                 update_tree(f"model.language_model.{path}", weights, config.text_config.dtype)      ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `laurel_block`

Occurrences: 2

Context: ...ts.append(matrix)             elif path.endswith("laurel_block/linear_left"):                 converted_paths.ap...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `layer_idx`

Occurrences: 5

Context: ... for i, matrix in enumerate(weights):             layer_idx = _SLIDING_WINDOW_PATTERN * i + attention_type_in...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `layer_scale`

Occurrences: 2

Context: ...Scale_0" in path:             converted_path += ".layer_scale.gamma"             converted_weight = weights    ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `linear_end`

Occurrences: 2

Context: ....transpose())                 elif path.endswith("linear_end"):                     converted_paths.append(f"{...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `linear_left`

Occurrences: 2

Context: ...rix)             elif path.endswith("laurel_block/linear_left"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `linear_right`

Occurrences: 2

Context: ...e())             elif path.endswith("laurel_block/linear_right"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `linear_start`

Occurrences: 2

Context: ....transpose())                 elif path.endswith("linear_start"):                     converted_paths.append(f"{...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...weights, config.audio_config.dtype)      hf_tree["lm_head.weight"] = hf_tree["model.language_model.embed_to...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...orConditionalGeneration(config=config)      model.load_state_dict(state_tree, assign=True, strict=True)     logging...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `loop_messages`

Occurrences: 3

Context: ...text'] + '\n\n' -%}     {%- endif -%}     {%- set loop_messages = messages[1:] -%} {%- else -%}     {%- set first...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `middle_dwconv`

Occurrences: 1

Context: ...ights.transpose()[:, :, None, None]         elif "middle_dwconv" in path:             converted_path += ".dw_mid....

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `mm_hard_embedding_norm`

Occurrences: 1

Context: ....vision_config.dtype)         elif path.endswith("mm_hard_embedding_norm"):             update_tree("model.embed_vision.ha...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `mm_input_embedding_extra`

Occurrences: 1

Context: ...config.audio_config.dtype)         elif param == "mm_input_embedding_extra":             update_tree("model.embed_vision.emb...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `mm_input_projection`

Occurrences: 1

Context: ....vision_config.dtype)         elif path.endswith("mm_input_projection"):             update_tree(                 "mode...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `mm_soft_embedding_norm`

Occurrences: 1

Context: ...g.dtype             )         elif path.endswith("mm_soft_embedding_norm"):             update_tree("model.embed_vision.so...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `mobilenet_prefix_idx`

Occurrences: 2

Context: ...     elif _MOBILE_NET_PREFIX in path:             mobilenet_prefix_idx = path.index(_MOBILE_NET_PREFIX)             path...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `modality_router`

Occurrences: 2

Context: ...             )                  if path.endswith("modality_router"):                     converted_paths.append(f"{...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...ad_token_id, config.pad_token_id + 1)             new_embeddings = np.repeat(pre_expansion_embeddings[pad_token_sl...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...spose(2, 0, 1).reshape(config.hidden_size, config.num_attention_heads * config.head_dim)                 )             ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...          intermediate_size=2048 * 4,             num_hidden_layers=30,             activation_sparsity_pattern=(0.95...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...      kv_proj_shape = (config.hidden_size, config.num_key_value_heads * config.head_dim)                 converted_weig...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `num_kv_shared_layers`

Occurrences: 1

Context: ...y_pattern=(0.95,) * 10 + (0.0,) * 20,             num_kv_shared_layers=10,         ),         vision_config=Gemma3nVisio...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... from typing import Any  import accelerate import numpy as np import torch import tree from absl import a...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...   converted_paths.append(f"{base_path}.self_attn.o_proj.weight")                 converted_weights.append...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `orbax`

Occurrences: 2

Context: ...    --checkpoint_path="$HOME/checkpoints/gemma-3n-orbax/" \     --output_path="$HOME/checkpoints/gemma-3n...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `output_path`

Occurrences: 12

Context: ..._path="$HOME/checkpoints/gemma-3n-orbax/" \     --output_path="$HOME/checkpoints/gemma-3n-safetensors/" """  im...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `output_proj`

Occurrences: 1

Context: ...ights.transpose()[:, :, None, None]         elif "output_proj" in path:             converted_path += ".attn.ou...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...eights             pad_token_slice = slice(config.pad_token_id, config.pad_token_id + 1)             new_embeddi...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pad_token_slice`

Occurrences: 2

Context: ...   pre_expansion_embeddings = weights             pad_token_slice = slice(config.pad_token_id, config.pad_token_id ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `per_dim_scale`

Occurrences: 2

Context: ...rmer.{i}.attention"                  if param == "per_dim_scale":                     converted_paths.append(f"{b...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `per_layer_embeddings`

Occurrences: 1

Context: ...ed_weights.append(weights)         elif param == "per_layer_embeddings":             converted_paths.append("embed_token...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `per_layer_input_gate`

Occurrences: 2

Context: ...trix.transpose())             elif path.endswith("per_layer_input_gate"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `per_layer_model_projection`

Occurrences: 2

Context: ...l norms and projections         if path.endswith("per_layer_model_projection"):             converted_paths.append("per_layer_...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `per_layer_projection`

Occurrences: 2

Context: ...trix.transpose())             elif path.endswith("per_layer_projection"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `per_layer_projection_norm`

Occurrences: 2

Context: ...spose()             )         elif path.endswith("per_layer_projection_norm"):             converted_paths.append("per_layer_...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `policy_network`

Occurrences: 1

Context: ..._TRANSFORMER_POST_TRAINING_PREFIX = "rlx_networks/policy_network/" _TRANSFORMER_POST_TRAINING_PREFIX_LEN = len(_TR...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pos_proj`

Occurrences: 2

Context: ...            )                 elif path.endswith("pos_proj"):                     converted_paths.append(f"{...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `post_attention_layernorm`

Occurrences: 1

Context: ...             converted_paths.append(f"{base_path}.post_attention_layernorm.weight")                 converted_weights.append...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `post_attention_norm`

Occurrences: 1

Context: ...trix.transpose())             elif path.endswith("post_attention_norm"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `post_feedforward_layernorm`

Occurrences: 1

Context: ...             converted_paths.append(f"{base_path}.post_feedforward_layernorm.weight")                 converted_weights.append...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `post_ffw_norm`

Occurrences: 1

Context: ...ts.append(matrix)             elif path.endswith("post_ffw_norm"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `post_laurel_norm`

Occurrences: 2

Context: ...ts.append(matrix)             elif path.endswith("post_laurel_norm"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `post_layer_norm`

Occurrences: 4

Context: ....transpose())                 elif path.endswith("post_layer_norm"):                     converted_paths.append(f"{...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `post_norm`

Occurrences: 2

Context: ...hidden_size))                 elif path.endswith("post_norm"):                     converted_paths.append(f"{...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `post_per_layer_input_norm`

Occurrences: 2

Context: ...ts.append(matrix)             elif path.endswith("post_per_layer_input_norm"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pre_attention_norm`

Occurrences: 1

Context: ...ts.append(matrix)             elif path.endswith("pre_attention_norm"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pre_attn_norm`

Occurrences: 1

Context: ...                  converted_paths.append(f"{base}.pre_attn_norm.weight")                     converted_weights.ap...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pre_expansion_embeddings`

Occurrences: 3

Context: ...ze to avoid bugs observed with Mllama             pre_expansion_embeddings = weights             pad_token_slice = slice(con...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pre_feedforward_layernorm`

Occurrences: 1

Context: ...             converted_paths.append(f"{base_path}.pre_feedforward_layernorm.weight")                 converted_weights.append...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pre_ffw_norm`

Occurrences: 1

Context: ...ts.append(matrix)             elif path.endswith("pre_ffw_norm"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pre_layer_norm`

Occurrences: 5

Context: ...ppend(matrix)                 elif path.endswith("pre_layer_norm"):                     converted_paths.append(f"{...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pre_norm`

Occurrences: 1

Context: ...ppend(matrix)                 elif path.endswith("pre_norm"):                     converted_paths.append(f"{...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `prediction_coefs`

Occurrences: 2

Context: ...atrix.transpose())                 elif param == "prediction_coefs":                     converted_paths.append(f"{a...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `preprocessor_config`

Occurrences: 6

Context: ...r and image_processor both use the same filename, preprocessor_config.json, when saved to     # disk, but the files are...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pw_exp`

Occurrences: 5

Context: ...e_0" in path:             converted_path += ".ffn.pw_exp.bn.weight"             converted_weight = weights...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `pw_proj`

Occurrences: 6

Context: ...e_1" in path:             converted_path += ".ffn.pw_proj.bn.weight"             converted_weight = weights...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `q_einsum`

Occurrences: 1

Context: ...           )             elif path.endswith("attn/q_einsum"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `q_norm`

Occurrences: 1

Context: ...   converted_paths.append(f"{base_path}.self_attn.q_norm.weight")                 converted_weights.append...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...hs.extend(                         [f"{base}.attn.q_proj.weight", f"{base}.attn.k_proj.weight", f"{base}.a...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `query_key_value_projection`

Occurrences: 1

Context: ...append(matrix)                  if path.endswith("query_key_value_projection"):                     converted_paths.extend(   ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `query_norm`

Occurrences: 1

Context: ...           )             elif path.endswith("attn/query_norm"):                 converted_paths.append(f"{base...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `query_proj`

Occurrences: 1

Context: ...ights.transpose()[:, :, None, None]         elif "query_proj" in path:             converted_path += ".attn.qu...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `raise_exception`

Occurrences: 2

Context: ... 'user') != (loop.index0 % 2 == 0) -%}         {{ raise_exception("Conversation roles must alternate user/assistant...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `re_pattern`

Occurrences: 2

Context: ...:         re_str = rf"{block_type}(\d+)/"         re_pattern = re.compile(re_str)         match = re.search(re...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `re_str`

Occurrences: 2

Context: ...ype: str) -> tuple[str, tuple[int, int]]:         re_str = rf"{block_type}(\d+)/"         re_pattern = re....

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `relative_position_embedding`

Occurrences: 1

Context: ...             converted_paths.append(f"{base}.attn.relative_position_embedding.pos_proj.weight")                     converted_w...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `rlx_networks`

Occurrences: 1

Context: .../final_norm" _TRANSFORMER_POST_TRAINING_PREFIX = "rlx_networks/policy_network/" _TRANSFORMER_POST_TRAINING_PREFI...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `router_norm`

Occurrences: 1

Context: ...            converted_paths.append(f"{altup_path}.router_norm.weight")                     converted_weights.ap...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `router_norm_layer`

Occurrences: 1

Context: ....transpose())                 elif path.endswith("router_norm_layer"):                     converted_paths.append(f"{...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...ve_pretrained(output_path, state_dict=state_tree, safe_serialization=True)     logging.info(         "Saved Gemma 3 (%...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `save_pretrained`

Occurrences: 5

Context: ...nt,         type(model).__name__,     )     model.save_pretrained(output_path, state_dict=state_tree, safe_serializ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...             converted_paths.append(f"{base_path}.self_attn.o_proj.weight")                 converted_weights...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `soft_embedding_norm`

Occurrences: 2

Context: ...orm"):             update_tree("model.embed_audio.soft_embedding_norm.weight", value, config.audio_config.dtype)       ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...r.write(json.dumps(preprocessor_config, indent=2, sort_keys=True) + "\n")      logging.info("Saved joint prep...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `sscp_conv_channel_size`

Occurrences: 1

Context: ...spose(2, 0, 1).reshape(config.hidden_size, config.sscp_conv_channel_size[1] ** 2)             )         elif "norm_" in pa...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `stacked_layers`

Occurrences: 2

Context: ...ONFORMER = f"{_AUDIO_ENCODER_PARAMETER}/conformer/stacked_layers" _AUDIO_ENCODER_SSCP = f"{_AUDIO_ENCODER_PARAMETE...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `start_dwconv`

Occurrences: 1

Context: ...ights.transpose()[:, :, None, None]         elif "start_dwconv" in path:             converted_path += ".dw_star...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `start_of_audio`

Occurrences: 1

Context: ...# Should be ID=262_273             "boa_token": "<start_of_audio>",  # Should be ID=256_000             "eoa_token...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `start_of_image`

Occurrences: 1

Context: ...# Should be ID=262_145             "boi_token": "<start_of_image>",  # Should be ID=255_999             "eoi_token...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `start_of_turn`

Occurrences: 2

Context: ... = message['role'] -%}     {%- endif -%}     {{ '<start_of_turn>' + role + '\n' + (first_user_prefix if loop.firs...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `state_dict`

Occurrences: 1

Context: ...e__,     )     model.save_pretrained(output_path, state_dict=state_tree, safe_serialization=True)     logging....

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `state_tree`

Occurrences: 4

Context: ...YPE.value,         _VISION_DTYPE.value,     )     state_tree = convert(_CHECKPOINT_PATH.value, config)     log...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `subsample_conv_projection`

Occurrences: 3

Context: ...input_proj"):             converted_paths.append("subsample_conv_projection.input_proj_linear.weight")             converted_...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `target_dtype`

Occurrences: 3

Context: ...  def update_tree(path: str, weights: np.ndarray, target_dtype: torch.dtype) -> None:         hf_tree[path] = to...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `text_config`

Occurrences: 9

Context: ...{     _VARIANT_GEMMA_3_2B: Gemma3nConfig(         text_config=Gemma3nTextConfig(             intermediate_size=...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `text_dtype`

Occurrences: 1

Context: ..._TRANSFORMER_DTYPE = flags.DEFINE_enum(     name="text_dtype",     default="bfloat16",     help="The floating ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `timm_model`

Occurrences: 1

Context: ...                 update_tree(f"model.vision_tower.timm_model.{path}", weights, config.vision_config.dtype)    ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `to_json_string`

Occurrences: 2

Context: ...e_extractor_config = json.loads(feature_extractor.to_json_string())     image_processor_config = json.loads(image_...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `tokenizer_path`

Occurrences: 2

Context: ..._weights.py \     --variant='gemma3n_e4b' \     --tokenizer_path="$HOME/tokenizers/gemma-3n-tokenizer.model" \    ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `top_k`

Occurrences: 1

Context: ... temperature=1.0,         do_sample=True,         top_k=64,         top_p=0.95,     )     generation_conf...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...        do_sample=True,         top_k=64,         top_p=0.95,     )     generation_config.save_pretrained...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `torch`

Occurrences: 8

Context: ... Any  import accelerate import numpy as np import torch import tree from absl import app, flags, logging ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `trans_atten`

Occurrences: 1

Context: ...onverted_weights.append(matrix)             elif "trans_atten" in path:                 base = f"conformer.{i}....

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... Orbax to HF Transformers checkpoint.  python src/transformers/models/gemma3n/convert_gemma3n_weights.py \     -...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `transformers.image_utils`

Occurrences: 1

Context: ...ationConfig,     SiglipImageProcessorFast, ) from transformers.image_utils import PILImageResampling   # ==== Internal Const...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `tree`

Occurrences: 4

Context: ...accelerate import numpy as np import torch import tree from absl import app, flags, logging from orbax i...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rom collections.abc import Iterable, Mapping from typing import Any  import accelerate import numpy as np ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ...se_path}.mlp.gate_proj.weight", f"{base_path}.mlp.up_proj.weight"])                 gate_proj_weight, up_pr...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `up_proj_weight`

Occurrences: 2

Context: ..._proj.weight"])                 gate_proj_weight, up_proj_weight = matrix                 converted_weights.extend...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `update_tree`

Occurrences: 12

Context: ...   hf_tree: dict[str, torch.Tensor] = {}      def update_tree(path: str, weights: np.ndarray, target_dtype: tor...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ght", f"{base}.attn.k_proj.weight", f"{base}.attn.v_proj.weight"]                     )                   ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `v_proj_weights`

Occurrences: 2

Context: ...                )                 k_proj_weights, v_proj_weights = matrix.transpose(0, 2, 1, 3)                 kv...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `value_dwconv`

Occurrences: 1

Context: ...ights.transpose()[:, :, None, None]         elif "value_dwconv" in path:             converted_path += ".attn.va...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `value_proj`

Occurrences: 1

Context: ...ght = weights.transpose(3, 2, 0, 1)         elif "value_proj" in path:             converted_path += ".attn.va...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `vision_config`

Occurrences: 9

Context: ...      num_kv_shared_layers=10,         ),         vision_config=Gemma3nVisionConfig(),         audio_config=Gemma...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `vision_dtype`

Occurrences: 1

Context: ..., )  _VISION_DTYPE = flags.DEFINE_enum(     name="vision_dtype",     default="bfloat16",     help="The floating ...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `vision_tower`

Occurrences: 1

Context: ...aram, value):                 update_tree(f"model.vision_tower.timm_model.{path}", weights, config.vision_config...

[View in documentation](convert_gemma3n_weights.py_docs.md)

### `vocab_size_per_layer_input`

Occurrences: 1

Context: ...      weights.reshape(                     config.vocab_size_per_layer_input, config.num_hidden_layers * config.hidden_size_pe...

[View in documentation](convert_gemma3n_weights.py_docs.md)

