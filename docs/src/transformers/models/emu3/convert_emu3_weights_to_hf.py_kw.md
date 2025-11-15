# Keywords: convert_emu3_weights_to_hf.py

**File**: `src/transformers/models/emu3/convert_emu3_weights_to_hf.py`
**Keywords extracted**: 140

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ult_{i}.png")   def main():     parser = argparse.ArgumentParser()     parser.add_argument(         "--vq_model_id...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ... PIL import Image  from transformers import (     AutoModel,     AutoModelForCausalLM,     AutoTokenizer,    ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...rt (     AutoModel,     AutoModelForCausalLM,     AutoTokenizer,     Emu3Config,     Emu3ForConditionalGeneration...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `ByteLevel`

Occurrences: 2

Context: ..._ok=True)      pre_tokenizer = {         "type": "ByteLevel",         "add_prefix_space": False,         "tri...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `Emu3ForConditionalGeneration`

Occurrences: 6

Context: ...rCausalLM,     AutoTokenizer,     Emu3Config,     Emu3ForConditionalGeneration,     Emu3ImageProcessor,     Emu3Processor,     E...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `GenerationConfig`

Occurrences: 2

Context: ...essor,     Emu3Processor,     Emu3TextConfig,     GenerationConfig, ) from transformers.models.gpt2.tokenization_gpt...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The Emu team, BAAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `Image`

Occurrences: 4

Context: ...elerate import init_empty_weights from PIL import Image  from transformers import (     AutoModel,     Au...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...mport json import os import re from typing import Optional  import requests import torch from accelerate imp...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `SiglipAttention`

Occurrences: 1

Context: ...name QKV proj for the VQ-VAE model because we use SiglipAttention     r"\.q\.": ".q_proj.",     r"\.k\.": ".k_proj....

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `VisionTokenizer`

Occurrences: 2

Context: ...u3_weights_to_hf.py \     --vq_model_id BAAI/Emu3-VisionTokenizer --llm_model_id BAAI/Emu3-Chat --output_dir /outpu...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...mport Optional  import requests import torch from accelerate import init_empty_weights from PIL import Image  ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--vq_model_id",         help="Model ID ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `add_generation_prompt`

Occurrences: 2

Context: ...ration %}{% endfor %}{% endif %}{% endfor %}{% if add_generation_prompt %}{{ 'ASSISTANT:' }}{% endif %}"   # Tiktoken to ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `add_prefix_space`

Occurrences: 3

Context: ...g.json     tokenizer_config_template = {         "add_prefix_space": False,         "bos_token": "<|extra_203|>",   ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `added_tokens`

Occurrences: 4

Context: ..., merges = generate_vocab_and_merges(encoder)     added_tokens = [         {             "id": id,             "...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...          },         ]         prompt = processor.apply_chat_template(conversation, add_generation_prompt=True)        ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import json import os import re from typing impor...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ...tion = torch.nonzero(input_ids == image_token_id, as_tuple=True)[0][0]             offset = input_ids.shape[...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...        negative_prompt_attention_mask=neg_inputs.attention_mask,         )          image = model.decode_image_to...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `attn_norm`

Occurrences: 1

Context: ...ttention modules     r"mid\.attn_1\.norm\.": "mid.attn_norm.",     r"attn\.0\.norm\.": "attn_norms.0.",     r...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `attn_norms`

Occurrences: 4

Context: ...rm\.": "mid.attn_norm.",     r"attn\.0\.norm\.": "attn_norms.0.",     r"attn\.1\.norm\.": "attn_norms.1.",    ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ..._sample=False)         generated_text = processor.batch_decode(out[:, length:], skip_special_tokens=True)[0]    ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `batch_id`

Occurrences: 1

Context: ...mage_tokens          def prefix_allowed_tokens_fn(batch_id, input_ids):             height, width = HEIGHT, ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `boi_token`

Occurrences: 1

Context: ...ns = {         "image_token": "<image>",         "boi_token": "<|image start|>",         "eoi_token": "<|imag...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...e = {         "add_prefix_space": False,         "bos_token": "<|extra_203|>",         "clean_up_tokenization...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `byte_encoder`

Occurrences: 2

Context: ...cessor.from_pretrained("/output/path") ```  """   byte_encoder = bytes_to_unicode() CHAT_TEMPLATE = "{% for mess...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `byte_fallback`

Occurrences: 1

Context: ...: "",             "fuse_unk": False,             "byte_fallback": False,             "vocab": vocab,             ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `bytes_to_unicode`

Occurrences: 2

Context: ...transformers.models.gpt2.tokenization_gpt2 import bytes_to_unicode   """ Sample usage:  ``` python src/transformers/...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ...u3Processor(image_processor, tokenizer_converted, chat_template=CHAT_TEMPLATE)     processor.save_pretrained(outp...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...e,         "bos_token": "<|extra_203|>",         "clean_up_tokenization_spaces": False,         "eos_token": "<|extra_204|>",   ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `continuing_subword_prefix`

Occurrences: 1

Context: ...None,             "unk_token": None,             "continuing_subword_prefix": "",             "end_of_word_suffix": "",      ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `convert_model`

Occurrences: 2

Context: ...dict[key] = value     return new_state_dict   def convert_model(vq_model_id, llm_model_id, output_dir, hub_model_...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `convert_state_dict_to_hf`

Occurrences: 3

Context: ...k.up.",     r"\.mid\.": ".middle_block.", }   def convert_state_dict_to_hf(old_state_dict, new_state_dict):     for key, val...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `convert_tiktoken`

Occurrences: 2

Context: ...r._special_tokens)     return vocab, merges   def convert_tiktoken(tokenizer, output_dir):     encoder = tokenizer.t...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `decode_image_tokens`

Occurrences: 1

Context: ....attention_mask,         )          image = model.decode_image_tokens(out[:, inputs.input_ids.shape[1] :], height=HEIGH...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...from_pretrained(output_dir, dtype=torch.bfloat16, device_map="auto")         processor = Emu3Processor.from_pr...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...generation_config = GenerationConfig(             do_sample=True,             top_k=2048,             max_new...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `down_block`

Occurrences: 1

Context: ...parate classes for readability     r"\.down\.": ".down_block.down.",     r"\.up\.": ".up_block.up.",     r"\.m...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `end_of_word_suffix`

Occurrences: 1

Context: ...    "continuing_subword_prefix": "",             "end_of_word_suffix": "",             "fuse_unk": False,             ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `ensure_ascii`

Occurrences: 4

Context: ...8") as fp:         json.dump(vocab, fp, indent=2, ensure_ascii=False)      with open(os.path.join(output_dir, "t...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `eof_token`

Occurrences: 1

Context: ...image_wrapper_token": "<|image token|>",         "eof_token": "<|extra_201|>",     }     tokenizer_converted ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `eof_token_id`

Occurrences: 2

Context: ...extra_200|>", return_tensors="pt")[0]             eof_token_id = processor.tokenizer.encode("<|extra_201|>", ret...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `eoi_token`

Occurrences: 1

Context: ...         "boi_token": "<|image start|>",         "eoi_token": "<|image end|>",         "image_wrapper_token":...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `eoi_token_id`

Occurrences: 2

Context: ...urn_tensors="pt")[0].to(model.device)             eoi_token_id = processor.tokenizer.encode("<|image end|>", ret...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `eol_token_id`

Occurrences: 2

Context: ...endoftext|>", return_tensors="pt")[0]             eol_token_id = processor.tokenizer.encode("<|extra_200|>", ret...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...  "clean_up_tokenization_spaces": False,         "eos_token": "<|extra_204|>",         "pad_token": "<|endoft...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ..._id=processor.tokenizer.pad_token_id,             eos_token_id=processor.tokenizer.eos_token_id,         )      ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...rue,         }     )      os.makedirs(output_dir, exist_ok=True)      pre_tokenizer = {         "type": "Byt...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `extra_special_tokens`

Occurrences: 3

Context: ...vert_tiktoken(tokenizer_tiktoken, output_dir)     extra_special_tokens = {         "image_token": "<image>",         "bo...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 11

Context: ...u3Processor  model = Emu3ForConditionalGeneration.from_pretrained("/output/path") processor = Emu3Processor.from_pr...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `fuse_unk`

Occurrences: 1

Context: ...           "end_of_word_suffix": "",             "fuse_unk": False,             "byte_fallback": False,     ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `generate_vocab_and_merges`

Occurrences: 2

Context: ...1]] + parts[min_idx + 2 :]     return parts   def generate_vocab_and_merges(encoder):     mergeable_ranks = encoder._mergeabl...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...puts, max_new_tokens=40, do_sample=False)         generated_text = processor.batch_decode(out[:, length:], skip_sp...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...onditionalGeneration(config=config)         model.generation_config = GenerationConfig(             do_sample=True,  ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `https`

Occurrences: 4

Context: ...or char in b.decode("latin-1")])   # Adapted from https://github.com/openai/tiktoken/issues/60#issuecomme...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `hub_model_id`

Occurrences: 7

Context: ...vert_model(vq_model_id, llm_model_id, output_dir, hub_model_id=None, test_inference=False):     os.makedirs(outp...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...   tokenizer_converted.padding_side = "left"      image_processor = Emu3ImageProcessor.from_pretrained(vq_model_id)...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `image_sizes`

Occurrences: 3

Context: ...return_tensors="pt").to(device="cuda:0")          image_sizes = inputs.pop("image_sizes")         HEIGHT, WIDTH...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `image_token`

Occurrences: 1

Context: ...output_dir)     extra_special_tokens = {         "image_token": "<image>",         "boi_token": "<|image start|...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...        visual_tokens = VISUAL_TOKENS             image_token_id = processor.tokenizer.encode("<|image token|>", r...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `image_tokens`

Occurrences: 1

Context: ...         VISUAL_TOKENS = model.vocabulary_mapping.image_tokens          def prefix_allowed_tokens_fn(batch_id, i...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `image_wrapper_token`

Occurrences: 1

Context: ...",         "eoi_token": "<|image end|>",         "image_wrapper_token": "<|image token|>",         "eof_token": "<|extr...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `init_empty_weights`

Occurrences: 2

Context: ...port requests import torch from accelerate import init_empty_weights from PIL import Image  from transformers import (...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...l.device, torch.bfloat16)         length = inputs.input_ids.shape[1]          out = model.generate(**inputs, ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `json`

Occurrences: 13

Context: ...tations under the License. import argparse import json import os import re from typing import Optional  ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...tention     r"\.q\.": ".q_proj.",     r"\.k\.": ".k_proj.",     r"\.v\.": ".v_proj.",     r"\.proj_out\.":...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `llm_model_id`

Occurrences: 9

Context: ...y \     --vq_model_id BAAI/Emu3-VisionTokenizer --llm_model_id BAAI/Emu3-Chat --output_dir /output/path ```  The...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...     "^quantize": "model.vqmodel.quantize",     r"lm_head\.weight": "lm_head.weight",     # rename QKV proj...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...(model_vqgan.state_dict(), state_dict)      model.load_state_dict(state_dict, assign=True, strict=True)     model.s...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ..._sample=True,             top_k=2048,             max_new_tokens=50_000,             pad_token_id=processor.tokeni...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...ocab"]      text_config = Emu3TextConfig(         max_position_embeddings=model_llm.config.max_position_embeddings,        ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `max_rank`

Occurrences: 4

Context: ...(mergeable_ranks: dict[bytes, int], token: bytes, max_rank: Optional[int] = None):     parts = [bytes([b]) f...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `mergeable_ranks`

Occurrences: 5

Context: ...iktoken/issues/60#issuecomment-1499977960 def bpe(mergeable_ranks: dict[bytes, int], token: bytes, max_rank: Option...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `middle_block`

Occurrences: 1

Context: ...    r"\.up\.": ".up_block.up.",     r"\.mid\.": ".middle_block.", }   def convert_state_dict_to_hf(old_state_dic...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `min_idx`

Occurrences: 7

Context: ...ytes([b]) for b in token]     while True:         min_idx = None         min_rank = None         for i, pai...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `min_rank`

Occurrences: 6

Context: ...n]     while True:         min_idx = None         min_rank = None         for i, pair in enumerate(zip(parts...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `model_llm`

Occurrences: 3

Context: ...ave_pretrained(output_dir)      # load models     model_llm = AutoModelForCausalLM.from_pretrained(         l...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `model_vqgan`

Occurrences: 2

Context: ...del_id,         trust_remote_code=True,     )     model_vqgan = AutoModel.from_pretrained(vq_model_id, trust_re...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `neg_inputs`

Occurrences: 3

Context: ... signature, watermark, username, blurry."         neg_inputs = processor(text=[neg_prompt] * 2, return_tensors...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `neg_prompt`

Occurrences: 2

Context: ...o(device="cuda:0", dtype=torch.bfloat16)          neg_prompt = "lowres, bad anatomy, bad hands, text, error, m...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `negative_prompt_attention_mask`

Occurrences: 1

Context: ...tive_prompt_ids=neg_inputs.input_ids,             negative_prompt_attention_mask=neg_inputs.attention_mask,         )          ima...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `negative_prompt_ids`

Occurrences: 1

Context: ...d_tokens_fn=prefix_allowed_tokens_fn,             negative_prompt_ids=neg_inputs.input_ids,             negative_prompt...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `new_pattern`

Occurrences: 2

Context: ...value = value.squeeze()          for old_pattern, new_pattern in KEYS_TO_MODIFY_MAPPING.items():             ke...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `new_state_dict`

Occurrences: 3

Context: ... }   def convert_state_dict_to_hf(old_state_dict, new_state_dict):     for key, value in old_state_dict.items():  ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `old_pattern`

Occurrences: 2

Context: ...             value = value.squeeze()          for old_pattern, new_pattern in KEYS_TO_MODIFY_MAPPING.items():  ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `old_state_dict`

Occurrences: 2

Context: ....middle_block.", }   def convert_state_dict_to_hf(old_state_dict, new_state_dict):     for key, value in old_state...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...     r"\.v\.": ".v_proj.",     r"\.proj_out\.": ".out_proj.",     # move the attention norms outside of atte...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `output_dir`

Occurrences: 22

Context: ...3-VisionTokenizer --llm_model_id BAAI/Emu3-Chat --output_dir /output/path ```  Thereafter, models can be loade...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...e,         "eos_token": "<|extra_204|>",         "pad_token": "<|endoftext|>",     }     tokenizer_config_tem...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...8,             max_new_tokens=50_000,             pad_token_id=processor.tokenizer.pad_token_id,             eos...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...ens=extra_special_tokens)     tokenizer_converted.padding_side = "left"      image_processor = Emu3ImageProcesso...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...'s converted correctly.",     )     args = parser.parse_args()     convert_model(         vq_model_id=args.vq_...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...ecision         for i, image in enumerate(images["pixel_values"]):             image.save(f"result_{i}.png")   d...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `post_processor`

Occurrences: 1

Context: ...         "pre_tokenizer": pre_tokenizer,         "post_processor": None,         "decoder": {             "type": ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `post_quant_conv`

Occurrences: 2

Context: ...",     "^decoder": "model.vqmodel.decoder",     "^post_quant_conv": "model.vqmodel.post_quant_conv",     "^quant_co...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `pre_tokenizer`

Occurrences: 3

Context: ...      os.makedirs(output_dir, exist_ok=True)      pre_tokenizer = {         "type": "ByteLevel",         "add_pre...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 3

Context: ...odel.vocabulary_mapping.image_tokens          def prefix_allowed_tokens_fn(batch_id, input_ids):             height, width =...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `proj_out`

Occurrences: 2

Context: ....": ".k_proj.",     r"\.v\.": ".v_proj.",     r"\.proj_out\.": ".out_proj.",     # move the attention norms ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...)      if hub_model_id is not None:         model.push_to_hub(hub_model_id)         processor.push_to_hub(hub_m...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...el because we use SiglipAttention     r"\.q\.": ".q_proj.",     r"\.k\.": ".k_proj.",     r"\.v\.": ".v_pr...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `quant_conv`

Occurrences: 2

Context: ...ant_conv": "model.vqmodel.post_quant_conv",     "^quant_conv": "model.vqmodel.quant_conv",     "^quantize": "m...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `requests`

Occurrences: 2

Context: ... os import re from typing import Optional  import requests import torch from accelerate import init_empty_we...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `reserved_token_id`

Occurrences: 3

Context: ...ge token by taking one of the reserved tokens     reserved_token_id = vocab["<|extra_0|>"]     vocab["<image>"] = res...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `return_for_image_generation`

Occurrences: 1

Context: ...rue,             return_tensors="pt",             return_for_image_generation=True,         )         inputs = inputs.to(device...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...    inputs = processor(images=image, text=prompt, return_tensors="pt").to(model.device, torch.bfloat16)         le...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ...model_llm.config.max_position_embeddings,         rope_parameters={"rope_type": "default"},     )     config = Emu3...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `rope_type`

Occurrences: 1

Context: ...ax_position_embeddings,         rope_parameters={"rope_type": "default"},     )     config = Emu3Config(text_...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `safe_serialization`

Occurrences: 1

Context: ...trict=True)     model.save_pretrained(output_dir, safe_serialization=True)      if hub_model_id is not None:         m...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...erted, chat_template=CHAT_TEMPLATE)     processor.save_pretrained(output_dir)      # load models     model_llm = Au...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `single_word`

Occurrences: 2

Context: ... id,             "content": content,             "single_word": False,             "lstrip": False,            ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ed_text = processor.batch_decode(out[:, length:], skip_special_tokens=True)[0]          print(f"Generation for single-i...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `special_tokens_map`

Occurrences: 1

Context: ...i=False)      with open(os.path.join(output_dir, "special_tokens_map.json"), "w", encoding="utf-8") as fp:         jso...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...=processor.tokenizer.eos_token_id,         )      state_dict = {}     state_dict = convert_state_dict_to_hf(mo...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...ment(         "--test_inference",         action="store_true",         help="Whether to load the model for gen...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `test_inference`

Occurrences: 6

Context: ..._id, llm_model_id, output_dir, hub_model_id=None, test_inference=False):     os.makedirs(output_dir, exist_ok=True...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...ary_map = tokenizer_config["model"]["vocab"]      text_config = Emu3TextConfig(         max_position_embeddings...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...  KEYS_TO_MODIFY_MAPPING = {     "^model": "model.text_model",     "^encoder": "model.vqmodel.encoder",     "^...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `token_bytes_to_string`

Occurrences: 3

Context: ... Tiktoken to HF conversion, thanks for Xenova def token_bytes_to_string(b):     return "".join([byte_encoder[ord(char)] f...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...|>",     }     tokenizer_config_template.update({"tokenizer_class": "GPT2Tokenizer"})     tokenizer_config_template...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `tokenizer_config`

Occurrences: 4

Context: ...    # https://huggingface.co/Xenova/gpt2/raw/main/tokenizer_config.json     tokenizer_config_template = {         "a...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `tokenizer_config_template`

Occurrences: 5

Context: ...co/Xenova/gpt2/raw/main/tokenizer_config.json     tokenizer_config_template = {         "add_prefix_space": False,         "b...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `tokenizer_converted`

Occurrences: 3

Context: ...,         "eof_token": "<|extra_201|>",     }     tokenizer_converted = AutoTokenizer.from_pretrained(output_dir, extra...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `tokenizer_template`

Occurrences: 2

Context: ...ngface.co/Xenova/gpt2/raw/main/tokenizer.json     tokenizer_template = {         "version": "1.0",         "truncation...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `tokenizer_tiktoken`

Occurrences: 2

Context: ...st_ok=True)      # Convert and save processor     tokenizer_tiktoken = AutoTokenizer.from_pretrained(llm_model_id, tru...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...onConfig(             do_sample=True,             top_k=2048,             max_new_tokens=50_000,         ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `torch`

Occurrences: 6

Context: ...om typing import Optional  import requests import torch from accelerate import init_empty_weights from PI...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...rt init_empty_weights from PIL import Image  from transformers import (     AutoModel,     AutoModelForCausalLM,...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `transformers.models.gpt2.tokenization_gpt2`

Occurrences: 1

Context: ...     Emu3TextConfig,     GenerationConfig, ) from transformers.models.gpt2.tokenization_gpt2 import bytes_to_unicode   """ Sample usage:  ``` ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `trim_offsets`

Occurrences: 2

Context: ...vel",         "add_prefix_space": False,         "trim_offsets": True,         "use_regex": True,     }      # h...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `trust_remote_code`

Occurrences: 3

Context: ...ken = AutoTokenizer.from_pretrained(llm_model_id, trust_remote_code=True)     convert_tiktoken(tokenizer_tiktoken, ou...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ort argparse import json import os import re from typing import Optional  import requests import torch fro...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `unk_token`

Occurrences: 1

Context: ... "BPE",             "dropout": None,             "unk_token": None,             "continuing_subword_prefix": ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `up_block`

Occurrences: 1

Context: ..."\.down\.": ".down_block.down.",     r"\.up\.": ".up_block.up.",     r"\.mid\.": ".middle_block.", }   def c...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `use_regex`

Occurrences: 2

Context: ...e": False,         "trim_offsets": True,         "use_regex": True,     }      # https://huggingface.co/Xenov...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...proj.",     r"\.k\.": ".k_proj.",     r"\.v\.": ".v_proj.",     r"\.proj_out\.": ".out_proj.",     # move ...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `visual_tokens`

Occurrences: 2

Context: ...        height, width = HEIGHT, WIDTH             visual_tokens = VISUAL_TOKENS             image_token_id = proc...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `vocabulary_map`

Occurrences: 3

Context: ...e:         tokenizer_config = json.load(file)     vocabulary_map = tokenizer_config["model"]["vocab"]      text_co...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `vocabulary_mapping`

Occurrences: 1

Context: ...TH = image_sizes[0]         VISUAL_TOKENS = model.vocabulary_mapping.image_tokens          def prefix_allowed_tokens_f...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

### `vq_model_id`

Occurrences: 7

Context: ...models/emu3/convert_emu3_weights_to_hf.py \     --vq_model_id BAAI/Emu3-VisionTokenizer --llm_model_id BAAI/Emu...

[View in documentation](convert_emu3_weights_to_hf.py_docs.md)

