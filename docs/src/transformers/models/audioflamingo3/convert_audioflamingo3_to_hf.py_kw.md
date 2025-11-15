# Keywords: convert_audioflamingo3_to_hf.py

**File**: `src/transformers/models/audioflamingo3/convert_audioflamingo3_to_hf.py`
**Keywords extracted**: 86

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...tory. """   def main() -> None:     ap = argparse.ArgumentParser(description="Convert AudioFlamingo3 to Hugging Fa...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `AudioFlamingo`

Occurrences: 1

Context: ...sage ==================  1) Download the original AudioFlamingo-3 weights from NVIDIA (requires Git LFS):  ``` gi...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ionalGeneration,     AudioFlamingo3Processor,     AutoTokenizer,     GenerationConfig,     Qwen2Config,     Whisp...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `FileExistsError`

Occurrences: 1

Context: ...resolve()     if dst_root.exists():         raise FileExistsError(f"Destination already exists: {dst_root}")      p...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `FileNotFoundError`

Occurrences: 3

Context: ...n(p: Path):     if not p.is_file():         raise FileNotFoundError(f"Missing JSON: {p}")     with p.open("r", encodi...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...  AudioFlamingo3Processor,     AutoTokenizer,     GenerationConfig,     Qwen2Config,     WhisperFeatureExtractor, ) ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2025 NVIDIA CORPORATION and the HuggingFace Inc. team. All rights # reserved. # # Licensed un...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `NVIDIA`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2025 NVIDIA CORPORATION and the HuggingFace Inc. team. All ri...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `Path`

Occurrences: 11

Context: ...ollections import defaultdict from pathlib import Path from typing import Any  import torch from safeten...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...         mk = load_res.missing_keys         raise ValueError(f"Missing keys when loading: {mk[:10]}{' ...' if ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 2

Context: ...nizer,     GenerationConfig,     Qwen2Config,     WhisperFeatureExtractor, )   logger = logging.getLogger(__name__) logging...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `__future__`

Occurrences: 1

Context: ...s into a Hugging Face repository layout."""  from __future__ import annotations  import argparse import json i...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `_load_json`

Occurrences: 2

Context: ....INFO, format="%(levelname)s: %(message)s")   def _load_json(p: Path):     if not p.is_file():         raise F...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `_resolve_component_dir`

Occurrences: 2

