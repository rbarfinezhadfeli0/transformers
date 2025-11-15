# Keywords: ggml.py

**File**: `src/transformers/integrations/ggml.py`
**Keywords extracted**: 143

---

## Keyword Index

### `AddedToken`

Occurrences: 21

Context: ...nizers.models import BPE, Unigram  from .. import AddedToken from ..convert_slow_tokenizer import GemmaConvert...

[View in documentation](ggml.py_docs.md)

### `ByteFallback`

Occurrences: 3

Context: ...space):         sequence = [             decoders.ByteFallback(),             decoders.Fuse(),             decod...

[View in documentation](ggml.py_docs.md)

### `ByteLevel`

Occurrences: 2

Context: ...ma_3_tokenizer:             sequence += [decoders.ByteLevel(add_prefix_space=False, trim_offsets=False, use_r...

[View in documentation](ggml.py_docs.md)

### `GGUFGPTConverter`

Occurrences: 8

Context: ...d_prefix_space)          return tokenizer   class GGUFGPTConverter(GPT2Converter):     def __init__(self, tokenizer_...

[View in documentation](ggml.py_docs.md)

### `GGUFGemmaConverter`

Occurrences: 3

Context: ... post_processor          return tokenizer   class GGUFGemmaConverter(GemmaConverter):     def __init__(self, tokenizer...

[View in documentation](ggml.py_docs.md)

### `GGUFLlamaConverter`

Occurrences: 4

Context: ...self.unk_token_id = self.unknown_token_id   class GGUFLlamaConverter(LlamaConverter):     def __init__(self, tokenizer...

[View in documentation](ggml.py_docs.md)

### `GGUFPhi3Converter`

Occurrences: 2

Context: ...     ]         )         return tokenizer   class GGUFPhi3Converter(LlamaConverter):     def __init__(self, tokenizer...

[View in documentation](ggml.py_docs.md)

### `GGUFQwen2Converter`

Occurrences: 5

Context: ...rs.Sequence([])          return tokenizer   class GGUFQwen2Converter(Qwen2Converter):     def __init__(self, tokenizer...

[View in documentation](ggml.py_docs.md)

### `GGUFT5Converter`

Occurrences: 3

Context: ...d(vocab, merges)         return tokenizer   class GGUFT5Converter(T5Converter):     def __init__(self, tokenizer_di...

[View in documentation](ggml.py_docs.md)

### `GGUFTokenizerSkeleton`

Occurrences: 7

Context: ...value, array_data_type)     return _value   class GGUFTokenizerSkeleton:     def __init__(self, dict_):         for k, v ...

[View in documentation](ggml.py_docs.md)

### `GemmaConverter`

Occurrences: 2

Context: ...t AddedToken from ..convert_slow_tokenizer import GemmaConverter, GPT2Converter, LlamaConverter, Qwen2Converter, T...

[View in documentation](ggml.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2024 The ggml.ai team and The HuggingFace Inc. team. and pygguf author (github.com/99991) #...

[View in documentation](ggml.py_docs.md)

### `LlamaConverter`

Occurrences: 3

Context: ...w_tokenizer import GemmaConverter, GPT2Converter, LlamaConverter, Qwen2Converter, T5Converter from ..utils import ...

[View in documentation](ggml.py_docs.md)

### `LlamaTokenizer`

Occurrences: 1

Context: ...al kwargs are passed after legacy is force-set in LlamaTokenizer's             # init.             tokenizer.norma...

[View in documentation](ggml.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...transformer_tokenizer ([`~tokenization_utils_base.PreTrainedTokenizer`]):             Instance of a slow tokenizer to c...

[View in documentation](ggml.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...enizer for             [`~tokenization_utils_base.PreTrainedTokenizerFast`].      Return:         A instance of [`~tokenize...

[View in documentation](ggml.py_docs.md)

### `SpmConverter`

Occurrences: 1

Context: ...         # Copied partly from converted method in SpmConverter class         tokenizer = self.tokenizer(self.pro...

[View in documentation](ggml.py_docs.md)

### `TemplateProcessing`

Occurrences: 1

Context: ...f post_processor(self):         return processors.TemplateProcessing(             single=["$A", "</s>"],             p...

[View in documentation](ggml.py_docs.md)

### `Tokenizer`

Occurrences: 14

Context: ... array  import numpy as np from tokenizers import Tokenizer, decoders, normalizers, pre_tokenizers, processor...

[View in documentation](ggml.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...:         if data_type[0] != 9:             raise ValueError("Received multiple types, therefore expected the ...

[View in documentation](ggml.py_docs.md)

### `__init__`

Occurrences: 7

Context: ...urn _value   class GGUFTokenizerSkeleton:     def __init__(self, dict_):         for k, v in dict_.items(): ...

[View in documentation](ggml.py_docs.md)

### `_gguf_parse_value`

Occurrences: 2

Context: ...padding_token_id": "pad_token_id",     }, }   def _gguf_parse_value(_value, data_type):     if not isinstance(data_ty...

[View in documentation](ggml.py_docs.md)

### `add_prefix_space`

Occurrences: 34

Context: ..."pad_token_id",         "ggml.add_space_prefix": "add_prefix_space",     },     "tokenizer_config": {         "chat_...

[View in documentation](ggml.py_docs.md)

### `add_space_prefix`

Occurrences: 1

Context: ....padding_token_id": "pad_token_id",         "ggml.add_space_prefix": "add_prefix_space",     },     "tokenizer_confi...

[View in documentation](ggml.py_docs.md)

### `add_special_tokens`

Occurrences: 3

Context: ...f len(special_tokens) != 0:             tokenizer.add_special_tokens(special_tokens)          if len(self.proto.added_...

[View in documentation](ggml.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...f.proto.added_tokens) != 0:             tokenizer.add_tokens(                 [AddedToken(added_token, normali...

[View in documentation](ggml.py_docs.md)

### `added_token`

Occurrences: 2

Context: ...tokenizer.add_tokens(                 [AddedToken(added_token, normalized=False, special=False) for added_token...

[View in documentation](ggml.py_docs.md)

### `added_tokens`

Occurrences: 4

Context: ...len(self.tokens))]          if not hasattr(self, "added_tokens"):             self.added_tokens = []          if...

[View in documentation](ggml.py_docs.md)

### `additional_kwargs`

Occurrences: 17

Context: ...self.original_tokenizer = self.proto         self.additional_kwargs = {}         self.is_llama_3_tokenizer = getattr(...

[View in documentation](ggml.py_docs.md)

### `array`

Occurrences: 5

Context: ...ygguf with extra methods beings exposed """  from array import array  import numpy as np from tokenizers ...

[View in documentation](ggml.py_docs.md)

### `array_data_type`

Occurrences: 3

Context: ...e) == 1:         data_type = data_type[0]         array_data_type = None     else:         if data_type[0] != 9:   ...

[View in documentation](ggml.py_docs.md)

### `block_count`

Occurrences: 20

Context: ...text_length": "max_position_embeddings",         "block_count": "num_hidden_layers",         "feed_forward_leng...

[View in documentation](ggml.py_docs.md)

### `bos_token`

Occurrences: 6

Context: ... proto.unk_token_id is not None else None         bos_token = proto.tokens[proto.bos_token_id] if getattr(pro...

[View in documentation](ggml.py_docs.md)

### `bos_token_id`

Occurrences: 11

Context: ...ab_size",     },     "tokenizer": {         "ggml.bos_token_id": "bos_token_id",         "ggml.eos_token_id": "e...

[View in documentation](ggml.py_docs.md)

### `bpe_vocab`

Occurrences: 4

Context: ...         merges = self.merges(self.proto)         bpe_vocab = {word: i for i, (word, _score) in enumerate(voc...

[View in documentation](ggml.py_docs.md)

### `byte_fallback`

Occurrences: 3

Context: ...n,                 fuse_unk=True,                 byte_fallback=True,             )         )          special_to...

[View in documentation](ggml.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...space",     },     "tokenizer_config": {         "chat_template": "chat_template",         "ggml.model": "model_t...

[View in documentation](ggml.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...pace"] = None             self.additional_kwargs["clean_up_tokenization_spaces"] = True              self.additional_kwargs["leg...

[View in documentation](ggml.py_docs.md)

### `context_length`

Occurrences: 19

Context: ...del_name_or_path",     },     "llama": {         "context_length": "max_position_embeddings",         "block_count...

[View in documentation](ggml.py_docs.md)

### `conv_kernel`

Occurrences: 2

Context: ... "block_count": "num_hidden_layers",         "ssm.conv_kernel": "conv_kernel",         "ssm.state_size": "state...

[View in documentation](ggml.py_docs.md)

### `convert_gguf_tokenizer`

Occurrences: 1

Context: ...verter,     "decilm": GGUFLlamaConverter, }   def convert_gguf_tokenizer(architecture: str, tokenizer_dict) -> tuple[Token...

[View in documentation](ggml.py_docs.md)

### `convert_hf_to_gguf`

Occurrences: 2

Context: ...cpp/blob/2e2f8f093cd4fb6bbb87ba84f6b9684fa082f3fa/convert_hf_to_gguf.py#L3293-L3294         "attention.key_length": "h...

[View in documentation](ggml.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...rt BPE, Unigram  from .. import AddedToken from ..convert_slow_tokenizer import GemmaConverter, GPT2Converter, LlamaConver...

[View in documentation](ggml.py_docs.md)

### `converted`

Occurrences: 10

Context: ...      return decoders.Sequence(sequence)      def converted(self):         # Copied partly from converted met...

[View in documentation](ggml.py_docs.md)

### `d_ff`

Occurrences: 2

Context: ...t": "num_layers",         "feed_forward_length": "d_ff",         "embedding_length": "d_model",         ...

[View in documentation](ggml.py_docs.md)

### `d_kv`

Occurrences: 2

Context: ...gth": "d_model",         "attention.key_length": "d_kv",         "attention.head_count": "num_heads",   ...

[View in documentation](ggml.py_docs.md)

### `d_model`

Occurrences: 2

Context: ...ard_length": "d_ff",         "embedding_length": "d_model",         "attention.key_length": "d_kv",        ...

[View in documentation](ggml.py_docs.md)

### `data_type`

Occurrences: 15

Context: ...ken_id",     }, }   def _gguf_parse_value(_value, data_type):     if not isinstance(data_type, list):        ...

[View in documentation](ggml.py_docs.md)

### `decoder`

Occurrences: 11

Context: ...legacy = False          return tokenizer      def decoder(self, replacement, add_prefix_space):         seq...

[View in documentation](ggml.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...ount": "relative_attention_num_buckets",         "decoder_start_token_id": "decoder_start_token_id",         "vocab_size":...

[View in documentation](ggml.py_docs.md)

### `dimension_count`

Occurrences: 16

Context: ...ding_length": "hidden_size",         # NOTE: rope.dimension_count==head_dim only suitable for llama/mistral        ...

[View in documentation](ggml.py_docs.md)

### `embedding_length`

Occurrences: 20

Context: ...ed_forward_length": "intermediate_size",         "embedding_length": "hidden_size",         # NOTE: rope.dimension_c...

[View in documentation](ggml.py_docs.md)

### `eos_token`

Occurrences: 6

Context: ...os_token_id", None) is not None else None         eos_token = proto.tokens[proto.bos_token_id] if getattr(pro...

[View in documentation](ggml.py_docs.md)

### `eos_token_id`

Occurrences: 9

Context: ...ggml.bos_token_id": "bos_token_id",         "ggml.eos_token_id": "eos_token_id",         "ggml.unknown_token_id"...

[View in documentation](ggml.py_docs.md)

### `expert_count`

Occurrences: 2

Context: ...ps",         "vocab_size": "vocab_size",         "expert_count": "num_experts",         "expert_used_count": "nu...

[View in documentation](ggml.py_docs.md)

### `expert_used_count`

Occurrences: 2

Context: ...,         "expert_count": "num_experts",         "expert_used_count": "num_experts_per_tok",     },     "lfm2": {    ...

[View in documentation](ggml.py_docs.md)

### `fast_tokenizer`

Occurrences: 2

Context: ...VERTERS[tokenizer_class_name](tokenizer_dict)     fast_tokenizer = converter.converted()     return fast_tokenizer...

[View in documentation](ggml.py_docs.md)

### `feed_forward_length`

Occurrences: 19

Context: ...     "block_count": "num_hidden_layers",         "feed_forward_length": "intermediate_size",         "embedding_length"...

[View in documentation](ggml.py_docs.md)

### `freq_base`

Occurrences: 13

Context: ..."rope.dimension_count": "head_dim",         "rope.freq_base": "rope_theta",         "attention.head_count": "...

[View in documentation](ggml.py_docs.md)

### `fuse_unk`

Occurrences: 1

Context: ...             unk_token=unk_token,                 fuse_unk=True,                 byte_fallback=True,        ...

[View in documentation](ggml.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...om ..utils.logging import tqdm   logger = logging.get_logger(__name__)   GGUF_CONFIG_MAPPING = {     "general"...

[View in documentation](ggml.py_docs.md)

### `gguf`

Occurrences: 1

Context: ...ture (`str`): The model architecture derived from gguf file.         transformer_tokenizer ([`~tokenizat...

[View in documentation](ggml.py_docs.md)

### `handle_byte_fallback`

Occurrences: 1

Context: ....unk_token_id,                 byte_fallback=self.handle_byte_fallback,             )         )          normalizer = se...

[View in documentation](ggml.py_docs.md)

### `head_count`

Occurrences: 19

Context: ...rope.freq_base": "rope_theta",         "attention.head_count": "num_attention_heads",         "attention.head_...

[View in documentation](ggml.py_docs.md)

### `head_count_kv`

Occurrences: 17

Context: ...count": "num_attention_heads",         "attention.head_count_kv": "num_key_value_heads",         "attention.layer...

[View in documentation](ggml.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...dden_size",         # NOTE: rope.dimension_count==head_dim only suitable for llama/mistral         "rope.dim...

[View in documentation](ggml.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ..."intermediate_size",         "embedding_length": "hidden_size",         # NOTE: rope.dimension_count==head_dim ...

[View in documentation](ggml.py_docs.md)

### `https`

Occurrences: 4

Context: ...Inc. team. and pygguf author (github.com/99991) # https://github.com/99991/pygguf # # Licensed under the ...

[View in documentation](ggml.py_docs.md)

### `im_end`

Occurrences: 1

Context: ...lse, special=True),                 AddedToken("<|im_end|>", normalized=False, special=True),             ...

[View in documentation](ggml.py_docs.md)

### `im_start`

Occurrences: 1

Context: ...lse, special=True),                 AddedToken("<|im_start|>", normalized=False, special=True),             ...

[View in documentation](ggml.py_docs.md)

### `inner_size`

Occurrences: 1

Context: ...m.time_step_rank": "time_step_rank",         "ssm.inner_size": "intermediate_size",     },     "nemotron": {  ...

[View in documentation](ggml.py_docs.md)

### `intermediate_size`

Occurrences: 16

Context: ...m_hidden_layers",         "feed_forward_length": "intermediate_size",         "embedding_length": "hidden_size",     ...

[View in documentation](ggml.py_docs.md)

### `key_length`

Occurrences: 7

Context: ...rope.freq_base": "rope_theta",         "attention.key_length": "head_dim",         "attention.head_count": "nu...

[View in documentation](ggml.py_docs.md)

### `l_cache`

Occurrences: 1

Context: ...   "vocab_size": "vocab_size",         "shortconv.l_cache": "conv_L_cache",     },     "qwen3": {         "...

[View in documentation](ggml.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ..._heads",         "attention.layer_norm_epsilon": "layer_norm_eps",         "vocab_size": "vocab_size",     },     ...

[View in documentation](ggml.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 11

Context: ...   "vocab_size": "vocab_size",         "attention.layer_norm_epsilon": "layer_norm_epsilon",     },     "t5": {       ...

[View in documentation](ggml.py_docs.md)

### `layer_norm_rms_epsilon`

Occurrences: 14

Context: ...nt_kv": "num_key_value_heads",         "attention.layer_norm_rms_epsilon": "rms_norm_eps",         "vocab_size": "vocab_si...

[View in documentation](ggml.py_docs.md)

### `logging`

Occurrences: 3

Context: ..., Qwen2Converter, T5Converter from ..utils import logging from ..utils.logging import tqdm   logger = loggi...

[View in documentation](ggml.py_docs.md)

### `max_position_embeddings`

Occurrences: 16

Context: ...     },     "llama": {         "context_length": "max_position_embeddings",         "block_count": "num_hidden_layers",    ...

[View in documentation](ggml.py_docs.md)

### `merges`

Occurrences: 35

Context: ...   "ggml.token_type": "token_type",         "ggml.merges": "merges",         "ggml.bos_token_id": "bos_tok...

[View in documentation](ggml.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...ING = {     "general": {         "architecture": "model_type",         "name": "_model_name_or_path",     },  ...

[View in documentation](ggml.py_docs.md)

### `n_ctx`

Occurrences: 1

Context: ...ock_count": "n_layer",         "context_length": "n_ctx",         "embedding_length": "n_embd",         "...

[View in documentation](ggml.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...xt_length": "n_ctx",         "embedding_length": "n_embd",         "feed_forward_length": "feed_forward_le...

[View in documentation](ggml.py_docs.md)

### `n_head`

Occurrences: 2

Context: ...: "hidden_size",         "attention.head_count": "n_head",         "vocab_size": "vocab_size",         "at...

[View in documentation](ggml.py_docs.md)

### `n_layer`

Occurrences: 2

Context: ...e",     },     "bloom": {         "block_count": "n_layer",         "embedding_length": "hidden_size",     ...

[View in documentation](ggml.py_docs.md)

### `n_positions`

Occurrences: 2

Context: ...n",     },     "t5": {         "context_length": "n_positions",         "block_count": "num_layers",         "f...

[View in documentation](ggml.py_docs.md)

### `norm_eps`

Occurrences: 1

Context: ...ds",         "attention.layer_norm_rms_epsilon": "norm_eps",         "vocab_size": "vocab_size",     },     ...

[View in documentation](ggml.py_docs.md)

### `norm_epsilon`

Occurrences: 1

Context: ..._heads",         "attention.layer_norm_epsilon": "norm_epsilon",     },     "mamba": {         "vocab_size": "vo...

[View in documentation](ggml.py_docs.md)

### `normalizer`

Occurrences: 20

Context: ...self.proto)          # Tokenizer assemble         normalizer = self.normalizer(self.proto)         if normaliz...

[View in documentation](ggml.py_docs.md)

### `num_attention_heads`

Occurrences: 15

Context: ...": "rope_theta",         "attention.head_count": "num_attention_heads",         "attention.head_count_kv": "num_key_val...

[View in documentation](ggml.py_docs.md)

### `num_experts`

Occurrences: 2

Context: ...cab_size": "vocab_size",         "expert_count": "num_experts",         "expert_used_count": "num_experts_per_t...

[View in documentation](ggml.py_docs.md)

### `num_experts_per_tok`

Occurrences: 2

Context: ...nt": "num_experts",         "expert_used_count": "num_experts_per_tok",     },     "lfm2": {         "context_length": ...

[View in documentation](ggml.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...length": "d_kv",         "attention.head_count": "num_heads",         "attention.head_count_kv": "num_key_val...

[View in documentation](ggml.py_docs.md)

### `num_hidden_layers`

Occurrences: 16

Context: ...max_position_embeddings",         "block_count": "num_hidden_layers",         "feed_forward_length": "intermediate_si...

[View in documentation](ggml.py_docs.md)

### `num_key_value_heads`

Occurrences: 17

Context: ...ntion_heads",         "attention.head_count_kv": "num_key_value_heads",         "attention.layer_norm_rms_epsilon": "rm...

[View in documentation](ggml.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...t_length": "n_positions",         "block_count": "num_layers",         "feed_forward_length": "d_ff",         ...

[View in documentation](ggml.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ings exposed """  from array import array  import numpy as np from tokenizers import Tokenizer, decoders,...

[View in documentation](ggml.py_docs.md)

### `original_tokenizer`

Occurrences: 21

Context: ...GUFTokenizerSkeleton(tokenizer_dict)         self.original_tokenizer = self.proto         self.additional_kwargs = {} ...

[View in documentation](ggml.py_docs.md)

### `original_vocab`

Occurrences: 2

Context: ..._kwargs = {}      def vocab(self, proto):         original_vocab = list(zip(proto.tokens, proto.scores))         u...

[View in documentation](ggml.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...se None         )         self.additional_kwargs["pad_token"] = (             proto.tokens[proto.pad_token_id...

[View in documentation](ggml.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ..."unk_token_id",         "ggml.padding_token_id": "pad_token_id",     },     "phi3": {         "context_length": ...

[View in documentation](ggml.py_docs.md)

### `padding_token_id`

Occurrences: 3

Context: ....unknown_token_id": "unk_token_id",         "ggml.padding_token_id": "pad_token_id",     },     "phi3": {         "c...

[View in documentation](ggml.py_docs.md)

### `phi3`

Occurrences: 3

Context: ...ml.padding_token_id": "pad_token_id",     },     "phi3": {         "context_length": "max_position_embed...

[View in documentation](ggml.py_docs.md)

### `piece_l`

Occurrences: 3

Context: ...ndex in range(1, len(merge)):                     piece_l, piece_r = merge[:index], merge[index:]          ...

[View in documentation](ggml.py_docs.md)

### `piece_r`

Occurrences: 3

Context: ...ange(1, len(merge)):                     piece_l, piece_r = merge[:index], merge[index:]                   ...

[View in documentation](ggml.py_docs.md)

### `piece_score`

Occurrences: 2

Context: ...")             merges = []             for merge, piece_score in tqdm(vocab.items()):                 local = [...

[View in documentation](ggml.py_docs.md)

### `post_processor`

Occurrences: 11

Context: ...lf.decoder(replacement, add_prefix_space)         post_processor = self.post_processor()         if post_processor...

[View in documentation](ggml.py_docs.md)

### `pre_tokenizer`

Occurrences: 16

Context: ...self.original_tokenizer.add_prefix_space          pre_tokenizer = self.pre_tokenizer(replacement, add_prefix_spac...

[View in documentation](ggml.py_docs.md)

### `pre_tokenizers`

Occurrences: 2

Context: ...kenizers import Tokenizer, decoders, normalizers, pre_tokenizers, processors from tokenizers.models import BPE, Un...

[View in documentation](ggml.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 2

Context: ...on",         "attention.relative_buckets_count": "relative_attention_num_buckets",         "decoder_start_token_id": "decoder_star...

[View in documentation](ggml.py_docs.md)

### `relative_buckets_count`

Occurrences: 2

Context: ...psilon": "layer_norm_epsilon",         "attention.relative_buckets_count": "relative_attention_num_buckets",         "deco...

[View in documentation](ggml.py_docs.md)

### `rms_norm_eps`

Occurrences: 12

Context: ...ds",         "attention.layer_norm_rms_epsilon": "rms_norm_eps",         "vocab_size": "vocab_size",     },     ...

[View in documentation](ggml.py_docs.md)

### `rope_theta`

Occurrences: 13

Context: ...on_count": "head_dim",         "rope.freq_base": "rope_theta",         "attention.head_count": "num_attention_...

[View in documentation](ggml.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ..._rms_epsilon": "rms_norm_eps",         "attention.sliding_window": "sliding_window",         "vocab_size": "vocab_...

[View in documentation](ggml.py_docs.md)

### `special_tokens`

Occurrences: 8

Context: ...e_fallback=True,             )         )          special_tokens = []          if not hasattr(self.proto, "token_t...

[View in documentation](ggml.py_docs.md)

### `special_tokens_idx`

Occurrences: 2

Context: ...        # 3 stands for special tokens             special_tokens_idx = np.where(np.array(self.proto.token_type) == 3)[...

[View in documentation](ggml.py_docs.md)

### `state_size`

Occurrences: 2

Context: ...   "ssm.conv_kernel": "conv_kernel",         "ssm.state_size": "state_size",         "ssm.time_step_rank": "ti...

[View in documentation](ggml.py_docs.md)

### `time_step_rank`

Occurrences: 2

Context: ...     "ssm.state_size": "state_size",         "ssm.time_step_rank": "time_step_rank",         "ssm.inner_size": "in...

[View in documentation](ggml.py_docs.md)

### `token_type`

Occurrences: 4

Context: ...",         "ggml.scores": "scores",         "ggml.token_type": "token_type",         "ggml.merges": "merges", ...

[View in documentation](ggml.py_docs.md)

### `tokenization_utils_base`

Occurrences: 3

Context: ...from gguf file.         transformer_tokenizer ([`~tokenization_utils_base.PreTrainedTokenizer`]):             Instance of a...

[View in documentation](ggml.py_docs.md)

### `tokenizer`

Occurrences: 49

Context: ...,         "vocab_size": "vocab_size",     },     "tokenizer": {         "ggml.bos_token_id": "bos_token_id", ...

[View in documentation](ggml.py_docs.md)

### `tokenizer_class_name`

Occurrences: 2

Context: ..._utils_base.PreTrainedTokenizerFast`]     """     tokenizer_class_name = architecture     converter = GGUF_TO_FAST_CONVE...

[View in documentation](ggml.py_docs.md)

### `tokenizer_config`

Occurrences: 1

Context: ...dd_space_prefix": "add_prefix_space",     },     "tokenizer_config": {         "chat_template": "chat_template",    ...

[View in documentation](ggml.py_docs.md)

### `tokenizer_dict`

Occurrences: 16

Context: ...Converter(LlamaConverter):     def __init__(self, tokenizer_dict):         self.proto = GGUFTokenizerSkeleton(toke...

[View in documentation](ggml.py_docs.md)

### `tokenizer_type`

Occurrences: 2

Context: ...ING = {     "tokenizer": {         "ggml.model": "tokenizer_type",         "ggml.tokens": "tokens",         "ggml....

[View in documentation](ggml.py_docs.md)

### `tokenizers`

Occurrences: 3

Context: ... from array import array  import numpy as np from tokenizers import Tokenizer, decoders, normalizers, pre_toke...

[View in documentation](ggml.py_docs.md)

### `tokenizers.models`

Occurrences: 1

Context: ...ers, normalizers, pre_tokenizers, processors from tokenizers.models import BPE, Unigram  from .. import AddedToken fr...

[View in documentation](ggml.py_docs.md)

### `tqdm`

Occurrences: 2

Context: ....utils import logging from ..utils.logging import tqdm   logger = logging.get_logger(__name__)   GGUF_CO...

[View in documentation](ggml.py_docs.md)

### `transformer_tokenizer`

Occurrences: 1

Context: ...odel architecture derived from gguf file.         transformer_tokenizer ([`~tokenization_utils_base.PreTrainedTokenizer`]...

[View in documentation](ggml.py_docs.md)

### `trim_offsets`

Occurrences: 2

Context: ...ce += [decoders.ByteLevel(add_prefix_space=False, trim_offsets=False, use_regex=True)]          if add_prefix_sp...

[View in documentation](ggml.py_docs.md)

### `unk_id`

Occurrences: 2

Context: ...am(                 vocab_scores,                 unk_id=self.proto.unk_token_id,                 byte_fal...

[View in documentation](ggml.py_docs.md)

### `unk_token`

Occurrences: 8

Context: ...ord, _score) in enumerate(vocab_scores)}          unk_token = proto.tokens[proto.unk_token_id] if proto.unk_t...

[View in documentation](ggml.py_docs.md)

### `unk_token_id`

Occurrences: 13

Context: ..."eos_token_id",         "ggml.unknown_token_id": "unk_token_id",         "ggml.padding_token_id": "pad_token_id"...

[View in documentation](ggml.py_docs.md)

### `unknown_token_id`

Occurrences: 6

Context: ...ggml.eos_token_id": "eos_token_id",         "ggml.unknown_token_id": "unk_token_id",         "ggml.padding_token_id"...

[View in documentation](ggml.py_docs.md)

### `updated_vocab`

Occurrences: 5

Context: ...b = list(zip(proto.tokens, proto.scores))         updated_vocab = []          for token, score in original_vocab:...

[View in documentation](ggml.py_docs.md)

### `use_regex`

Occurrences: 2

Context: ...Level(add_prefix_space=False, trim_offsets=False, use_regex=True)]          if add_prefix_space:             ...

[View in documentation](ggml.py_docs.md)

### `value_length`

Occurrences: 2

Context: ...pe_theta",         # NOTE: Gemma2 has key_length==value_length==head_dim         # See: https://github.com/ggerg...

[View in documentation](ggml.py_docs.md)

### `vocab`

Occurrences: 16

Context: ...kens             scores = self.scores             vocab = {t: scores[i] for i, t in enumerate(tokens)}   ...

[View in documentation](ggml.py_docs.md)

### `vocab_scores`

Occurrences: 8

Context: ...o.merges      def tokenizer(self, proto):         vocab_scores = self.vocab(self.proto)         merges = self.me...

[View in documentation](ggml.py_docs.md)

### `vocab_size`

Occurrences: 36

Context: ...layer_norm_rms_epsilon": "rms_norm_eps",         "vocab_size": "vocab_size",     },     "mistral": {         "...

[View in documentation](ggml.py_docs.md)

