# Keywords: convert_ernie4_5_tokenizer.py

**File**: `src/transformers/models/ernie4_5/convert_ernie4_5_tokenizer.py`
**Keywords extracted**: 36

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--repo_name",...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright (c) 2025 HuggingFace Inc. team. All Rights Reserved. # # Licensed unde...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `LlamaTokenizer`

Occurrences: 2

Context: ...cense.  import argparse  from transformers import LlamaTokenizer, LlamaTokenizerFast   DEFAULT_CHAT_TEMPLATE = '{%...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...rgparse  from transformers import LlamaTokenizer, LlamaTokenizerFast   DEFAULT_CHAT_TEMPLATE = '{%- if not add_generat...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--repo_name",         help="Name of the...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `add_bos_token`

Occurrences: 1

Context: ...ntence|>",         mask_token="<mask:1>",         add_bos_token=False,         add_prefix_space=False,         ch...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `add_generation_prompt`

Occurrences: 3

Context: ...kenizerFast   DEFAULT_CHAT_TEMPLATE = '{%- if not add_generation_prompt is defined -%}\n    {%- set add_generation_prompt...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...="<mask:1>",         add_bos_token=False,         add_prefix_space=False,         chat_template=DEFAULT_CHAT_TEMPLAT...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ... token in DEFAULT_TEXT_ADD_TOKENS:         hf_tok.add_tokens([token], special_tokens=True)      # save slow mo...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse  from transformers import LlamaTokenizer, LlamaTo...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `auto_map`

Occurrences: 1

Context: ...l_max_length = 131072     hf_tok.init_kwargs.pop("auto_map", None)     # special tokens which we need to map...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `begin_of_sentence`

Occurrences: 2

Context: ..._token is defined -%}\n    {%- set cls_token = "<|begin_of_sentence|>" -%}\n{%- endif -%}\n{%- if not sep_token is de...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...en=False,         add_prefix_space=False,         chat_template=DEFAULT_CHAT_TEMPLATE,         legacy=True,     )...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ...tion_prompt = true -%}\n{%- endif -%}\n{%- if not cls_token is defined -%}\n    {%- set cls_token = "<|begin_...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `end_of_sentence`

Occurrences: 2

Context: ..._token is defined -%}\n    {%- set sep_token = "<|end_of_sentence|>" -%}\n{%- endif -%}\n{{- cls_token -}}\n{%- for...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... parser.parse_args()      hf_tok = LlamaTokenizer.from_pretrained(         args.repo_name,         pad_token="<unk>...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `from_slow`

Occurrences: 1

Context: ...erFast.from_pretrained("/tmp/ernie4_5_tokenizer", from_slow=True)     hf_tok_fast.save_pretrained(args.output...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `header_end_token`

Occurrences: 1

Context: ...r_start_token", None)     hf_tok.init_kwargs.pop("header_end_token", None)     hf_tok.init_kwargs.pop("sys_start_tok...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `header_start_token`

Occurrences: 1

Context: ...pecial tokens instead     hf_tok.init_kwargs.pop("header_start_token", None)     hf_tok.init_kwargs.pop("header_end_to...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `hf_tok`

Occurrences: 9

Context: ...nizer",     )     args = parser.parse_args()      hf_tok = LlamaTokenizer.from_pretrained(         args.re...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `hf_tok_fast`

Occurrences: 2

Context: ...ok.save_pretrained("/tmp/ernie4_5_tokenizer")     hf_tok_fast = LlamaTokenizerFast.from_pretrained("/tmp/ernie4...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `init_kwargs`

Occurrences: 5

Context: ...)     hf_tok.model_max_length = 131072     hf_tok.init_kwargs.pop("auto_map", None)     # special tokens which ...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `mask_token`

Occurrences: 1

Context: ...         sep_token="<|end_of_sentence|>",         mask_token="<mask:1>",         add_bos_token=False,         ...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `model_max_length`

Occurrences: 1

Context: ...T_TEMPLATE,         legacy=True,     )     hf_tok.model_max_length = 131072     hf_tok.init_kwargs.pop("auto_map", N...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `output_dir`

Occurrences: 3

Context: ...="Whether or not to push the model to the hub at `output_dir` instead of saving it locally.",         action="...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ....from_pretrained(         args.repo_name,         pad_token="<unk>",         cls_token="<|begin_of_sentence|>...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... to write the tokenizer",     )     args = parser.parse_args()      hf_tok = LlamaTokenizer.from_pretrained(  ...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...se-PT",     )     parser.add_argument(         "--push_to_hub",         help="Whether or not to push the model ...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `repo_name`

Occurrences: 2

Context: ...umentParser()     parser.add_argument(         "--repo_name",         help="Name of the repo where the tokeni...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ve slow model and convert on load time     hf_tok.save_pretrained("/tmp/ernie4_5_tokenizer")     hf_tok_fast = Llam...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `sep_token`

Occurrences: 4

Context: ...gin_of_sentence|>" -%}\n{%- endif -%}\n{%- if not sep_token is defined -%}\n    {%- set sep_token = "<|end_of...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `special_tokens`

Occurrences: 1

Context: ...XT_ADD_TOKENS:         hf_tok.add_tokens([token], special_tokens=True)      # save slow model and convert on load ...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...` instead of saving it locally.",         action="store_true",         default=False,     )     parser.add_arg...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `sys_end_token`

Occurrences: 1

Context: ...s_start_token", None)     hf_tok.init_kwargs.pop("sys_end_token", None)     for token in DEFAULT_TEXT_ADD_TOKENS:...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `sys_start_token`

Occurrences: 1

Context: ...der_end_token", None)     hf_tok.init_kwargs.pop("sys_start_token", None)     hf_tok.init_kwargs.pop("sys_end_token...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...tations under the License.  import argparse  from transformers import LlamaTokenizer, LlamaTokenizerFast   DEFAU...

[View in documentation](convert_ernie4_5_tokenizer.py_docs.md)

