# Keywords: convert_openai_to_hf.py

**File**: `src/transformers/models/whisper/convert_openai_to_hf.py`
**Keywords extracted**: 148

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # # Required parameters     parser.add_argu...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `GenerationConfig`

Occurrences: 3

Context: ... tqdm import tqdm  from transformers import (     GenerationConfig,     WhisperConfig,     WhisperFeatureExtractor, ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...t to Hugging Face format.""" # Copyright 2022 The HuggingFace Inc. team and the OpenAI team. All rights reserve...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `LANGUAGES`

Occurrences: 2

Context: ...ormers.models.whisper.tokenization_whisper import LANGUAGES, bytes_to_unicode from transformers.utils.import_...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `ModuleNotFoundError`

Occurrences: 1

Context: ...kage_available("tiktoken"):                 raise ModuleNotFoundError(                     """`tiktoken` is not install...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ... default=None, type=str, help="Path to the output PyTorch model.")     parser.add_argument(         "--conv...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ...ot os.path.isfile(download_target):         raise RuntimeError(f"{download_target} exists and is not a regular f...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...to_hf(tiktoken_tokenizer_path)      with tempfile.TemporaryDirectory() as tmpdirname:         vocab_file = f"{tmpdirna...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...er.embed_positions.weights",     }:         raise ValueError(             "Only `encoder.embed_positions.weigh...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `WhisperConfig`

Occurrences: 2

Context: ...m transformers import (     GenerationConfig,     WhisperConfig,     WhisperFeatureExtractor,     WhisperForCondi...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 2

Context: ...rt (     GenerationConfig,     WhisperConfig,     WhisperFeatureExtractor,     WhisperForConditionalGeneration,     Whisper...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `WhisperForConditionalGeneration`

Occurrences: 3

Context: ...  WhisperConfig,     WhisperFeatureExtractor,     WhisperForConditionalGeneration,     WhisperProcessor,     WhisperTokenizer,     ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `WhisperProcessor`

Occurrences: 2

Context: ...tractor,     WhisperForConditionalGeneration,     WhisperProcessor,     WhisperTokenizer,     WhisperTokenizerFast, ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `WhisperTokenizer`

Occurrences: 3

Context: ...rConditionalGeneration,     WhisperProcessor,     WhisperTokenizer,     WhisperTokenizerFast, ) from transformers.mo...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `WhisperTokenizerFast`

Occurrences: 2

Context: ...,     WhisperProcessor,     WhisperTokenizer,     WhisperTokenizerFast, ) from transformers.models.whisper.tokenization_...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `_bpe`

Occurrences: 2

Context: ...ai/tiktoken/issues/60#issuecomment-1499977960 def _bpe(mergeable_ranks, token: bytes, max_rank=None) -> ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `_download`

Occurrences: 2

Context: ...data = emb.weight.data     return lin_layer   def _download(url: str, root: str) -> Any:     os.makedirs(root...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `_get_generation_config`

Occurrences: 2

Context: ...isper/main/whisper/assets/gpt2.tiktoken", }   def _get_generation_config(     is_multilingual: bool,     num_languages: in...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `_is_package_available`

Occurrences: 2

Context: ...icode from transformers.utils.import_utils import _is_package_available   _MODELS = {     "tiny.en": "https://openaipubli...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...ntParser()     # # Required parameters     parser.add_argument("--checkpoint_path", type=str, help="Path to the ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `add_tokens`

Occurrences: 2

Context: ...kenizer(vocab_file, merge_file)      hf_tokenizer.add_tokens(start_of_transcript + language_tokens + control_t...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `alignment_heads`

Occurrences: 1

Context: ...o)     if openai_version is None:         gen_cfg.alignment_heads = None         warnings.warn(             "Alignm...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import io import json import os import tempfile i...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `attn_ln`

Occurrences: 1

Context: ...j",     ".attn.value": ".self_attn.v_proj",     ".attn_ln": ".self_attn_layer_norm",     ".attn.out": ".sel...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...ctx"],         eos_token_id=endoftext_id,         bos_token_id=endoftext_id,         pad_token_id=endoftext_id, ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `bpe_ranks`

Occurrences: 3

Context: ...onvert_tiktoken_bpe_to_hf(tiktoken_url: str):     bpe_ranks = load_tiktoken_bpe(tiktoken_url)     byte_encode...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `bpe_tokens`

Occurrences: 2

Context: ...("#version: 0.2\n")             writer.writelines(bpe_tokens + "\n" for bpe_tokens in merges)          hf_toke...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `byte_encoder`

Occurrences: 2

Context: ...  bpe_ranks = load_tiktoken_bpe(tiktoken_url)     byte_encoder = bytes_to_unicode()      def token_bytes_to_stri...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `bytes_to_unicode`

Occurrences: 2

Context: ...ls.whisper.tokenization_whisper import LANGUAGES, bytes_to_unicode from transformers.utils.import_utils import _is_p...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `checkpoint_path`

Occurrences: 7

Context: ...y=True)   def convert_openai_whisper_to_tfms(     checkpoint_path, pytorch_dump_folder_path ) -> tuple[WhisperForCo...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `control_tokens`

Occurrences: 2

Context: ... = ["<|endoftext|>", "<|startoftranscript|>"]     control_tokens = [         "<|translate|>",         "<|transcrib...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `convert_openai_whisper_to_tfms`

Occurrences: 2

Context: ...io.BytesIO(model_bytes), weights_only=True)   def convert_openai_whisper_to_tfms(     checkpoint_path, pytorch_dump_folder_path ) ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `convert_preprocessor`

Occurrences: 2

Context: ...orch model.")     parser.add_argument(         "--convert_preprocessor",         type=bool,         default=False,      ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `convert_tiktoken_bpe_to_hf`

Occurrences: 2

Context: ...1]] + parts[min_idx + 2 :]     return parts   def convert_tiktoken_bpe_to_hf(tiktoken_url: str):     bpe_ranks = load_tiktoken...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `convert_tiktoken_to_hf`

Occurrences: 2

Context: ..._string, merged)))     return vocab, merges   def convert_tiktoken_to_hf(     multilingual: bool = True, num_languages: in...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `cross_attn`

Occurrences: 4

Context: ...m",     ".attn.out": ".self_attn.out_proj",     ".cross_attn.query": ".encoder_attn.q_proj",     ".cross_attn....

[View in documentation](convert_openai_to_hf.py_docs.md)

### `cross_attn_ln`

Occurrences: 1

Context: ....cross_attn.value": ".encoder_attn.v_proj",     ".cross_attn_ln": ".encoder_attn_layer_norm",     ".cross_attn.ou...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...       num_mel_bins=dimensions["n_mels"],         d_model=dimensions["n_audio_state"],         max_target_p...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `decoder_attention_heads`

Occurrences: 1

Context: ...ecoder_layers=dimensions["n_text_layer"],         decoder_attention_heads=dimensions["n_text_head"],         max_source_pos...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...vocab"],         encoder_ffn_dim=ffn_dim,         decoder_ffn_dim=ffn_dim,         num_mel_bins=dimensions["n_mels"...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...tention_heads=dimensions["n_audio_head"],         decoder_layers=dimensions["n_text_layer"],         decoder_atten...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...xt_id,         pad_token_id=endoftext_id,         decoder_start_token_id=endoftext_id + 1,     )      model = WhisperForCo...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `download_target`

Occurrences: 9

Context: ...rl)      expected_sha256 = url.split("/")[-2]     download_target = os.path.join(root, filename)      if os.path.ex...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ...   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(voca...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `embed_positions`

Occurrences: 6

Context: ...ns",     "encoder.positional_embedding": "encoder.embed_positions.weight",     "decoder.positional_embedding": "dec...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...": "encoder.layer_norm.",     "token_embedding": "embed_tokens",     "encoder.positional_embedding": "encoder.em...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...coder_layers=dimensions["n_audio_layer"],         encoder_attention_heads=dimensions["n_audio_head"],         decoder_layer...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `encoder_attn`

Occurrences: 4

Context: ...".self_attn.out_proj",     ".cross_attn.query": ".encoder_attn.q_proj",     ".cross_attn.key": ".encoder_attn.k_...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 1

Context: ...: ".encoder_attn.v_proj",     ".cross_attn_ln": ".encoder_attn_layer_norm",     ".cross_attn.out": ".encoder_attn.out_proj"...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...        vocab_size=dimensions["n_vocab"],         encoder_ffn_dim=ffn_dim,         decoder_ffn_dim=ffn_dim,        ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `encoder_layers`

Occurrences: 1

Context: ...arget_positions=dimensions["n_text_ctx"],         encoder_layers=dimensions["n_audio_layer"],         encoder_atte...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `endoftext_id`

Occurrences: 5

Context: ...set up the bos/eos/pad token ids in the model     endoftext_id = 50257 if dimensions["n_vocab"] > 51865 else 502...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...write(json.dumps(vocab, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          with open(merge_file, "w"...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...urce_positions=dimensions["n_audio_ctx"],         eos_token_id=endoftext_id,         bos_token_id=endoftext_id, ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...rl: str, root: str) -> Any:     os.makedirs(root, exist_ok=True)     filename = os.path.basename(url)      e...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `fast_tokenizer`

Occurrences: 2

Context: ...        # save fast tokenizer as well             fast_tokenizer = WhisperTokenizerFast.from_pretrained(args.pytor...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...to_hf(is_multilingual, num_languages)             feature_extractor = WhisperFeatureExtractor(                 featur...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...ractor = WhisperFeatureExtractor(                 feature_size=model.config.num_mel_bins,                 # the ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `ffn_dim`

Occurrences: 3

Context: ...rename_keys(state_dict)     tie_embeds = True     ffn_dim = state_dict["decoder.layers.0.fc1.weight"].shape...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...mlp.0": "fc1",     "mlp.2": "fc2",     "mlp_ln": "final_layer_norm",     ".attn.query": ".self_attn.q_proj",     ".a...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...whisper-large-v3"      gen_cfg = GenerationConfig.from_pretrained(repo)     if openai_version is None:         gen_...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `gen_cfg`

Occurrences: 3

Context: ...se:         repo = "openai/whisper-large-v3"      gen_cfg = GenerationConfig.from_pretrained(repo)     if o...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...ab_size - 51765 - int(is_multilingual)      model.generation_config = _get_generation_config(         is_multilingual...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `hf_tokenizer`

Occurrences: 4

Context: ..._tokens + "\n" for bpe_tokens in merges)          hf_tokenizer = WhisperTokenizer(vocab_file, merge_file)      h...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `https`

Occurrences: 15

Context: ...s_package_available   _MODELS = {     "tiny.en": "https://openaipublic.azureedge.net/main/whisper/models/...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...om typing import Any, Optional  import torch from huggingface_hub.utils import insecure_hashlib from torch import n...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `huggingface_hub.utils`

Occurrences: 1

Context: ...om typing import Any, Optional  import torch from huggingface_hub.utils import insecure_hashlib from torch import nn from...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `ignore_keys`

Occurrences: 2

Context: ...en_cfg   def remove_ignore_keys_(state_dict):     ignore_keys = ["layers", "blocks"]     for k in ignore_keys: ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...NGUAGES, bytes_to_unicode from transformers.utils.import_utils import _is_package_available   _MODELS = {     "t...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `insecure_hashlib`

Occurrences: 3

Context: ...l  import torch from huggingface_hub.utils import insecure_hashlib from torch import nn from tqdm import tqdm  from ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `is_multilingual`

Occurrences: 8

Context: ...t2.tiktoken", }   def _get_generation_config(     is_multilingual: bool,     num_languages: int = 100,     openai_v...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `json`

Occurrences: 3

Context: ...er the License.  import argparse import io import json import os import tempfile import urllib import wa...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...".self_attn.q_proj",     ".attn.key": ".self_attn.k_proj",     ".attn.value": ".self_attn.v_proj",     ".a...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `language_tokens`

Occurrences: 2

Context: ...   # these are special tokens, not normalized     language_tokens = [f"<|{k}|>" for k in list(LANGUAGES)[:num_langu...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `layer_norm`

Occurrences: 3

Context: ...coder_attn.out_proj",     "decoder.ln.": "decoder.layer_norm.",     "encoder.ln.": "encoder.layer_norm.",     ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `legacy_format`

Occurrences: 1

Context: ...er.save_pretrained(args.pytorch_dump_folder_path, legacy_format=False)      model.save_pretrained(args.pytorch_du...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `lin_layer`

Occurrences: 3

Context: ...:     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(vocab_size, emb_size, bias=False)    ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `ln_post`

Occurrences: 1

Context: ...mbedding": "decoder.embed_positions.weight",     "ln_post": "layer_norm", }   def rename_keys(s_dict):     ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...ion(config)     missing, unexpected = model.model.load_state_dict(state_dict, strict=False)     if len(missing) > 0...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `load_tiktoken_bpe`

Occurrences: 2

Context: ...ken_bpe_to_hf(tiktoken_url: str):     bpe_ranks = load_tiktoken_bpe(tiktoken_url)     byte_encoder = bytes_to_unicode...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `make_linear_from_emb`

Occurrences: 2

Context: ...ew_key] = s_dict.pop(key)     return s_dict   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...original_checkpoint = torch.load(checkpoint_path, map_location="cpu", weights_only=True)         openai_version ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `max_rank`

Occurrences: 4

Context: ...499977960 def _bpe(mergeable_ranks, token: bytes, max_rank=None) -> list[bytes]:     parts = [bytes([b]) for...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...ttention_heads=dimensions["n_text_head"],         max_source_positions=dimensions["n_audio_ctx"],         eos_token_id=e...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...     d_model=dimensions["n_audio_state"],         max_target_positions=dimensions["n_text_ctx"],         encoder_layers=...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `merge_file`

Occurrences: 3

Context: ...  vocab_file = f"{tmpdirname}/vocab.json"         merge_file = f"{tmpdirname}/merges.txt"         with open(vo...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `mergeable_ranks`

Occurrences: 2

Context: ...ktoken/issues/60#issuecomment-1499977960 def _bpe(mergeable_ranks, token: bytes, max_rank=None) -> list[bytes]:    ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `min_idx`

Occurrences: 7

Context: ...ytes([b]) for b in token]     while True:         min_idx = None         min_rank = None         for i, pai...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `min_rank`

Occurrences: 6

Context: ...n]     while True:         min_idx = None         min_rank = None         for i, pair in enumerate(zip(parts...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `mlp_ln`

Occurrences: 1

Context: ...rs",     "mlp.0": "fc1",     "mlp.2": "fc2",     "mlp_ln": "final_layer_norm",     ".attn.query": ".self_a...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `model_bytes`

Occurrences: 6

Context: ...      if os.path.isfile(download_target):         model_bytes = open(download_target, "rb").read()         if i...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `model_state_dict`

Occurrences: 1

Context: ...int["dims"]     state_dict = original_checkpoint["model_state_dict"]     proj_out_weights = state_dict["decoder.toke...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `n_audio_ctx`

Occurrences: 1

Context: ..._head"],         max_source_positions=dimensions["n_audio_ctx"],         eos_token_id=endoftext_id,         bos...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `n_audio_head`

Occurrences: 1

Context: ...er"],         encoder_attention_heads=dimensions["n_audio_head"],         decoder_layers=dimensions["n_text_laye...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `n_audio_layer`

Occurrences: 1

Context: ..."n_text_ctx"],         encoder_layers=dimensions["n_audio_layer"],         encoder_attention_heads=dimensions["n_...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `n_audio_state`

Occurrences: 1

Context: ...dimensions["n_mels"],         d_model=dimensions["n_audio_state"],         max_target_positions=dimensions["n_tex...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `n_mels`

Occurrences: 1

Context: ...ffn_dim=ffn_dim,         num_mel_bins=dimensions["n_mels"],         d_model=dimensions["n_audio_state"],  ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `n_text_ctx`

Occurrences: 1

Context: ...state"],         max_target_positions=dimensions["n_text_ctx"],         encoder_layers=dimensions["n_audio_lay...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `n_text_head`

Occurrences: 1

Context: ...er"],         decoder_attention_heads=dimensions["n_text_head"],         max_source_positions=dimensions["n_aud...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `n_text_layer`

Occurrences: 1

Context: ..._audio_head"],         decoder_layers=dimensions["n_text_layer"],         decoder_attention_heads=dimensions["n_...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `n_vocab`

Occurrences: 2

Context: ...the model     endoftext_id = 50257 if dimensions["n_vocab"] > 51865 else 50256      config = WhisperConfig(...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `new_key`

Occurrences: 5

Context: ... list(s_dict.keys())     for key in keys:         new_key = key         for k, v in WHISPER_MAPPING.items()...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `num_languages`

Occurrences: 9

Context: ...generation_config(     is_multilingual: bool,     num_languages: int = 100,     openai_version: Optional[str] = N...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `num_mel_bins`

Occurrences: 2

Context: ...ffn_dim,         decoder_ffn_dim=ffn_dim,         num_mel_bins=dimensions["n_mels"],         d_model=dimensions[...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `openai_version`

Occurrences: 7

Context: ...ilingual: bool,     num_languages: int = 100,     openai_version: Optional[str] = None, ) -> GenerationConfig:    ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `original_checkpoint`

Occurrences: 4

Context: ....dirname(pytorch_dump_folder_path) or "."         original_checkpoint = _download(_MODELS[checkpoint_path], root)      ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...lf_attn_layer_norm",     ".attn.out": ".self_attn.out_proj",     ".cross_attn.query": ".encoder_attn.q_proj"...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...xt_id,         bos_token_id=endoftext_id,         pad_token_id=endoftext_id,         decoder_start_token_id=endo...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...d along with the model.",     )     args = parser.parse_args()      model, is_multilingual, num_languages = co...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `positional_embedding`

Occurrences: 2

Context: ...  "token_embedding": "embed_tokens",     "encoder.positional_embedding": "encoder.embed_positions.weight",     "decoder....

[View in documentation](convert_openai_to_hf.py_docs.md)

### `proj_out`

Occurrences: 2

Context: ...ing}"         )      if tie_embeds:         model.proj_out = make_linear_from_emb(model.model.decoder.embed_...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `proj_out_weights`

Occurrences: 2

Context: ...ict = original_checkpoint["model_state_dict"]     proj_out_weights = state_dict["decoder.token_embedding.weight"]   ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `pytorch_dump_folder_path`

Occurrences: 8

Context: ...vert_openai_whisper_to_tfms(     checkpoint_path, pytorch_dump_folder_path ) -> tuple[WhisperForConditionalGeneration, bool,...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...final_layer_norm",     ".attn.query": ".self_attn.q_proj",     ".attn.key": ".self_attn.k_proj",     ".att...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `remove_ignore_keys_`

Occurrences: 2

Context: ...ps manually."         )      return gen_cfg   def remove_ignore_keys_(state_dict):     ignore_keys = ["layers", "blocks...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `rename_keys`

Occurrences: 2

Context: ...ons.weight",     "ln_post": "layer_norm", }   def rename_keys(s_dict):     keys = list(s_dict.keys())     for k...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `s_dict`

Occurrences: 5

Context: ...     "ln_post": "layer_norm", }   def rename_keys(s_dict):     keys = list(s_dict.keys())     for key in k...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...xtractor=feature_extractor)             processor.save_pretrained(args.pytorch_dump_folder_path)              # sav...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...mlp_ln": "final_layer_norm",     ".attn.query": ".self_attn.q_proj",     ".attn.key": ".self_attn.k_proj",   ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...tn.value": ".self_attn.v_proj",     ".attn_ln": ".self_attn_layer_norm",     ".attn.out": ".self_attn.out_proj",     ".c...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...:             f.write(json.dumps(vocab, indent=2, sort_keys=True, ensure_ascii=False) + "\n")          with o...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `special_tokens`

Occurrences: 2

Context: ...of_transcript + language_tokens + control_tokens, special_tokens=True)     hf_tokenizer.add_tokens(timestamp_token...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `start_of_transcript`

Occurrences: 2

Context: ...multilingual" if multilingual else "english"]     start_of_transcript = ["<|endoftext|>", "<|startoftranscript|>"]     ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `state_dict`

Occurrences: 8

Context: ...  )      return gen_cfg   def remove_ignore_keys_(state_dict):     ignore_keys = ["layers", "blocks"]     for ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...t argparse import io import json import os import tempfile import urllib import warnings from typing import ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `tie_embeds`

Occurrences: 2

Context: ...keys_(state_dict)     rename_keys(state_dict)     tie_embeds = True     ffn_dim = state_dict["decoder.layers.0...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `tiktoken.load`

Occurrences: 1

Context: ...          print(e)         else:             from tiktoken.load import load_tiktoken_bpe              tokenizer =...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `tiktoken_tokenizer_path`

Occurrences: 2

Context: ..., unless we use the path to the tiktoken file     tiktoken_tokenizer_path = _TOKENIZERS["multilingual" if multilingual else...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `tiktoken_url`

Occurrences: 2

Context: ...    return parts   def convert_tiktoken_bpe_to_hf(tiktoken_url: str):     bpe_ranks = load_tiktoken_bpe(tiktoken...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `time_precision`

Occurrences: 2

Context: ...tilingual: bool = True, num_languages: int = 100, time_precision=0.02 ) -> WhisperTokenizer:     # requires whispe...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `timestamp_tokens`

Occurrences: 2

Context: ...]]     # These are not special but normalized     timestamp_tokens = [("<|%.2f|>" % (i * time_precision)) for i in r...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `token_bytes_to_string`

Occurrences: 3

Context: ...l)     byte_encoder = bytes_to_unicode()      def token_bytes_to_string(b):         return "".join([byte_encoder[ord(char...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `token_embedding`

Occurrences: 2

Context: ...",     "encoder.ln.": "encoder.layer_norm.",     "token_embedding": "embed_tokens",     "encoder.positional_embeddi...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `tokenization_whisper`

Occurrences: 1

Context: ...TokenizerFast, ) from transformers.models.whisper.tokenization_whisper import LANGUAGES, bytes_to_unicode from transform...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `torch`

Occurrences: 5

Context: ...warnings from typing import Any, Optional  import torch from huggingface_hub.utils import insecure_hashli...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...import insecure_hashlib from torch import nn from tqdm import tqdm  from transformers import (     Gener...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... from torch import nn from tqdm import tqdm  from transformers import (     GenerationConfig,     WhisperConfig,...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `transformers.models.whisper.tokenization_whisper`

Occurrences: 1

Context: ...hisperTokenizer,     WhisperTokenizerFast, ) from transformers.models.whisper.tokenization_whisper import LANGUAGES, bytes_to_unicode from transform...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...n_whisper import LANGUAGES, bytes_to_unicode from transformers.utils.import_utils import _is_package_available   _MODELS = {     "t...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport tempfile import urllib import warnings from typing import Any, Optional  import torch from huggingfa...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `unit_divisor`

Occurrences: 1

Context: ...-Length")), ncols=80, unit="iB", unit_scale=True, unit_divisor=1024         ) as loop:             while True:  ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `unit_scale`

Occurrences: 1

Context: ...fo().get("Content-Length")), ncols=80, unit="iB", unit_scale=True, unit_divisor=1024         ) as loop:       ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `urllib`

Occurrences: 2

Context: ...t io import json import os import tempfile import urllib import warnings from typing import Any, Optional ...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...self_attn.k_proj",     ".attn.value": ".self_attn.v_proj",     ".attn_ln": ".self_attn_layer_norm",     "....

[View in documentation](convert_openai_to_hf.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...pfile.TemporaryDirectory() as tmpdirname:         vocab_file = f"{tmpdirname}/vocab.json"         merge_file =...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...eturn s_dict   def make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.L...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...on import os import tempfile import urllib import warnings from typing import Any, Optional  import torch fr...

[View in documentation](convert_openai_to_hf.py_docs.md)

### `weights_only`

Occurrences: 3

Context: ...       return torch.load(io.BytesIO(model_bytes), weights_only=True)         else:             warnings.warn(f"{...

[View in documentation](convert_openai_to_hf.py_docs.md)

