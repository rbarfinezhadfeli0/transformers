# Keywords: attention_visualizer.py

**File**: `src/transformers/utils/attention_visualizer.py`
**Keywords extracted**: 76

---

## Keyword Index

### `AttentionMaskVisualizer`

Occurrences: 1

Context: ...ndow_row}")      return "\n".join(output)   class AttentionMaskVisualizer:     def __init__(self, model_name: str):        ...

[View in documentation](attention_visualizer.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...lass from ..models.auto.configuration_auto import AutoConfig from ..models.auto.modeling_auto import MODEL_FOR...

[View in documentation](attention_visualizer.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...o.processing_auto import PROCESSOR_MAPPING_NAMES, AutoProcessor from ..models.auto.tokenization_auto import TOKEN...

[View in documentation](attention_visualizer.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...tokenization_auto import TOKENIZER_MAPPING_NAMES, AutoTokenizer from .import_utils import is_torch_available   if...

[View in documentation](attention_visualizer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](attention_visualizer.py_docs.md)

### `Image`

Occurrences: 2

Context: ... License. import io  import httpx from PIL import Image  from ..masking_utils import create_causal_mask f...

[View in documentation](attention_visualizer.py_docs.md)

### `MODEL_FOR_PRETRAINING_MAPPING`

Occurrences: 2

Context: ...utoConfig from ..models.auto.modeling_auto import MODEL_FOR_PRETRAINING_MAPPING, MODEL_MAPPING from ..models.auto.processing_auto...

[View in documentation](attention_visualizer.py_docs.md)

### `PROCESSOR_MAPPING_NAMES`

Occurrences: 2

Context: ...MAPPING from ..models.auto.processing_auto import PROCESSOR_MAPPING_NAMES, AutoProcessor from ..models.auto.tokenization_au...

[View in documentation](attention_visualizer.py_docs.md)

### `TOKENIZER_MAPPING_NAMES`

Occurrences: 2

Context: ...essor from ..models.auto.tokenization_auto import TOKENIZER_MAPPING_NAMES, AutoTokenizer from .import_utils import is_torch...

[View in documentation](attention_visualizer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...         if mapped_cls is None:             raise ValueError(f"Model name {model_name} is not supported for at...

[View in documentation](attention_visualizer.py_docs.md)

### `_ModelWrapper`

Occurrences: 2

Context: ...      self.mapped_cls = mapped_cls          class _ModelWrapper(mapped_cls, nn.Module):             def __init__(...

[View in documentation](attention_visualizer.py_docs.md)

### `__call__`

Occurrences: 1

Context: ... model_name         self.config = config      def __call__(self, input_sentence: str, suffix=""):         se...

[View in documentation](attention_visualizer.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...(output)   class AttentionMaskVisualizer:     def __init__(self, model_name: str):         config = AutoConf...

[View in documentation](attention_visualizer.py_docs.md)

### `_get_model_class`

Occurrences: 3

Context: ...ausal_mask from ..models.auto.auto_factory import _get_model_class from ..models.auto.configuration_auto import Auto...

[View in documentation](attention_visualizer.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...okens([processor.image_token_id])[0]              attention_mask = inputs["attention_mask"]             if "token_...

[View in documentation](attention_visualizer.py_docs.md)

### `auto_factory`

Occurrences: 1

Context: ...tils import create_causal_mask from ..models.auto.auto_factory import _get_model_class from ..models.auto.config...

[View in documentation](attention_visualizer.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...entation = "eager"         model.train()          batch_size, seq_length = attention_mask.shape         input_...

[View in documentation](attention_visualizer.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...fig.hidden_size), dtype=self.model.dtype)         cache_position = torch.arange(seq_length)          causal_mask =...

[View in documentation](attention_visualizer.py_docs.md)

### `causal_mask`

Occurrences: 3

Context: ...ache_position = torch.arange(seq_length)          causal_mask = create_causal_mask(             config=model.co...

[View in documentation](attention_visualizer.py_docs.md)

### `colored_word`

Occurrences: 2

Context: ..._repr = repr(word).ljust(max_word_length)         colored_word = f"{YELLOW}{word_repr}{RESET}" if img_token in w...

[View in documentation](attention_visualizer.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...actory import _get_model_class from ..models.auto.configuration_auto import AutoConfig from ..models.auto.modeling_aut...

[View in documentation](attention_visualizer.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 3

Context: ...                image_token = processor.tokenizer.convert_ids_to_tokens([processor.image_token_id])[0]              if im...

[View in documentation](attention_visualizer.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...rom PIL import Image  from ..masking_utils import create_causal_mask from ..models.auto.auto_factory import _get_model...

[View in documentation](attention_visualizer.py_docs.md)

### `dummy_module`

Occurrences: 1

Context: ...    nn.Module.__init__(self)                 self.dummy_module = nn.Linear(1, 1)                 self.config = c...

[View in documentation](attention_visualizer.py_docs.md)

### `f_string`

Occurrences: 5

Context: ...ken_type_ids"     output.append(" " + legend)     f_string = " " * (max_word_length + 5) + "Attention Matrix...

[View in documentation](attention_visualizer.py_docs.md)

### `first_img_idx`

Occurrences: 7

Context: ...ngth = max(len(repr(word)) for word in words)     first_img_idx = 0     output = []      for i, k in enumerate(wo...

[View in documentation](attention_visualizer.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...       img = Image.open(io.BytesIO(httpx.get(img, follow_redirects=True).content))             image_seq_length = 5 ...

[View in documentation](attention_visualizer.py_docs.md)

### `from`

Occurrences: 9

Context: ...ations under the License. import io  import httpx from PIL import Image  from ..masking_utils import cre...

[View in documentation](attention_visualizer.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...lf, model_name: str):         config = AutoConfig.from_pretrained(model_name)         self.image_token = "<img>"   ...

[View in documentation](attention_visualizer.py_docs.md)

### `generate_attention_matrix_from_mask`

Occurrences: 2

Context: ...3[0m" BLACK_SQUARE = "■" WHITE_SQUARE = "⬚"   def generate_attention_matrix_from_mask(     words, mask, img_token="<img>", sliding_wind...

[View in documentation](attention_visualizer.py_docs.md)

### `get_text_config`

Occurrences: 2

Context: ...f.image_token = "<img>"         if hasattr(config.get_text_config(), "sliding_window"):             self.sliding_wi...

[View in documentation](attention_visualizer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...torch.zeros((batch_size, seq_length, model.config.hidden_size), dtype=self.model.dtype)         cache_position ...

[View in documentation](attention_visualizer.py_docs.md)

### `httpx`

Occurrences: 2

Context: ... limitations under the License. import io  import httpx from PIL import Image  from ..masking_utils impor...

[View in documentation](attention_visualizer.py_docs.md)

### `image_seq_length`

Occurrences: 9

Context: ...<img>", sliding_window=None, token_type_ids=None, image_seq_length=None ):     """     Generates an attention matrix...

[View in documentation](attention_visualizer.py_docs.md)

### `image_token`

Occurrences: 9

Context: ...toConfig.from_pretrained(model_name)         self.image_token = "<img>"         if hasattr(config.get_text_conf...

[View in documentation](attention_visualizer.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...cessor.tokenizer.convert_ids_to_tokens([processor.image_token_id])[0]              if image_token:                ...

[View in documentation](attention_visualizer.py_docs.md)

### `img_token`

Occurrences: 11

Context: ...rate_attention_matrix_from_mask(     words, mask, img_token="<img>", sliding_window=None, token_type_ids=None...

[View in documentation](attention_visualizer.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...port TOKENIZER_MAPPING_NAMES, AutoTokenizer from .import_utils import is_torch_available   if is_torch_available...

[View in documentation](attention_visualizer.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...h_size, seq_length = attention_mask.shape         input_embeds = torch.zeros((batch_size, seq_length, model.conf...

[View in documentation](attention_visualizer.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...processor.tokenizer.convert_ids_to_tokens(inputs["input_ids"][0])         elif self.config.model_type in TOKE...

[View in documentation](attention_visualizer.py_docs.md)

### `input_sentence`

Occurrences: 8

Context: ...     self.config = config      def __call__(self, input_sentence: str, suffix=""):         self.visualize_attentio...

[View in documentation](attention_visualizer.py_docs.md)

### `is_special`

Occurrences: 2

Context: ...    )      if token_type_ids is not None:         is_special = token_type_ids == 1         token_type_buckets ...

[View in documentation](attention_visualizer.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...NG_NAMES, AutoTokenizer from .import_utils import is_torch_available   if is_torch_available():     import torch     i...

[View in documentation](attention_visualizer.py_docs.md)

### `mapped_cls`

Occurrences: 8

Context: ... "sliding_window", None)         try:             mapped_cls = _get_model_class(config, MODEL_MAPPING)        ...

[View in documentation](attention_visualizer.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...rt io  import httpx from PIL import Image  from ..masking_utils import create_causal_mask from ..models.auto.auto...

[View in documentation](attention_visualizer.py_docs.md)

### `max_word_length`

Occurrences: 4

Context: ...  mask = mask[0, 0, :, :]      n = len(words)     max_word_length = max(len(repr(word)) for word in words)     firs...

[View in documentation](attention_visualizer.py_docs.md)

### `model_name`

Occurrences: 6

Context: ...s AttentionMaskVisualizer:     def __init__(self, model_name: str):         config = AutoConfig.from_pretraine...

[View in documentation](attention_visualizer.py_docs.md)

### `model_type`

Occurrences: 5

Context: ...   image_seq_length = None         if self.config.model_type in PROCESSOR_MAPPING_NAMES:             img = "ht...

[View in documentation](attention_visualizer.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...uration_auto import AutoConfig from ..models.auto.modeling_auto import MODEL_FOR_PRETRAINING_MAPPING, MODEL_MAPPI...

[View in documentation](attention_visualizer.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...       cache_position=cache_position,             past_key_values=None,         )          if causal_mask is not No...

[View in documentation](attention_visualizer.py_docs.md)

### `processing_auto`

Occurrences: 1

Context: ...RAINING_MAPPING, MODEL_MAPPING from ..models.auto.processing_auto import PROCESSOR_MAPPING_NAMES, AutoProcessor fro...

[View in documentation](attention_visualizer.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...         self.model.to(config.dtype)         self.repo_id = model_name         self.config = config      de...

[View in documentation](attention_visualizer.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...r(images=img, text=input_sentence, suffix=suffix, return_tensors="pt")              self.image_token = processor.t...

[View in documentation](attention_visualizer.py_docs.md)

### `row_display`

Occurrences: 2

Context: ...SET}" if img_token in word else word_repr         row_display = " ".join(             f"{YELLOW}{BLACK_SQUARE}{...

[View in documentation](attention_visualizer.py_docs.md)

### `row_dummy`

Occurrences: 2

Context: ...else 0 for j in range(n)] for i in range(n)]      row_dummy = " ".join(         f"{YELLOW}{BLACK_SQUARE}{RESE...

[View in documentation](attention_visualizer.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...eager"         model.train()          batch_size, seq_length = attention_mask.shape         input_embeds = tor...

[View in documentation](attention_visualizer.py_docs.md)

### `side_border`

Occurrences: 2

Context: ...   )  # Box width adjusted to text length         side_border = "##"         print(f"\n{top_bottom_border}")   ...

[View in documentation](attention_visualizer.py_docs.md)

### `sliding_window`

Occurrences: 11

Context: ...ix_from_mask(     words, mask, img_token="<img>", sliding_window=None, token_type_ids=None, image_seq_length=None ...

[View in documentation](attention_visualizer.py_docs.md)

### `sliding_window_mask`

Occurrences: 3

Context: ...g window mask (size = 4), excluding img_token     sliding_window_mask = None     if sliding_window is not None:        ...

[View in documentation](attention_visualizer.py_docs.md)

### `sliding_window_row`

Occurrences: 3

Context: ...E             for j in range(n)         )         sliding_window_row = ""         if sliding_window is not None:      ...

[View in documentation](attention_visualizer.py_docs.md)

### `token_type_buckets`

Occurrences: 5

Context: ...         is_special = token_type_ids == 1         token_type_buckets = torch.where(             (token_type_ids.cumsum...

[View in documentation](attention_visualizer.py_docs.md)

### `token_type_ids`

Occurrences: 11

Context: ...ds, mask, img_token="<img>", sliding_window=None, token_type_ids=None, image_seq_length=None ):     """     Genera...

[View in documentation](attention_visualizer.py_docs.md)

### `tokenization_auto`

Occurrences: 1

Context: ...R_MAPPING_NAMES, AutoProcessor from ..models.auto.tokenization_auto import TOKENIZER_MAPPING_NAMES, AutoTokenizer fro...

[View in documentation](attention_visualizer.py_docs.md)

### `top_bottom_border`

Occurrences: 5

Context: ...nd(batch_size, 1, seq_length, seq_length)         top_bottom_border = "##" * (             len(f"Attention visualizat...

[View in documentation](attention_visualizer.py_docs.md)

### `torch`

Occurrences: 7

Context: ...h_available   if is_torch_available():     import torch     import torch.nn as nn  # Print the matrix wit...

[View in documentation](attention_visualizer.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...is_torch_available():     import torch     import torch.nn as nn  # Print the matrix with words as row label...

[View in documentation](attention_visualizer.py_docs.md)

### `vertical_header`

Occurrences: 6

Context: ...ing Window Mask"     output.append(f_string)      vertical_header = []     for idx, word in enumerate(words):      ...

[View in documentation](attention_visualizer.py_docs.md)

### `visualize_attention_mask`

Occurrences: 2

Context: ...lf, input_sentence: str, suffix=""):         self.visualize_attention_mask(input_sentence, suffix=suffix)      def visualize...

[View in documentation](attention_visualizer.py_docs.md)

### `word_repr`

Occurrences: 3

Context: ...   )     for i, word in enumerate(words):         word_repr = repr(word).ljust(max_word_length)         color...

[View in documentation](attention_visualizer.py_docs.md)