Context: ...d_mm_projector": "multi_modal_projector", }   def _resolve_component_dir(dirpath: Path):     if not dirpath.is_dir():     ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...t AudioFlamingo3 to Hugging Face format.")     ap.add_argument("--src_dir", required=True, help="Source model ro...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...+ '\\n' }}"         "{% endfor %}"         "{% if add_generation_prompt %}"             "{{ '<|im_start|>assistant\\n' }}...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `annotations`

Occurrences: 1

Context: ...ace repository layout."""  from __future__ import annotations  import argparse import json import logging from ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...t."""  from __future__ import annotations  import argparse import json import logging from collections impor...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `audio_token_id`

Occurrences: 1

Context: ...g = AudioFlamingo3Config(text_config=text_config, audio_token_id=tok.get_vocab()["<sound>"])     model = AudioFlam...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `audio_tower`

Occurrences: 1

Context: ...     "llm": "language_model",     "sound_tower": "audio_tower",     "sound_mm_projector": "multi_modal_projecto...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...tokenizer      text_config = Qwen2Config(         bos_token_id=tok.bos_token_id,         eos_token_id=tok.eos_to...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `by_shard`

Occurrences: 3

Context: ...= _load_json(idx).get("weight_map") or {}         by_shard: dict[str, list[str]] = defaultdict(list)        ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...nizer=AutoTokenizer.from_pretrained(str(llm_dir), chat_template=tokenizer_chat_template, use_fast=True),         ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `collections`

Occurrences: 1

Context: ...  import argparse import json import logging from collections import defaultdict from pathlib import Path from ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...mport json import logging from collections import defaultdict from pathlib import Path from typing import Any  ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `dst_dir`

Occurrences: 4

Context: ...go3_to_hf.py \   --src_dir audio-flamingo-3 \   --dst_dir audio-flamingo-3-hf ```  3) Convert and push dire...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `dst_root`

Occurrences: 9

Context: ...son.load(f)   def write_processor(src_root: Path, dst_root: Path):     llm_dir = src_root / "llm"      # fmt...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...g(         bos_token_id=tok.bos_token_id,         eos_token_id=tok.eos_token_id,         pad_token_id=tok.pad_to...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...     processor = AudioFlamingo3Processor(         feature_extractor=WhisperFeatureExtractor(feature_size=128, return_...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...        feature_extractor=WhisperFeatureExtractor(feature_size=128, return_attention_mask=True),         tokeniz...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...ntion_mask=True),         tokenizer=AutoTokenizer.from_pretrained(str(llm_dir), chat_template=tokenizer_chat_templa...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `generation_config`

Occurrences: 3

Context: ... {uk[:10]}{' ...' if len(uk) > 10 else ''}")      generation_config = GenerationConfig(         bos_token_id=tok.bos_...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `get_tensor`

Occurrences: 2

Context: ...                   state[f"{out_prefix}.{k}"] = f.get_tensor(k)         else:             base: Path = comp[1]...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...onfig(text_config=text_config, audio_token_id=tok.get_vocab()["<sound>"])     model = AudioFlamingo3ForCondit...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...ad_token_id,         vocab_size=len(tok),         hidden_size=3584,         intermediate_size=18944,         mo...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `im_end`

Occurrences: 4

Context: ...|im_start|>system\\nYou are a helpful assistant.<|im_end|>\\n' }}"         "{% endif %}"         "{% for m...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `im_start`

Occurrences: 6

Context: ...ges[0]['role'] != 'system' %}"             "{{ '<|im_start|>system\\nYou are a helpful assistant.<|im_end|>\...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ..._size=len(tok),         hidden_size=3584,         intermediate_size=18944,         model_max_length=8192,         num...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `is_dir`

Occurrences: 2

Context: ..._component_dir(dirpath: Path):     if not dirpath.is_dir():         return None     idx = dirpath / "model...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `is_file`

Occurrences: 1

Context: ...ssage)s")   def _load_json(p: Path):     if not p.is_file():         raise FileNotFoundError(f"Missing JSON...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...ture__ import annotations  import argparse import json import logging from collections import defaultdic...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...    return processor   PREFIX_MAP = {     "llm": "language_model",     "sound_tower": "audio_tower",     "sound_mm...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `llm_dir`

Occurrences: 2

Context: ...te_processor(src_root: Path, dst_root: Path):     llm_dir = src_root / "llm"      # fmt: off     tokenizer_...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `load_res`

Occurrences: 7

Context: ...model so we can push via `push_to_hub` later.     load_res = model.load_state_dict(state, strict=True)     #...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ush via `push_to_hub` later.     load_res = model.load_state_dict(state, strict=True)     # Enforce a clean load   ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `logging`

Occurrences: 4

Context: ...t annotations  import argparse import json import logging from collections import defaultdict from pathlib ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...d,         pad_token_id=tok.pad_token_id,         max_new_tokens=2048,     )     model.generation_config = generat...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `merge_and_shard_weights`

Occurrences: 2

Context: ...le", cands[0]) if len(cands) == 1 else None   def merge_and_shard_weights(src_root: Path, dst_root: Path, processor: AudioF...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `missing_keys`

Occurrences: 3

Context: ... # Enforce a clean load     if getattr(load_res, "missing_keys", None) and load_res.missing_keys:         mk = l...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...ze=3584,         intermediate_size=18944,         model_max_length=8192,         num_attention_heads=28,         num...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `multi_modal_projector`

Occurrences: 9

Context: ...tower": "audio_tower",     "sound_mm_projector": "multi_modal_projector", }   def _resolve_component_dir(dirpath: Path): ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `new_key`

Occurrences: 2

Context: ..._projector.linear_2.bias",     }     for old_key, new_key in projector_key_mapping.items():         if old_...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ize=18944,         model_max_length=8192,         num_attention_heads=28,         num_hidden_layers=28,         num_key...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...gth=8192,         num_attention_heads=28,         num_hidden_layers=28,         num_key_value_heads=4,         rope_t...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...n_heads=28,         num_hidden_layers=28,         num_key_value_heads=4,         rope_theta=1000000.0,         use_cach...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `old_key`

Occurrences: 3

Context: ...lti_modal_projector.linear_2.bias",     }     for old_key, new_key in projector_key_mapping.items():       ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `out_prefix`

Occurrences: 3

Context: ...       if not comp:             continue          out_prefix = PREFIX_MAP.get(tag, tag)          if comp[0] ==...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...d,         eos_token_id=tok.eos_token_id,         pad_token_id=tok.pad_token_id,         vocab_size=len(tok),   ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...udio-flamingo-3'."         ),     )     args = ap.parse_args()      src_root = Path(args.src_dir).resolve()   ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... logging from collections import defaultdict from pathlib import Path from typing import Any  import torch ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `processor_chat_template`

Occurrences: 2

Context: ...endif %}"     )     # fmt: on      # fmt: off     processor_chat_template = (         "{% if messages[0]['role'] != 'system...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `projector_key_mapping`

Occurrences: 2

Context: ...date state dict to new key names if necessary     projector_key_mapping = {         "multi_modal_projector.layers.0.weigh...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 9

Context: ...s into the instantiated model so we can push via `push_to_hub` later.     load_res = model.load_state_dict(stat...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...tractor=WhisperFeatureExtractor(feature_size=128, return_attention_mask=True),         tokenizer=AutoTokenizer.from_pretr...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...layers=28,         num_key_value_heads=4,         rope_theta=1000000.0,         use_cache=False,     )     con...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `safe_open`

Occurrences: 3

Context: ...t Any  import torch from safetensors.torch import safe_open  from transformers import (     AudioFlamingo3Con...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...rt Path from typing import Any  import torch from safetensors.torch import safe_open  from transformers import (     ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `save_directory`

Occurrences: 1

Context: ...ig = generation_config      model.save_pretrained(save_directory=str(dst_root))     logger.info("model.safetensors...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...late=processor_chat_template,     )     processor.save_pretrained(str(dst_root))      logger.info("processor (token...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `shard_map`

Occurrences: 2

Context: ...lse:             base: Path = comp[1]             shard_map: dict[str, list[str]] = comp[2]             for s...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `sound_mm_projector`

Occurrences: 3

Context: ...ge_model",     "sound_tower": "audio_tower",     "sound_mm_projector": "multi_modal_projector", }   def _resolve_compo...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `sound_tower`

Occurrences: 3

Context: ... PREFIX_MAP = {     "llm": "language_model",     "sound_tower": "audio_tower",     "sound_mm_projector": "multi...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `src_dir`

Occurrences: 4

Context: ...ioflamingo3/convert_audioflamingo3_to_hf.py \   --src_dir audio-flamingo-3 \   --dst_dir audio-flamingo-3-h...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `src_root`

Occurrences: 9

Context: ...        return json.load(f)   def write_processor(src_root: Path, dst_root: Path):     llm_dir = src_root / ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `text_buf`

Occurrences: 4

Context: ...amespace(found=False) %}"                 "{% set text_buf = namespace(v='') %}"                 "{% for c i...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...projector/.")      tok = processor.tokenizer      text_config = Qwen2Config(         bos_token_id=tok.bos_token...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `tokenizer_chat_template`

Occurrences: 2

Context: ...   llm_dir = src_root / "llm"      # fmt: off     tokenizer_chat_template = (         "{% if messages[0]['role'] != 'system...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `torch`

Occurrences: 3

Context: ...athlib import Path from typing import Any  import torch from safetensors.torch import safe_open  from tra...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...rch from safetensors.torch import safe_open  from transformers import (     AudioFlamingo3Config,     AudioFlami...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import defaultdict from pathlib import Path from typing import Any  import torch from safetensors.torch i...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `unexpected_keys`

Occurrences: 3

Context: ...len(mk) > 10 else ''}")     if getattr(load_res, "unexpected_keys", None) and load_res.unexpected_keys:         uk ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...ue_heads=4,         rope_theta=1000000.0,         use_cache=False,     )     config = AudioFlamingo3Config(te...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...(llm_dir), chat_template=tokenizer_chat_template, use_fast=True),         chat_template=processor_chat_templ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...d,         pad_token_id=tok.pad_token_id,         vocab_size=len(tok),         hidden_size=3584,         inter...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `weight_map`

Occurrences: 1

Context: ...f idx.exists():         wm = _load_json(idx).get("weight_map") or {}         by_shard: dict[str, list[str]] = ...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

### `write_processor`

Occurrences: 2

Context: ...="utf-8") as f:         return json.load(f)   def write_processor(src_root: Path, dst_root: Path):     llm_dir = sr...

[View in documentation](convert_audioflamingo3_to_hf.py_docs.md)

