# Keywords: modular_model_detector.py

**File**: `utils/modular_model_detector.py`
**Keywords extracted**: 196

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...INFO, format="%(message)s")     parser = argparse.ArgumentParser(prog="hf-code-sim")     parser.add_argument("--bu...

[View in documentation](modular_model_detector.py_docs.md)

### `AsyncFunctionDef`

Occurrences: 2

Context: ...        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):                 segment = ast.ge...

[View in documentation](modular_model_detector.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...qdm  import transformers from transformers import AutoModel, AutoTokenizer from transformers.utils import log...

[View in documentation](modular_model_detector.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... transformers from transformers import AutoModel, AutoTokenizer from transformers.utils import logging as transfo...

[View in documentation](modular_model_detector.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...se_clip::ChineseCLIPTextOutput (0.4565)     bert::BertOutput (0.4565)     roformer::RoFormerOutput (0.4565) in...

[View in documentation](modular_model_detector.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...  convbert::ConvBertSelfOutput (0.5294)     bert::BertSelfOutput (0.5294)     roformer::RoFormerSelfOutput (0.5294...

[View in documentation](modular_model_detector.py_docs.md)

### `BlipOutput`

Occurrences: 3

Context: ...0.9818)     aimv2::Aimv2Output (0.9818)     blip::BlipOutput (0.9818) jaccard:     owlv2::Owlv2Output (0.9667)...

[View in documentation](modular_model_detector.py_docs.md)

### `ClassDef`

Occurrences: 3

Context: ...node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):                 segment = ast.get_source_segme...

[View in documentation](modular_model_detector.py_docs.md)

### `CodeSimilarityAnalyzer`

Occurrences: 2

Context: ...flags=re.IGNORECASE)     return sanitized   class CodeSimilarityAnalyzer:     """     Analyzer for detecting code similari...

[View in documentation](modular_model_detector.py_docs.md)

### `ConvBertOutput`

Occurrences: 1

Context: ...     groupvit::GroupViTMLP (0.4898)     convbert::ConvBertOutput (0.4600)     chinese_clip::ChineseCLIPTextOutput ...

[View in documentation](modular_model_detector.py_docs.md)

### `ConvBertSelfOutput`

Occurrences: 1

Context: ...:ChineseCLIPTextSelfOutput (0.5294)     convbert::ConvBertSelfOutput (0.5294)     bert::BertSelfOutput (0.5294)     ro...

[View in documentation](modular_model_detector.py_docs.md)

### `FileNotFoundError`

Occurrences: 2

Context: ...)         ]         if missing:             raise FileNotFoundError("Missing expected files in Hub snapshot: " + ", "...

[View in documentation](modular_model_detector.py_docs.md)

### `FunctionDef`

Occurrences: 2

Context: ...nodes(tree):             if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):           ...

[View in documentation](modular_model_detector.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...py as np import torch from huggingface_hub import HfApi, snapshot_download from huggingface_hub import lo...

[View in documentation](modular_model_detector.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_model_detector.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...ng prefix from a symbol name (e.g., 'Llama' from 'LlamaAttention').      Args:         name (`str`): The symbol na...

[View in documentation](modular_model_detector.py_docs.md)

### `MgpstrMlp`

Occurrences: 1

Context: ...9718)     seggpt::SegGptMlp (0.9650)     mgp_str::MgpstrMlp (0.9646)     vitpose_backbone::VitPoseBackboneMLP...

[View in documentation](modular_model_detector.py_docs.md)

### `ParakeetEncoderFeedForward`

Occurrences: 1

Context: ...osmos2_5::Kosmos2_5TextFFN (0.9697)     parakeet::ParakeetEncoderFeedForward (0.9678) jaccard:     groupvit::GroupViTMLP (0.48...

[View in documentation](modular_model_detector.py_docs.md)

### `Path`

Occurrences: 33

Context: ...e from functools import cache from pathlib import Path  import numpy as np import torch from huggingface...

[View in documentation](modular_model_detector.py_docs.md)

### `ProphetNetFeedForward`

Occurrences: 1

Context: ...it3FeedForwardNetwork: embedding:     prophetnet::ProphetNetFeedForward (0.9766)     dab_detr::DabDetrDecoderLayerFFN (0....

[View in documentation](modular_model_detector.py_docs.md)

### `RoFormerOutput`

Occurrences: 1

Context: ...4565)     bert::BertOutput (0.4565)     roformer::RoFormerOutput (0.4565) intersection:    ```   # If you wish to ...

[View in documentation](modular_model_detector.py_docs.md)

### `RoFormerSelfOutput`

Occurrences: 1

Context: ...)     bert::BertSelfOutput (0.5294)     roformer::RoFormerSelfOutput (0.5294)     layoutlmv3::LayoutLMv3SelfOutput (0....

[View in documentation](modular_model_detector.py_docs.md)

### `SegGptMlp`

Occurrences: 1

Context: ...ientloftr::EfficientLoFTRMLP (0.9718)     seggpt::SegGptMlp (0.9650)     mgp_str::MgpstrMlp (0.9646)     vitp...

[View in documentation](modular_model_detector.py_docs.md)

### `SyntaxError`

Occurrences: 1

Context: ... try:         tree = ast.parse(source)     except SyntaxError:         return {}      line_map: dict[str, int] ...

[View in documentation](modular_model_detector.py_docs.md)

### `SystemExit`

Occurrences: 1

Context: ...urn      if not args.modeling_file:         raise SystemExit("Provide --modeling-file or use --build")      da...

[View in documentation](modular_model_detector.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... datetime.strptime(value, "%Y-%m-%d")     except (TypeError, ValueError):         return None   @cache def _l...

[View in documentation](modular_model_detector.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...trptime(value, "%Y-%m-%d")     except (TypeError, ValueError):         return None   @cache def _load_definiti...

[View in documentation](modular_model_detector.py_docs.md)

### `YYYY`

Occurrences: 3

Context: ... for "llama.md")     - date_released is the first YYYY-MM-DD matched after "...was released on ..."     ...

[View in documentation](modular_model_detector.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ining the code embeddings index.     """      def __init__(self, hub_dataset: str):         for name in ("hu...

[View in documentation](modular_model_detector.py_docs.md)

### `_colorize_heading`

Occurrences: 2

Context: ...lse "?"     return str(full_path), line_str   def _colorize_heading(text: str) -> str:     return f"{ANSI_HEADER}{ANS...

[View in documentation](modular_model_detector.py_docs.md)

### `_encode_batch`

Occurrences: 2

Context: ...[len("modeling_") :]         return None      def _encode_batch(self, texts: list[str]) -> np.ndarray:         ""...

[View in documentation](modular_model_detector.py_docs.md)

### `_extract_definitions`

Occurrences: 3

Context: ...---------- parsing & encoding ----------      def _extract_definitions(         self, file_path: Path, relative_to: Path...

[View in documentation](modular_model_detector.py_docs.md)

### `_format_table`

Occurrences: 2

Context: ...t[model_id] = m.group(1)      return result   def _format_table(headers: list[str], rows: list[tuple[str, ...] | ...

[View in documentation](modular_model_detector.py_docs.md)

### `_infer_model_from_relative_path`

Occurrences: 3

Context: ...ed, definitions_tokens, definitions_kind      def _infer_model_from_relative_path(self, relative_path: Path) -> str | None:        ...

[View in documentation](modular_model_detector.py_docs.md)

### `_infer_query_model_name`

Occurrences: 2

Context: ...xcept Exception:             return None      def _infer_query_model_name(self, modeling_file: Path) -> str | None:        ...

[View in documentation](modular_model_detector.py_docs.md)

### `_leading_symbol_prefix`

Occurrences: 2

Context: ...ndall(r"\b[a-zA-Z_][a-zA-Z0-9_]*\b", code))   def _leading_symbol_prefix(name: str) -> str:     """     Extract the leadin...

[View in documentation](modular_model_detector.py_docs.md)

### `_load_definition_line_map`

Occurrences: 2

Context: ...or, ValueError):         return None   @cache def _load_definition_line_map(relative_path: str) -> dict[str, int]:     """Ret...

[View in documentation](modular_model_detector.py_docs.md)

### `_normalize`

Occurrences: 4

Context: ...dding-4B" BATCH_SIZE = 16 MAX_LENGTH = 4096   def _normalize(string: str | None) -> str:     """     Normalize...

[View in documentation](modular_model_detector.py_docs.md)

### `_parse_release_date`

Occurrences: 2

Context: ...line}{ANSI_RESET}", divider] + styled_rows)   def _parse_release_date(value: str) -> datetime | None:     """Return a d...

[View in documentation](modular_model_detector.py_docs.md)

### `_resolve_definition_location`

Occurrences: 4

Context: ...):             continue     return line_map   def _resolve_definition_location(relative_path: str, definition: str) -> tuple[str...

[View in documentation](modular_model_detector.py_docs.md)

### `_resolve_index_path`

Occurrences: 4

Context: ...None      # ---------- HUB IO ----------      def _resolve_index_path(self, filename: str) -> Path:         if self.ind...

[View in documentation](modular_model_detector.py_docs.md)

### `_sanitize_for_embedding`

Occurrences: 2

Context: ...     return match.group(1) if match else ""   def _sanitize_for_embedding(code: str, model_hint: str | None, symbol_hint: s...

[View in documentation](modular_model_detector.py_docs.md)

### `_strip_source_for_tokens`

Occurrences: 2

Context: ...9]+", "", string.lower()) if string else ""   def _strip_source_for_tokens(code: str) -> str:     """     Strip docstrings, ...

[View in documentation](modular_model_detector.py_docs.md)

### `_tokenize`

Occurrences: 3

Context: ...not re.match(r"\s*(from|import)\s+", line))   def _tokenize(code: str) -> set[str]:     """     Extract all P...

[View in documentation](modular_model_detector.py_docs.md)

### `_topk_embedding`

Occurrences: 2

Context: ...le)          self.index_dir = Path.cwd()      def _topk_embedding(         self,         query_embedding_row: np.nd...

[View in documentation](modular_model_detector.py_docs.md)

### `_topk_jaccard`

Occurrences: 2

Context: ...             break         return output      def _topk_jaccard(         self,         query_tokens: set[str],   ...

[View in documentation](modular_model_detector.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...rse.ArgumentParser(prog="hf-code-sim")     parser.add_argument("--build", action="store_true")     parser.add_ar...

[View in documentation](modular_model_detector.py_docs.md)

### `aggregate_scores`

Occurrences: 6

Context: ...tes.get(release_key, "unknown release date")      aggregate_scores: dict[str, float] = {}     for data in results.va...

[View in documentation](modular_model_detector.py_docs.md)

### `allow_hub_fallback`

Occurrences: 4

Context: ...lf, modeling_file: Path, top_k_per_item: int = 5, allow_hub_fallback: bool = True, use_jaccard=False     ) -> dict[str...

[View in documentation](modular_model_detector.py_docs.md)

### `analyze_file`

Occurrences: 2

Context: ... reverse=True)         return scores[:k]      def analyze_file(         self, modeling_file: Path, top_k_per_ite...

[View in documentation](modular_model_detector.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...dding model for a larger/smaller one. """  import argparse import ast import json import logging import os i...

[View in documentation](modular_model_detector.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...last_hidden_state                 mask = encoded["attention_mask"].unsqueeze(-1)                 embeddings = (emb...

[View in documentation](modular_model_detector.py_docs.md)

### `base_embeddings`

Occurrences: 4

Context: ...         query_embedding_row: np.ndarray,         base_embeddings: np.ndarray,         identifier_map: dict[int, st...

[View in documentation](modular_model_detector.py_docs.md)

### `best_candidate_path`

Occurrences: 10

Context: ...egate_scores.get(relative_path, 0.0) + score      best_candidate_path: str | None = None     if aggregate_scores:      ...

[View in documentation](modular_model_detector.py_docs.md)

### `best_model`

Occurrences: 2

Context: ...res.items(), key=lambda item: item[1])[0]         best_model = Path(best_candidate_path).parts[0] if Path(best...

[View in documentation](modular_model_detector.py_docs.md)

### `best_release`

Occurrences: 2

Context: ... Path(best_candidate_path).parts else "?"         best_release = dates.get(best_model, "unknown release date")  ...

[View in documentation](modular_model_detector.py_docs.md)

### `build_date_data`

Occurrences: 2

Context: ...n\s+(\d{4}-\d{2}-\d{2})\b", re.IGNORECASE )   def build_date_data() -> dict[str, str]:     """     Scan Markdown fi...

[View in documentation](modular_model_detector.py_docs.md)

### `build_index`

Occurrences: 2

Context: ...  # ---------- build & search ----------      def build_index(self) -> None:         """Build the code similari...

[View in documentation](modular_model_detector.py_docs.md)

### `cache`

Occurrences: 4

Context: ...om datetime import datetime from functools import cache from pathlib import Path  import numpy as np impo...

[View in documentation](modular_model_detector.py_docs.md)

### `chinese_clip`

Occurrences: 3

Context: ...2::Blip2ImageTextMatchingModelOutput (0.9994)     chinese_clip::ChineseCLIPOutput (0.9818)     owlvit::OwlViTOut...

[View in documentation](modular_model_detector.py_docs.md)

### `clamp_min`

Occurrences: 1

Context: ... (embeddings * mask).sum(dim=1) / mask.sum(dim=1).clamp_min(1e-9)             elif hasattr(output, "pooler_ou...

[View in documentation](modular_model_detector.py_docs.md)

### `code_index_map`

Occurrences: 1

Context: ...PATH = "embeddings.safetensors" INDEX_MAP_PATH = "code_index_map.json" TOKENS_PATH = "code_index_tokens.json" HUB_...

[View in documentation](modular_model_detector.py_docs.md)

### `code_index_tokens`

Occurrences: 1

Context: ...X_MAP_PATH = "code_index_map.json" TOKENS_PATH = "code_index_tokens.json" HUB_DATASET_DEFAULT = "hf-internal-testing/...

[View in documentation](modular_model_detector.py_docs.md)

### `col_idx`

Occurrences: 2

Context: ...inue          line = " | ".join(cell.ljust(widths[col_idx]) for col_idx, cell in enumerate(row))         st...

[View in documentation](modular_model_detector.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ... repository."""         api = HfApi()         api.create_repo(repo_id=self.hub_dataset, repo_type="dataset", ex...

[View in documentation](modular_model_detector.py_docs.md)

### `dab_detr`

Occurrences: 1

Context: ...   prophetnet::ProphetNetFeedForward (0.9766)     dab_detr::DabDetrDecoderLayerFFN (0.9730)     kosmos2::Kos...

[View in documentation](modular_model_detector.py_docs.md)

### `date_released`

Occurrences: 2

Context: ...Markdown files in `root_dir` and build {model_id: date_released}.      - model_id is the filename without extensi...

[View in documentation](modular_model_detector.py_docs.md)

### `datetime`

Occurrences: 5

Context: ...port json import logging import os import re from datetime import datetime from functools import cache from ...

[View in documentation](modular_model_detector.py_docs.md)

### `definition_name`

Occurrences: 1

Context: ...tive_path: str) -> dict[str, int]:     """Return {definition_name: line_number} for top-level definitions in the gi...

[View in documentation](modular_model_detector.py_docs.md)

### `definitions_kind`

Occurrences: 7

Context: ...entifiers to sorted token lists                 - definitions_kind: Mapping of identifiers to either "class" or "fun...

[View in documentation](modular_model_detector.py_docs.md)

### `definitions_raw`

Occurrences: 6

Context: ...tr, str]]`: A tuple containing:                 - definitions_raw: Mapping of identifiers to raw source code       ...

[View in documentation](modular_model_detector.py_docs.md)

### `definitions_sanitized`

Occurrences: 9

Context: ... identifiers to raw source code                 - definitions_sanitized: Mapping of identifiers to sanitized source code ...

[View in documentation](modular_model_detector.py_docs.md)

### `definitions_tokens`

Occurrences: 6

Context: ...ifiers to sanitized source code                 - definitions_tokens: Mapping of identifiers to sorted token lists    ...

[View in documentation](modular_model_detector.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...m_pretrained(EMBEDDING_MODEL, torch_dtype="auto", device_map="auto").eval()          self.device = self.model....

[View in documentation](modular_model_detector.py_docs.md)

### `device_type`

Occurrences: 1

Context: ...tems()}         with (             torch.autocast(device_type=self.device.type, dtype=self.dtype)             i...

[View in documentation](modular_model_detector.py_docs.md)

### `display_path`

Occurrences: 9

Context: ...cation(relative_path, match_name)                 display_path = f"{full_path}:{line} ({match_name})"           ...

[View in documentation](modular_model_detector.py_docs.md)

### `embedding_details`

Occurrences: 6

Context: ...        row_styles.append(ANSI_BOLD)              embedding_details: list[tuple[str, str, str, float, str]] = []     ...

[View in documentation](modular_model_detector.py_docs.md)

### `embedding_set`

Occurrences: 2

Context: ...ry_name, top_k_per_item             )             embedding_set = {identifier for identifier, _ in embedding_top}...

[View in documentation](modular_model_detector.py_docs.md)

### `embedding_style_indices`

Occurrences: 6

Context: ...uple[str, str, str, float, str]] = []             embedding_style_indices: list[int] = []              for identifier, scor...

[View in documentation](modular_model_detector.py_docs.md)

### `embedding_top`

Occurrences: 3

Context: ...ame = query_identifier.split(":")[-1]             embedding_top = self._topk_embedding(                 query_emb...

[View in documentation](modular_model_detector.py_docs.md)

### `empty_cache`

Occurrences: 1

Context: ...device.type == "cuda":                 torch.cuda.empty_cache()         return np.vstack(output) if output else...

[View in documentation](modular_model_detector.py_docs.md)

### `encode`

Occurrences: 6

Context: ...     texts (`list[str]`): List of text strings to encode.          Returns:             `np.ndarray`: Norm...

[View in documentation](modular_model_detector.py_docs.md)

### `end_lineno`

Occurrences: 2

Context: ...ne and hasattr(node, "lineno") and hasattr(node, "end_lineno"):                     start = max(0, node.lineno...

[View in documentation](modular_model_detector.py_docs.md)

### `ensure_local_index`

Occurrences: 2

Context: ...        return self.index_dir / filename      def ensure_local_index(self) -> None:         """Ensure index files are ...

[View in documentation](modular_model_detector.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...po(repo_id=self.hub_dataset, repo_type="dataset", exist_ok=True)         for fname in (EMBEDDINGS_PATH, INDE...

[View in documentation](modular_model_detector.py_docs.md)

### `file_path`

Occurrences: 10

Context: ...----      def _extract_definitions(         self, file_path: Path, relative_to: Path | None = None, model_hin...

[View in documentation](modular_model_detector.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ub_dataset         self.tokenizer = AutoTokenizer.from_pretrained(EMBEDDING_MODEL)         self.model = AutoModel.f...

[View in documentation](modular_model_detector.py_docs.md)

### `full_path`

Occurrences: 8

Context: ...ne number string for the given definition."""     full_path = MODELS_ROOT / relative_path     line = _load_de...

[View in documentation](modular_model_detector.py_docs.md)

### `functools`

Occurrences: 1

Context: ...t os import re from datetime import datetime from functools import cache from pathlib import Path  import num...

[View in documentation](modular_model_detector.py_docs.md)

### `get_source_segment`

Occurrences: 1

Context: ...ef, ast.ClassDef)):                 segment = ast.get_source_segment(source, node)                 if segment is None ...

[View in documentation](modular_model_detector.py_docs.md)

### `has_metric_rows`

Occurrences: 5

Context: ...] = []         row_styles: list[str] = []         has_metric_rows = False          logging.info(_colorize_heading(t...

[View in documentation](modular_model_detector.py_docs.md)

### `header_line`

Occurrences: 2

Context: ...   widths[idx] = max(widths[idx], len(cell))      header_line = " | ".join(header.ljust(widths[idx]) for idx, h...

[View in documentation](modular_model_detector.py_docs.md)

### `highest_idx`

Occurrences: 4

Context: ...             highest_score = None                 highest_idx = None                 for idx, (_, _, _, score, ...

[View in documentation](modular_model_detector.py_docs.md)

### `highest_score`

Occurrences: 6

Context: ...            if embedding_details:                 highest_score = None                 highest_idx = None        ...

[View in documentation](modular_model_detector.py_docs.md)

### `hub_dataset`

Occurrences: 11

Context: ...s in the transformers library.      Args:         hub_dataset (`str`): The Hub dataset repository ID containing...

[View in documentation](modular_model_detector.py_docs.md)

### `huggingface_hub`

Occurrences: 3

Context: ...import Path  import numpy as np import torch from huggingface_hub import HfApi, snapshot_download from huggingface_...

[View in documentation](modular_model_detector.py_docs.md)

### `huggingface_hub_logging`

Occurrences: 2

Context: ...t_download from huggingface_hub import logging as huggingface_hub_logging from safetensors.numpy import load_file as safete...

[View in documentation](modular_model_detector.py_docs.md)

### `identifier_map`

Occurrences: 6

Context: ...ray,         base_embeddings: np.ndarray,         identifier_map: dict[int, str],         self_model_normalized: s...

[View in documentation](modular_model_detector.py_docs.md)

### `include_metric_column`

Occurrences: 5

Context: ...     metrics_present.add("intersection")          include_metric_column = bool(metrics_present - {"embedding"})         h...

[View in documentation](modular_model_detector.py_docs.md)

### `index_dir`

Occurrences: 8

Context: ...     self.device = self.model.device         self.index_dir: Path | None = None      # ---------- HUB IO ----...

[View in documentation](modular_model_detector.py_docs.md)

### `iter_child_nodes`

Occurrences: 2

Context: ... tree = ast.parse(source)         for node in ast.iter_child_nodes(tree):             if isinstance(node, (ast.Funct...

[View in documentation](modular_model_detector.py_docs.md)

### `jaccard_set`

Occurrences: 2

Context: ... top_k_per_item                 )                 jaccard_set = {identifier for identifier, _ in jaccard_top}  ...

[View in documentation](modular_model_detector.py_docs.md)

### `jaccard_top`

Occurrences: 3

Context: ..._top}             if use_jaccard:                 jaccard_top = self._topk_jaccard(                     query_t...

[View in documentation](modular_model_detector.py_docs.md)

### `json`

Occurrences: 7

Context: ...aller one. """  import argparse import ast import json import logging import os import re from datetime ...

[View in documentation](modular_model_detector.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ....model(**encoded)             if hasattr(output, "last_hidden_state"):                 embeddings = output.last_hidde...

[View in documentation](modular_model_detector.py_docs.md)

### `legend_shown`

Occurrences: 3

Context: ...lass", "Classes"), ("function", "Functions")]     legend_shown = False     for kind, title in section_titles:   ...

[View in documentation](modular_model_detector.py_docs.md)

### `line_map`

Occurrences: 3

Context: ...e)     except SyntaxError:         return {}      line_map: dict[str, int] = {}     for node in ast.iter_chi...

[View in documentation](modular_model_detector.py_docs.md)

### `line_number`

Occurrences: 1

Context: ...> dict[str, int]:     """Return {definition_name: line_number} for top-level definitions in the given file.""" ...

[View in documentation](modular_model_detector.py_docs.md)

### `line_str`

Occurrences: 2

Context: ...ition_line_map(relative_path).get(definition)     line_str = str(line) if line is not None else "?"     retu...

[View in documentation](modular_model_detector.py_docs.md)

### `load_file`

Occurrences: 1

Context: ...ingface_hub_logging from safetensors.numpy import load_file as safetensors_load from safetensors.numpy import...

[View in documentation](modular_model_detector.py_docs.md)

### `logging`

Occurrences: 19

Context: ...""  import argparse import ast import json import logging import os import re from datetime import datetime...

[View in documentation](modular_model_detector.py_docs.md)

### `match_id`

Occurrences: 3

Context: ...rities[indices])]         output = []         for match_id in indices:             identifier = identifier_m...

[View in documentation](modular_model_detector.py_docs.md)

### `match_name`

Occurrences: 14

Context: ...[int(match_id)]             parent_relative_path, match_name = identifier.split(":", 1)             parent_mod...

[View in documentation](modular_model_detector.py_docs.md)

### `match_release`

Occurrences: 10

Context: ...ath(relative_path).parts else "?"                 match_release = dates.get(model_id, "unknown release date")    ...

[View in documentation](modular_model_detector.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...h Qwen/Qwen3-Embedding-4B (device=cuda, batch=16, max_length=4096) stuff.py::Beit3ImageTextMatchingOutput: emb...

[View in documentation](modular_model_detector.py_docs.md)

### `md_path`

Occurrences: 4

Context: ...el_doc")     result: dict[str, str] = {}      for md_path in root.glob("*.md"):         try:             te...

[View in documentation](modular_model_detector.py_docs.md)

### `metrics_present`

Occurrences: 5

Context: ...    if not entries:             continue          metrics_present: set[str] = set()         for _, data in entries:...

[View in documentation](modular_model_detector.py_docs.md)

### `mgp_str`

Occurrences: 1

Context: ...TRMLP (0.9718)     seggpt::SegGptMlp (0.9650)     mgp_str::MgpstrMlp (0.9646)     vitpose_backbone::VitPose...

[View in documentation](modular_model_detector.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...   root = Path(root_dir).joinpath("docs/source/en/model_doc")     result: dict[str, str] = {}      for md_pat...

[View in documentation](modular_model_detector.py_docs.md)

### `model_hint`

Occurrences: 11

Context: ... else ""   def _sanitize_for_embedding(code: str, model_hint: str | None, symbol_hint: str | None) -> str:    ...

[View in documentation](modular_model_detector.py_docs.md)

### `model_id`

Occurrences: 13

Context: ...     Scan Markdown files in `root_dir` and build {model_id: date_released}.      - model_id is the filename ...

[View in documentation](modular_model_detector.py_docs.md)

### `modeling_file`

Occurrences: 16

Context: ...eturn None      def _infer_query_model_name(self, modeling_file: Path) -> str | None:         model = self._infer...

[View in documentation](modular_model_detector.py_docs.md)

### `modeling_filename`

Occurrences: 2

Context: ...back=True, use_jaccard=args.use_jaccard     )     modeling_filename = Path(modeling_file).name     release_key = mode...

[View in documentation](modular_model_detector.py_docs.md)

### `models_root`

Occurrences: 4

Context: ...      torch.set_grad_enabled(False)          self.models_root = MODELS_ROOT         self.hub_dataset = hub_data...

[View in documentation](modular_model_detector.py_docs.md)

### `modular_model_detector`

Occurrences: 2

Context: ... It will require some RAM/VRAM.  >>> python utils/modular_model_detector.py --modeling-file my_new_beit3_modeling_file.py ...

[View in documentation](modular_model_detector.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...self.device.type == "cuda"             else torch.no_grad()         ):             output = self.model(**en...

[View in documentation](modular_model_detector.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...ols import cache from pathlib import Path  import numpy as np import torch from huggingface_hub import Hf...

[View in documentation](modular_model_detector.py_docs.md)

### `oldest_date`

Occurrences: 4

Context: ...            oldest_idx = None                     oldest_date = None                     for idx, (_, model_id,...

[View in documentation](modular_model_detector.py_docs.md)

### `oldest_idx`

Occurrences: 5

Context: ...if highest_score is not None:                     oldest_idx = None                     oldest_date = None    ...

[View in documentation](modular_model_detector.py_docs.md)

### `parent_model`

Occurrences: 4

Context: ...match_name = identifier.split(":", 1)             parent_model = Path(parent_relative_path).parts[0]            ...

[View in documentation](modular_model_detector.py_docs.md)

### `parent_relative_path`

Occurrences: 4

Context: ...ifier = identifier_map[int(match_id)]             parent_relative_path, match_name = identifier.split(":", 1)           ...

[View in documentation](modular_model_detector.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...r or not to use jaccard index")     args = parser.parse_args()      analyzer = CodeSimilarityAnalyzer(hub_data...

[View in documentation](modular_model_detector.py_docs.md)

### `path_in_repo`

Occurrences: 1

Context: ...           path_or_fileobj=fname,                 path_in_repo=os.path.basename(fname),                 repo_id=...

[View in documentation](modular_model_detector.py_docs.md)

### `path_or_fileobj`

Occurrences: 1

Context: ...t}")             api.upload_file(                 path_or_fileobj=fname,                 path_in_repo=os.path.basen...

[View in documentation](modular_model_detector.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... import datetime from functools import cache from pathlib import Path  import numpy as np import torch from...

[View in documentation](modular_model_detector.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...clamp_min(1e-9)             elif hasattr(output, "pooler_output"):                 embeddings = output.pooler_out...

[View in documentation](modular_model_detector.py_docs.md)

### `push_index_to_hub`

Occurrences: 2

Context: ...))         self.index_dir = snapshot_dir      def push_index_to_hub(self) -> None:         """Upload index files to t...

[View in documentation](modular_model_detector.py_docs.md)

### `push_new_index`

Occurrences: 1

Context: ...d:         analyzer.build_index()         if args.push_new_index:             analyzer.push_index_to_hub()        ...

[View in documentation](modular_model_detector.py_docs.md)

### `query_embedding_row`

Occurrences: 2

Context: ...)      def _topk_embedding(         self,         query_embedding_row: np.ndarray,         base_embeddings: np.ndarray,...

[View in documentation](modular_model_detector.py_docs.md)

### `query_embeddings`

Occurrences: 2

Context: ...IZE}, max_length={MAX_LENGTH})"         )         query_embeddings = self.encode(query_sources_sanitized)          o...

[View in documentation](modular_model_detector.py_docs.md)

### `query_identifier`

Occurrences: 3

Context: ...es_sanitized)          output = {}         for i, query_identifier in enumerate(query_identifiers):             quer...

[View in documentation](modular_model_detector.py_docs.md)

### `query_identifiers`

Occurrences: 3

Context: ...modeling_file, None, self_model         )         query_identifiers = list(definitions_raw.keys())         query_sour...

[View in documentation](modular_model_detector.py_docs.md)

### `query_name`

Occurrences: 8

Context: ...fier in enumerate(query_identifiers):             query_name = query_identifier.split(":")[-1]             emb...

[View in documentation](modular_model_detector.py_docs.md)

### `query_sources_sanitized`

Occurrences: 4

Context: ...dentifiers = list(definitions_raw.keys())         query_sources_sanitized = [definitions_sanitized[key] for key in query_id...

[View in documentation](modular_model_detector.py_docs.md)

### `query_tokens`

Occurrences: 5

Context: ...put      def _topk_jaccard(         self,         query_tokens: set[str],         identifiers: list[str],       ...

[View in documentation](modular_model_detector.py_docs.md)

### `query_tokens_list`

Occurrences: 2

Context: ...itized[key] for key in query_identifiers]         query_tokens_list = [set(_tokenize(source)) for source in query_sou...

[View in documentation](modular_model_detector.py_docs.md)

### `read_text`

Occurrences: 3

Context: ... definitions_kind = {}         source = file_path.read_text(encoding="utf-8")         lines = source.splitlin...

[View in documentation](modular_model_detector.py_docs.md)

### `relative_path`

Occurrences: 27

Context: ...nd      def _infer_model_from_relative_path(self, relative_path: Path) -> str | None:         try:             re...

[View in documentation](modular_model_detector.py_docs.md)

### `relative_to`

Occurrences: 6

Context: ...tract_definitions(         self, file_path: Path, relative_to: Path | None = None, model_hint: str | None = Non...

[View in documentation](modular_model_detector.py_docs.md)

### `release_date`

Occurrences: 2

Context: ...modeling_filename.split("modeling_")[-1][:-3]     release_date = dates.get(release_key, "unknown release date") ...

[View in documentation](modular_model_detector.py_docs.md)

### `release_key`

Occurrences: 2

Context: ... modeling_filename = Path(modeling_file).name     release_key = modeling_filename.split("modeling_")[-1][:-3]  ...

[View in documentation](modular_model_detector.py_docs.md)

### `release_value`

Occurrences: 2

Context: ...                 for idx, (_, model_id, _, score, release_value) in enumerate(embedding_details):                ...

[View in documentation](modular_model_detector.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...aset}")         snapshot_path = snapshot_download(repo_id=self.hub_dataset, repo_type="dataset")         sn...

[View in documentation](modular_model_detector.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ...ath = snapshot_download(repo_id=self.hub_dataset, repo_type="dataset")         snapshot_dir = Path(snapshot_p...

[View in documentation](modular_model_detector.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ing=True, truncation=True, max_length=MAX_LENGTH, return_tensors="pt")         encoded = {key: value.to(self.devic...

[View in documentation](modular_model_detector.py_docs.md)

### `root_dir`

Occurrences: 3

Context: ...ct[str, str]:     """     Scan Markdown files in `root_dir` and build {model_id: date_released}.      - mode...

[View in documentation](modular_model_detector.py_docs.md)

### `row_styles`

Occurrences: 19

Context: ...s: list[str], rows: list[tuple[str, ...] | None], row_styles: list[str] | None = None) -> str:     if not rows...

[View in documentation](modular_model_detector.py_docs.md)

### `safetensors.numpy`

Occurrences: 2

Context: ...ub import logging as huggingface_hub_logging from safetensors.numpy import load_file as safetensors_load from safeten...

[View in documentation](modular_model_detector.py_docs.md)

### `safetensors_load`

Occurrences: 2

Context: ...ogging from safetensors.numpy import load_file as safetensors_load from safetensors.numpy import save_file as safete...

[View in documentation](modular_model_detector.py_docs.md)

### `safetensors_save`

Occurrences: 2

Context: ...s_load from safetensors.numpy import save_file as safetensors_save from tqdm import tqdm  import transformers from t...

[View in documentation](modular_model_detector.py_docs.md)

### `sanitized_sources`

Occurrences: 4

Context: ...files)} files")          identifiers = []         sanitized_sources = []         tokens_map = {}          for file_pa...

[View in documentation](modular_model_detector.py_docs.md)

### `save_file`

Occurrences: 1

Context: ...as safetensors_load from safetensors.numpy import save_file as safetensors_save from tqdm import tqdm  import...

[View in documentation](modular_model_detector.py_docs.md)

### `section_titles`

Occurrences: 2

Context: ...default(kind, []).append((query_name, data))      section_titles = [("class", "Classes"), ("function", "Functions"...

[View in documentation](modular_model_detector.py_docs.md)

### `self_model`

Occurrences: 3

Context: ...            tokens_map = json.load(file)          self_model = self._infer_query_model_name(modeling_file)    ...

[View in documentation](modular_model_detector.py_docs.md)

### `self_model_normalized`

Occurrences: 10

Context: ...,         identifier_map: dict[int, str],         self_model_normalized: str,         self_name: str,         k: int,    ...

[View in documentation](modular_model_detector.py_docs.md)

### `self_name`

Occurrences: 5

Context: ...str],         self_model_normalized: str,         self_name: str,         k: int,     ) -> list[tuple[str, fl...

[View in documentation](modular_model_detector.py_docs.md)

### `set_grad_enabled`

Occurrences: 1

Context: ...kends.cuda.matmul.allow_tf32 = True         torch.set_grad_enabled(False)          self.models_root = MODELS_ROOT   ...

[View in documentation](modular_model_detector.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...el(logging.ERROR)         huggingface_hub_logging.set_verbosity_error()         transformers_logging.set_verbosity_erro...

[View in documentation](modular_model_detector.py_docs.md)

### `snapshot_dir`

Occurrences: 3

Context: ...id=self.hub_dataset, repo_type="dataset")         snapshot_dir = Path(snapshot_path)         missing = [        ...

[View in documentation](modular_model_detector.py_docs.md)

### `snapshot_download`

Occurrences: 2

Context: ...p import torch from huggingface_hub import HfApi, snapshot_download from huggingface_hub import logging as huggingfac...

[View in documentation](modular_model_detector.py_docs.md)

### `snapshot_path`

Occurrences: 2

Context: ...ndex from hub cache: {self.hub_dataset}")         snapshot_path = snapshot_download(repo_id=self.hub_dataset, rep...

[View in documentation](modular_model_detector.py_docs.md)

### `source`

Occurrences: 17

Context: ... docstrings, comments, and import statements from source code.      Args:         code (`str`): The source...

[View in documentation](modular_model_detector.py_docs.md)

### `statements`

Occurrences: 1

Context: ...   """     Strip docstrings, comments, and import statements from source code.      Args:         code (`str`)...

[View in documentation](modular_model_detector.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...-sim")     parser.add_argument("--build", action="store_true")     parser.add_argument("--modeling-file", type...

[View in documentation](modular_model_detector.py_docs.md)

### `style_idx`

Occurrences: 5

Context: ... 3 * (len(headers) - 1)      styled_rows = []     style_idx = 0     for row in rows:         if row is None: ...

[View in documentation](modular_model_detector.py_docs.md)

### `style_position`

Occurrences: 3

Context: ...erate(embedding_details):                         style_position = embedding_style_indices[idx]                   ...

[View in documentation](modular_model_detector.py_docs.md)

### `styled_rows`

Occurrences: 4

Context: ...width = sum(widths) + 3 * (len(headers) - 1)      styled_rows = []     style_idx = 0     for row in rows:      ...

[View in documentation](modular_model_detector.py_docs.md)

### `symbol_hint`

Occurrences: 4

Context: ..._for_embedding(code: str, model_hint: str | None, symbol_hint: str | None) -> str:     """     Sanitize code fo...

[View in documentation](modular_model_detector.py_docs.md)

### `symbol_label`

Occurrences: 4

Context: ...             table_rows.append(None)              symbol_label = query_name             if release_date:        ...

[View in documentation](modular_model_detector.py_docs.md)

### `symbol_row`

Occurrences: 2

Context: ...    symbol_label = f"{symbol_label}"              symbol_row = (symbol_label,) + ("",) * (len(headers) - 1)   ...

[View in documentation](modular_model_detector.py_docs.md)

### `table_rows`

Occurrences: 9

Context: ...", "Metric", "Path", "Score", "Release"]          table_rows: list[tuple[str, ...] | None] = []         row_st...

[View in documentation](modular_model_detector.py_docs.md)

### `tokens_map`

Occurrences: 8

Context: ...fiers = []         sanitized_sources = []         tokens_map = {}          for file_path in tqdm(files, desc="...

[View in documentation](modular_model_detector.py_docs.md)

### `top_k_per_item`

Occurrences: 5

Context: ... analyze_file(         self, modeling_file: Path, top_k_per_item: int = 5, allow_hub_fallback: bool = True, use_ja...

[View in documentation](modular_model_detector.py_docs.md)

### `torch`

Occurrences: 7

Context: ...om pathlib import Path  import numpy as np import torch from huggingface_hub import HfApi, snapshot_downl...

[View in documentation](modular_model_detector.py_docs.md)

### `torch_dtype`

Occurrences: 1

Context: ...odel = AutoModel.from_pretrained(EMBEDDING_MODEL, torch_dtype="auto", device_map="auto").eval()          self.d...

[View in documentation](modular_model_detector.py_docs.md)

### `total_width`

Occurrences: 2

Context: ...* widths[idx] for idx in range(len(headers)))     total_width = sum(widths) + 3 * (len(headers) - 1)      style...

[View in documentation](modular_model_detector.py_docs.md)

### `tqdm`

Occurrences: 4

Context: ...s.numpy import save_file as safetensors_save from tqdm import tqdm  import transformers from transformer...

[View in documentation](modular_model_detector.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...es between different model implementations in the transformers library. It uses both embedding-based and token-b...

[View in documentation](modular_model_detector.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...transformers import AutoModel, AutoTokenizer from transformers.utils import logging as transformers_logging   # ANSI c...

[View in documentation](modular_model_detector.py_docs.md)

### `transformers_code_embeddings`

Occurrences: 1

Context: ....json" HUB_DATASET_DEFAULT = "hf-internal-testing/transformers_code_embeddings"  EMBEDDING_MODEL = "Qwen/Qwen3-Embedding-4B" BAT...

[View in documentation](modular_model_detector.py_docs.md)

### `transformers_logging`

Occurrences: 2

Context: ...kenizer from transformers.utils import logging as transformers_logging   # ANSI color codes for CLI output styling ANSI_...

[View in documentation](modular_model_detector.py_docs.md)

### `upload_file`

Occurrences: 1

Context: ...g {fname} -> {self.hub_dataset}")             api.upload_file(                 path_or_fileobj=fname,          ...

[View in documentation](modular_model_detector.py_docs.md)

### `use_jaccard`

Occurrences: 7

Context: ...r_item: int = 5, allow_hub_fallback: bool = True, use_jaccard=False     ) -> dict[str, dict[str, list]]:       ...

[View in documentation](modular_model_detector.py_docs.md)

### `uses`

Occurrences: 2

Context: ...l implementations in the transformers library. It uses both embedding-based and token-based (Jaccard) si...

[View in documentation](modular_model_detector.py_docs.md)

### `vitpose_backbone`

Occurrences: 1

Context: ...tMlp (0.9650)     mgp_str::MgpstrMlp (0.9646)     vitpose_backbone::VitPoseBackboneMLP (0.9640)     granitemoeshared...

[View in documentation](modular_model_detector.py_docs.md)

### `workspace_dir`

Occurrences: 3

Context: ...KENS_PATH)         ):             return          workspace_dir = Path.cwd()         if all((workspace_dir / fnam...

[View in documentation](modular_model_detector.py_docs.md)

