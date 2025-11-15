# Keywords: modeling_jukebox.py

**File**: `src/transformers/models/deprecated/jukebox/modeling_jukebox.py`
**Keywords extracted**: 456

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...nitialization as init from ....activations import ACT2FN from ....modeling_utils import PreTrainedModel fr...

[View in documentation](modeling_jukebox.py_docs.md)

### `ATTENTION_PATTERNS`

Occurrences: 2

Context: ...ng import tqdm from .configuration_jukebox import ATTENTION_PATTERNS, JukeboxConfig, JukeboxPriorConfig, JukeboxVQVAEC...

[View in documentation](modeling_jukebox.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoTokenizer, JukeboxModel, set_seed         >>> import torch ...

[View in documentation](modeling_jukebox.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...ed_tokens.weight             self.loss = torch.nn.CrossEntropyLoss()      def forward(         self,         tokens,...

[View in documentation](modeling_jukebox.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...c_tokens)      def forward(self, raw_audio: torch.FloatTensor) -> tuple[torch.Tensor, torch.Tensor]:         ""...

[View in documentation](modeling_jukebox.py_docs.md)

### `FusedLayerNorm`

Occurrences: 2

Context: ...torch import nn from torch.nn import LayerNorm as FusedLayerNorm  from .... import initialization as init from ......

[View in documentation](modeling_jukebox.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2022 The OpenAI Team Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxAttention`

Occurrences: 2

Context: ...urn super().forward(input).type_as(input)   class JukeboxAttention(nn.Module):     def __init__(self, config, n_ctx,...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxBlock`

Occurrences: 3

Context: ...lf.cache["value"]         self.cache = {}   class JukeboxBlock(nn.Module):     def __init__(self, config, n_ctx,...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxBottleneck`

Occurrences: 2

Context: ...ct(fit=fit, pn=prenorm, **update_metrics)   class JukeboxBottleneck(nn.Module):     def __init__(self, config, levels...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxBottleneckBlock`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class JukeboxBottleneckBlock(nn.Module):     def __init__(self, config: Jukebo...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxConditionalAutoregressive`

Occurrences: 6

Context: ...emb = self.pos_emb         return pos_emb   class JukeboxConditionalAutoregressive(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxConfig`

Occurrences: 3

Context: ....configuration_jukebox import ATTENTION_PATTERNS, JukeboxConfig, JukeboxPriorConfig, JukeboxVQVAEConfig   logger ...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxConv1D`

Occurrences: 10

Context: ...iew(1, 1, query_length, key_value_length)   class JukeboxConv1D(nn.Module):     def __init__(self, input_width, o...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxDecoder`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class JukeboxDecoder(nn.Module):     def __init__(self, config, hidden...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxDecoderConvBock`

Occurrences: 3

Context: ...states)          return all_hidden_states   class JukeboxDecoderConvBock(nn.Module):     def __init__(self, config, embed_...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxEncoder`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class JukeboxEncoder(nn.Module):     def __init__(self, config, width,...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxEncoderConvBlock`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class JukeboxEncoderConvBlock(nn.Module):     def __init__(self, config, embed_...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxLabelConditioner`

Occurrences: 2

Context: ...).detach()         return self.emb(bins_)   class JukeboxLabelConditioner(nn.Module):     def __init__(self, config, includ...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxLayerNorm`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class JukeboxLayerNorm(FusedLayerNorm):     def __init__(self, normalize...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxLayerStack`

Occurrences: 2

Context: ...es + output_states)         return output   class JukeboxLayerStack(nn.Module):     def __init__(self, config, n_ctx)...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxMLP`

Occurrences: 2

Context: ...          return dequantised_states, loss   class JukeboxMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxModel`

Occurrences: 6

Context: ...ly.     """,     JUKEBOX_START_DOCSTRING, ) class JukeboxModel(JukeboxPreTrainedModel):     _no_split_modules = ...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxMusicTokenConditioner`

Occurrences: 3

Context: ...    else:             return music_tokens   class JukeboxMusicTokenConditioner(nn.Module):     """     The `JukeboxMusicTokenCon...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxPositionalEmbedding`

Occurrences: 3

Context: ...:             attn_layer.attn.del_cache()   class JukeboxPositionalEmbedding(nn.Module):     def __init__(self, embed_dim, wid...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxPreTrainedModel`

Occurrences: 3

Context: ... return dequantised_states, loss, metrics   class JukeboxPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxPrior`

Occurrences: 7

Context: ... = None         return start_emb, pos_emb   class JukeboxPrior(PreTrainedModel):     """     The JukeboxPrior cl...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxPriorConfig`

Occurrences: 6

Context: ...jukebox import ATTENTION_PATTERNS, JukeboxConfig, JukeboxPriorConfig, JukeboxVQVAEConfig   logger = logging.get_logger...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxRangeEmbedding`

Occurrences: 6

Context: ...dden_states)         return hidden_states   class JukeboxRangeEmbedding(nn.Module):     """     The `JukeboxRangeEmbeddin...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxResConv1DBlock`

Occurrences: 4

Context: ...w(*size_out)         return hidden_states   class JukeboxResConv1DBlock(nn.Module):     def __init__(self, config, conv_w...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxResnet1D`

Occurrences: 3

Context: ...esiduals + self.res_scale * hidden_states   class JukeboxResnet1D(nn.Module):     def __init__(self, config, conv_w...

[View in documentation](modeling_jukebox.py_docs.md)

### `JukeboxVQVAE`

Occurrences: 6

Context: ...).      """,     JUKEBOX_START_DOCSTRING, ) class JukeboxVQVAE(PreTrainedModel):     config: JukeboxVQVAEConfig ...

[View in documentation](modeling_jukebox.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...al as F from torch import nn from torch.nn import LayerNorm as FusedLayerNorm  from .... import initializatio...

[View in documentation](modeling_jukebox.py_docs.md)

### `LongTensor`

Occurrences: 18

Context: ....          Args:             music_tokens (`torch.LongTensor`):                 Tensor of music tokens which w...

[View in documentation](modeling_jukebox.py_docs.md)

### `MacLeod`

Occurrences: 1

Context: ...Williams, Sam Ringer, Tom Ash, John Hughes, David MacLeod, Jamie Dougherty](https://huggingface.co/papers/2...

[View in documentation](modeling_jukebox.py_docs.md)

### `ModuleList`

Occurrences: 10

Context: ...  blocks.reverse()         self.resnet_block = nn.ModuleList(blocks)      def forward(self, hidden_states):   ...

[View in documentation](modeling_jukebox.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...n = sample_t         if sample:             raise NotImplementedError         else:             key = key.view(batch_si...

[View in documentation](modeling_jukebox.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...del."""  import math import os from typing import Optional  import numpy as np import torch import torch.nn....

[View in documentation](modeling_jukebox.py_docs.md)

### `PreTrainedModel`

Occurrences: 8

Context: ...ions import ACT2FN from ....modeling_utils import PreTrainedModel from ....utils import add_start_docstrings, loggi...

[View in documentation](modeling_jukebox.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch Jukebox model."""  import math import os from typ...

[View in documentation](modeling_jukebox.py_docs.md)

### `TypeError`

Occurrences: 5

Context: ...oder_hidden_states is not None:             raise TypeError("last_encoder_hidden_states should be None")     ...

[View in documentation](modeling_jukebox.py_docs.md)

### `__init__`

Occurrences: 46

Context: ...length)   class JukeboxConv1D(nn.Module):     def __init__(self, input_width, output_width):         super()...

[View in documentation](modeling_jukebox.py_docs.md)

### `_append_cache`

Occurrences: 3

Context: ...ample_t += curr_ctx             key, value = self._append_cache(key, value)             l_cache = self._suff_cach...

[View in documentation](modeling_jukebox.py_docs.md)

### `_attn`

Occurrences: 2

Context: ...put ids         self.record_attn = False      def _attn(self, query_states, key_states, value_states, sam...

[View in documentation](modeling_jukebox.py_docs.md)

### `_cache_len`

Occurrences: 4

Context: ...ache = self._suff_cache_len()             if self._cache_len() > l_cache:                 self._slice_cache(-l...

[View in documentation](modeling_jukebox.py_docs.md)

### `_decode`

Occurrences: 2

Context: ...neck = JukeboxBottleneck(config, levels)      def _decode(self, music_tokens, start_level=0, end_level=None...

[View in documentation](modeling_jukebox.py_docs.md)

### `_encode`

Occurrences: 2

Context: ...urn torch.cat(dequantised_states, dim=0)      def _encode(self, raw_audio, start_level=0, end_level=None): ...

[View in documentation](modeling_jukebox.py_docs.md)

### `_encoder_len`

Occurrences: 6

Context: ..., key, value, sample):         encoder_len = self._encoder_len         key = key[:, :encoder_len]         value ...

[View in documentation](modeling_jukebox.py_docs.md)

### `_init_weights`

Occurrences: 4

Context: ...el_prefix = "vqvae"      @torch.no_grad()     def _init_weights(self, module):         if isinstance(module, nn.E...

[View in documentation](modeling_jukebox.py_docs.md)

### `_offset`

Occurrences: 3

Context: ...s.shape[1] != curr_ctx:             offset = self._offset(curr_ctx)             attention_scores = attentio...

[View in documentation](modeling_jukebox.py_docs.md)

### `_pad_to_block_ctx`

Occurrences: 4

Context: ...!= "dense_attn":                     query = self._pad_to_block_ctx(query, query=True)                     key = self...

[View in documentation](modeling_jukebox.py_docs.md)

### `_sample`

Occurrences: 8

Context: ...ditional sampling arguments that are used by the `_sample` function. A detail list of the                 a...

[View in documentation](modeling_jukebox.py_docs.md)

### `_should_record_attn`

Occurrences: 2

Context: ...            to dump all.         """          def _should_record_attn(layer_idx):             if isinstance(record_attn...

[View in documentation](modeling_jukebox.py_docs.md)

### `_slice_cache`

Occurrences: 3

Context: ...self._cache_len() > l_cache:                 self._slice_cache(-l_cache)             if curr_ctx > 1:           ...

[View in documentation](modeling_jukebox.py_docs.md)

### `_suff_cache_len`

Occurrences: 2

Context: ...pend_cache(key, value)             l_cache = self._suff_cache_len()             if self._cache_len() > l_cache:    ...

[View in documentation](modeling_jukebox.py_docs.md)

### `_tile`

Occurrences: 3

Context: ...nb_discrete_codes, self.codebook_width))      def _tile(self, hidden_states):         dim, embed_width = ...

[View in documentation](modeling_jukebox.py_docs.md)

### `absolute_pos_emb`

Occurrences: 2

Context: ..., total_length_range, embed_dim)             self.absolute_pos_emb = JukeboxRangeEmbedding(                 music_to...

[View in documentation](modeling_jukebox.py_docs.md)

### `absolute_pos_range`

Occurrences: 2

Context: ... config.max_duration * sampling_rate)             absolute_pos_range = (0.0, config.max_duration * sampling_rate)     ...

[View in documentation](modeling_jukebox.py_docs.md)

### `act_fn`

Occurrences: 1

Context: ..._dim, embed_dim)         self.act = ACT2FN[config.act_fn]         self.dropout = nn.Dropout(config.resid_d...

[View in documentation](modeling_jukebox.py_docs.md)

### `add_cond_after_transformer`

Occurrences: 6

Context: ...rged piped model uses this setup             self.add_cond_after_transformer = False             self.share_embed_tokens_fc_pr...

[View in documentation](modeling_jukebox.py_docs.md)

### `add_start_docstrings`

Occurrences: 7

Context: ...tils import PreTrainedModel from ....utils import add_start_docstrings, logging from ....utils.logging import tqdm from ...

[View in documentation](modeling_jukebox.py_docs.md)

### `alignment_head`

Occurrences: 2

Context: ...onfig.hop_fraction[-level - 1] * prior.n_ctx)     alignment_head, alignment_layer = config.prior_alignment_head[0]...

[View in documentation](modeling_jukebox.py_docs.md)

### `alignment_hop`

Occurrences: 5

Context: ...rch.cat(w_hops, dim=0)         del w_hops         alignment_hop = weights.to(device="cpu", dtype=torch.float).num...

[View in documentation](modeling_jukebox.py_docs.md)

### `alignment_hops`

Occurrences: 3

Context: ..._layer[0]     attn_layers = {alignment_layer}     alignment_hops = {}     indices_hops = {}     for start in tqdm(...

[View in documentation](modeling_jukebox.py_docs.md)

### `alignment_layer`

Occurrences: 2

Context: ...on[-level - 1] * prior.n_ctx)     alignment_head, alignment_layer = config.prior_alignment_head[0], config.prior_al...

[View in documentation](modeling_jukebox.py_docs.md)

### `all_hidden_states`

Occurrences: 3

Context: ... )      def forward(self, hidden_states):         all_hidden_states = []          # 64, 32, ...         for level in ...

[View in documentation](modeling_jukebox.py_docs.md)

### `all_levels`

Occurrences: 4

Context: ...e, 3, 1, 1)      def forward(self, hidden_states, all_levels=True):         hidden_state = hidden_states[-1]  ...

[View in documentation](modeling_jukebox.py_docs.md)

### `ancestral_sample`

Occurrences: 3

Context: ...d_sample`, `upsample`,     `continue_sample` and `ancestral_sample`. It does not have a `forward` method as the trai...

[View in documentation](modeling_jukebox.py_docs.md)

### `artist_emb`

Occurrences: 4

Context: ...= nn.Embedding(nb_genres, embed_dim)         self.artist_emb = nn.Embedding(nb_artists, embed_dim)         sel...

[View in documentation](modeling_jukebox.py_docs.md)

### `artist_id`

Occurrences: 3

Context: ...gth)` :                 List of metadata such as `artist_id`, `genre_id` and the full list of lyric tokens wh...

[View in documentation](modeling_jukebox.py_docs.md)

### `attention_multiplier`

Occurrences: 1

Context: ...nfig.attn_dropout         hidden_dim = int(config.attention_multiplier * self.embed_dim)          self.head_dim = hidden...

[View in documentation](modeling_jukebox.py_docs.md)

### `attention_pattern`

Occurrences: 5

Context: ...         self.blocks = config.blocks         self.attention_pattern = config.attention_pattern         if self.blocks...

[View in documentation](modeling_jukebox.py_docs.md)

### `attention_prob`

Occurrences: 8

Context: ...tention_weight * mask + -1e9 * (1 - mask)         attention_prob = F.softmax(attention_weight, dim=-1).type(attn_w...

[View in documentation](modeling_jukebox.py_docs.md)

### `attention_scores`

Occurrences: 7

Context: ...er_hidden_states, sample=sample         )         attention_scores = self.attn(query, key, value, sample)         if...

[View in documentation](modeling_jukebox.py_docs.md)

### `attention_weight`

Occurrences: 10

Context: ... self.scale         if self.training:             attention_weight = torch.matmul(query_states * scale, key_states *...

[View in documentation](modeling_jukebox.py_docs.md)

### `attn_dropout`

Occurrences: 4

Context: ...ds = config.n_heads         self.dropout = config.attn_dropout         hidden_dim = int(config.attention_multipl...

[View in documentation](modeling_jukebox.py_docs.md)

### `attn_func`

Occurrences: 19

Context: ...nn.Module):     def __init__(self, config, n_ctx, attn_func="dense_attn"):         super().__init__()        ...

[View in documentation](modeling_jukebox.py_docs.md)

### `attn_layer`

Occurrences: 8

Context: ...e, sample=False):         # Blocks         for i, attn_layer in enumerate(self._attn_mods):             if att...

[View in documentation](modeling_jukebox.py_docs.md)

### `attn_layers`

Occurrences: 2

Context: ...ment_head[0], config.prior_alignment_layer[0]     attn_layers = {alignment_layer}     alignment_hops = {}     i...

[View in documentation](modeling_jukebox.py_docs.md)

### `attn_mask`

Occurrences: 2

Context: ...attn, "prime"),         }         self.attn, self.attn_mask = ATTENTION_MAP[attn_func]          self.blocks =...

[View in documentation](modeling_jukebox.py_docs.md)

### `attn_res_scale`

Occurrences: 1

Context: ...elf.res_scale = 1.0 / config.num_layers if config.attn_res_scale else 1.0         self.attn_func = attn_func      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `attn_weight_type`

Occurrences: 2

Context: ...     attention_weight.mul_(scale * scale)         attn_weight_type = attention_weight.dtype         attention_weight...

[View in documentation](modeling_jukebox.py_docs.md)

### `audio`

Occurrences: 18

Context: ...nsor of music tokens which will be decoded to raw audio by using the codebook. Each music token          ...

[View in documentation](modeling_jukebox.py_docs.md)

### `audio_chunks`

Occurrences: 2

Context: ... to process at the same time.         """         audio_chunks = torch.chunk(input_audio, bs_chunks, dim=0)     ...

[View in documentation](modeling_jukebox.py_docs.md)

### `audio_conditioning`

Occurrences: 51

Context: ...      n_ctx=None,         embed_dim=None,         audio_conditioning=False,         metadata_conditioning=False,      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `base_model_prefix`

Occurrences: 3

Context: ...TrainedModel):     config: JukeboxVQVAEConfig     base_model_prefix = "vqvae"      @torch.no_grad()     def _init_wei...

[View in documentation](modeling_jukebox.py_docs.md)

### `batch_size`

Occurrences: 66

Context: ... prior.n_ctx     tokens = music_tokens[level]     batch_size, total_length = tokens.shape[0], tokens.shape[1] ...

[View in documentation](modeling_jukebox.py_docs.md)

### `bin_shift`

Occurrences: 1

Context: ...ted lyric/midi tokens which are now shifted <0 by bin_shift         return tokens[-1]      def embed_tokens(s...

[View in documentation](modeling_jukebox.py_docs.md)

### `bins_shift`

Occurrences: 2

Context: ...         for i in range(len(tokens)):             bins_shift = int(self.embed_dim_shift[i])             tokens...

[View in documentation](modeling_jukebox.py_docs.md)

### `block_attn`

Occurrences: 12

Context: ...(self.dense_attn, "autoregressive"),             "block_attn": (self.block_attn, "autoregressive"),           ...

[View in documentation](modeling_jukebox.py_docs.md)

### `block_ctx`

Occurrences: 69

Context: ...     if self.blocks is not None:             self.block_ctx = self.n_ctx // self.blocks          self.sample_...

[View in documentation](modeling_jukebox.py_docs.md)

### `block_depth`

Occurrences: 2

Context: ...         for depth in range(n_depth):             block_depth = depth if self.dilation_cycle is None else depth...

[View in documentation](modeling_jukebox.py_docs.md)

### `block_len`

Occurrences: 3

Context: ...lue_len = sample_t         if sample:             block_len = (seq_len - 1) % block_ctx             key = key...

[View in documentation](modeling_jukebox.py_docs.md)

### `bow_genre_emb`

Occurrences: 2

Context: ...max_nb_genres = config.max_nb_genres         self.bow_genre_emb = nn.Embedding(nb_genres, embed_dim)         self...

[View in documentation](modeling_jukebox.py_docs.md)

### `bs_chunks`

Occurrences: 20

Context: ...elf, music_tokens, start_level=0, end_level=None, bs_chunks=1) -> torch.Tensor:         """         Transform...

[View in documentation](modeling_jukebox.py_docs.md)

### `c_attn`

Occurrences: 4

Context: ... attn_func == "cross_attention":             self.c_attn = JukeboxConv1D(self.embed_dim, hidden_dim)      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `c_enc_kv`

Occurrences: 3

Context: ...nv1D(self.embed_dim, hidden_dim)             self.c_enc_kv = JukeboxConv1D(self.embed_dim, hidden_dim * 2)  ...

[View in documentation](modeling_jukebox.py_docs.md)

### `c_fc`

Occurrences: 5

Context: ...(config.mlp_multiplier * embed_dim)          self.c_fc = JukeboxConv1D(embed_dim, hidden_dim)         se...

[View in documentation](modeling_jukebox.py_docs.md)

### `c_proj`

Occurrences: 4

Context: ...JukeboxConv1D(embed_dim, hidden_dim)         self.c_proj = JukeboxConv1D(hidden_dim, embed_dim)         se...

[View in documentation](modeling_jukebox.py_docs.md)

### `chunk_i`

Occurrences: 2

Context: ...dim=0)         music_tokens_list = []         for chunk_i in audio_chunks:             music_tokens_i = sel...

[View in documentation](modeling_jukebox.py_docs.md)

### `chunk_size`

Occurrences: 19

Context: ...return tokens      def split_chunks(self, length, chunk_size):         n_passes = (length + chunk_size - 1) //...

[View in documentation](modeling_jukebox.py_docs.md)

### `chunk_sizes`

Occurrences: 4

Context: ...= (length + chunk_size - 1) // chunk_size         chunk_sizes = [*[chunk_size] * (n_passes - 1), (length - 1) %...

[View in documentation](modeling_jukebox.py_docs.md)

### `codebook_elem`

Occurrences: 6

Context: ...lse         self.codebook_sum = None         self.codebook_elem = None         self.register_buffer("codebook", t...

[View in documentation](modeling_jukebox.py_docs.md)

### `codebook_sum`

Occurrences: 5

Context: ...hold = 1.0         self.init = False         self.codebook_sum = None         self.codebook_elem = None         ...

[View in documentation](modeling_jukebox.py_docs.md)

### `codebook_weights`

Occurrences: 4

Context: ...    # Calculate latent code latent_states         codebook_weights = self.codebook.t()         distance = (         ...

[View in documentation](modeling_jukebox.py_docs.md)

### `codebook_width`

Occurrences: 10

Context: ...ete_codes = config.nb_discrete_codes         self.codebook_width = config.embed_dim         self.mu = config.lmu  ...

[View in documentation](modeling_jukebox.py_docs.md)

### `commit_loss`

Occurrences: 6

Context: ...      update_metrics = {}          # Loss         commit_loss = torch.linalg.norm(dequantised_states.detach() -...

[View in documentation](modeling_jukebox.py_docs.md)

### `commit_losses`

Occurrences: 5

Context: ...t_audio):         music_tokens, quantised_states, commit_losses, metrics = [], [], [], []         for level in ra...

[View in documentation](modeling_jukebox.py_docs.md)

### `compute_alignments`

Occurrences: 3

Context: ...=16,         sample_length_in_seconds=24,         compute_alignments=False,         sample_tokens=None,         offset...

[View in documentation](modeling_jukebox.py_docs.md)

### `cond_downsample`

Occurrences: 5

Context: ....res_strides_t, config.res_downs_t)]         self.cond_downsample = self.downsamples[self.level] if self.level != 0...

[View in documentation](modeling_jukebox.py_docs.md)

### `cond_level`

Occurrences: 2

Context: ...audio_conditioning = self.level != 0         self.cond_level = self.level - 1         if self.audio_conditioni...

[View in documentation](modeling_jukebox.py_docs.md)

### `cond_prime`

Occurrences: 6

Context: ...current_chunk_size):                     x_prime, cond_prime = self.get_emb(                         sample_t,...

[View in documentation](modeling_jukebox.py_docs.md)

### `conditioner_block`

Occurrences: 2

Context: ...onditioning = None         for music_tokens_cond, conditioner_block in reversed(list(zip(music_tokens_conds, [self.co...

[View in documentation](modeling_jukebox.py_docs.md)

### `conditioner_blocks`

Occurrences: 2

Context: ...     if self.audio_conditioning:             self.conditioner_blocks = JukeboxMusicTokenConditioner(config, self.level...

[View in documentation](modeling_jukebox.py_docs.md)

### `conditioning_tokens`

Occurrences: 2

Context: ...             sample_tokens = end - start          conditioning_tokens = previous_sampled_tokens.shape[1]         new_to...

[View in documentation](modeling_jukebox.py_docs.md)

### `conds_prime`

Occurrences: 4

Context: ...eave=False):                 sampled_audio_prime, conds_prime = [], []                 for sample_t in range(st...

[View in documentation](modeling_jukebox.py_docs.md)

### `configuration_jukebox`

Occurrences: 1

Context: ... logging from ....utils.logging import tqdm from .configuration_jukebox import ATTENTION_PATTERNS, JukeboxConfig, Jukebox...

[View in documentation](modeling_jukebox.py_docs.md)

### `context_states`

Occurrences: 6

Context: ..._prob = self.attn_dropout(attention_prob)         context_states = torch.matmul(attention_prob, value_states)     ...

[View in documentation](modeling_jukebox.py_docs.md)

### `continue_sample`

Occurrences: 2

Context: ...are supported : `primed_sample`, `upsample`,     `continue_sample` and `ancestral_sample`. It does not have a `forw...

[View in documentation](modeling_jukebox.py_docs.md)

### `conv_input_shape`

Occurrences: 2

Context: ...oderConvBlock(                     config, config.conv_input_shape if i == 0 else config.embed_dim, width, depth, do...

[View in documentation](modeling_jukebox.py_docs.md)

### `conv_res_scale`

Occurrences: 1

Context: ...ation_cycle         res_scale = 1.0 if not config.conv_res_scale else 1.0 / math.sqrt(n_depth)          blocks = [...

[View in documentation](modeling_jukebox.py_docs.md)

### `conv_width`

Occurrences: 6

Context: ...DBlock(nn.Module):     def __init__(self, config, conv_width, depth=1, res_scale=1.0):         super().__init_...

[View in documentation](modeling_jukebox.py_docs.md)

### `cross_attention`

Occurrences: 4

Context: ...self.mask = config.mask          if attn_func == "cross_attention":             self.c_attn = JukeboxConv1D(self.em...

[View in documentation](modeling_jukebox.py_docs.md)

### `cross_attn`

Occurrences: 1

Context: ...lock_ctx else previous_block_length,             "cross_attn": self.encoder_len,             "prime_attn": min...

[View in documentation](modeling_jukebox.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ..._states)             encoder_loss = nn.functional.cross_entropy(                 last_encoder_hidden_states.view(...

[View in documentation](modeling_jukebox.py_docs.md)

### `cumulative_probs`

Occurrences: 2

Context: ...rch.sort(logits, descending=True, dim=-1)         cumulative_probs = torch.cumsum(F.softmax(sorted_logits, dim=-1), ...

[View in documentation](modeling_jukebox.py_docs.md)

### `curr_ctx`

Occurrences: 13

Context: ...ncoder_hidden_states=None, sample=False):         curr_ctx = hidden_states.shape[1]         if last_encoder_...

[View in documentation](modeling_jukebox.py_docs.md)

### `current_chunk_size`

Occurrences: 3

Context: ...art = 0             token = None              for current_chunk_size in tqdm(chunk_sizes, desc="Preparing past key val...

[View in documentation](modeling_jukebox.py_docs.md)

### `decode`

Occurrences: 18

Context: ...es, seq_len)         return music_tokens      def decode(self, music_tokens):         samples, seq_len = m...

[View in documentation](modeling_jukebox.py_docs.md)

### `decode_qkv`

Occurrences: 2

Context: ...== "cross_attention":             self.qkv = self.decode_qkv         elif attn_func == "prime_attn":          ...

[View in documentation](modeling_jukebox.py_docs.md)

### `del_cache`

Occurrences: 5

Context: ...n self.cache["key"], self.cache["value"]      def del_cache(self):         self.sample_t = 0         if "key"...

[View in documentation](modeling_jukebox.py_docs.md)

### `dense_attn`

Occurrences: 19

Context: ...     def __init__(self, config, n_ctx, attn_func="dense_attn"):         super().__init__()         self.embed_...

[View in documentation](modeling_jukebox.py_docs.md)

### `dequantise`

Occurrences: 4

Context: ...stance)         return music_tokens, fit      def dequantise(self, music_tokens):         dequantised_states =...

[View in documentation](modeling_jukebox.py_docs.md)

### `dequantised_state`

Occurrences: 10

Context: ...         # Use only lowest level         decoder, dequantised_state = self.decoders[start_level], latent_states[0:1] ...

[View in documentation](modeling_jukebox.py_docs.md)

### `dequantised_states`

Occurrences: 26

Context: ...prenorm      def postprocess(self, latent_states, dequantised_states, x_shape):         batch_size, time = x_shape    ...

[View in documentation](modeling_jukebox.py_docs.md)

### `dilation_cycle`

Occurrences: 3

Context: ...n=False):         super().__init__()         self.dilation_cycle = config.res_dilation_cycle         res_scale = 1...

[View in documentation](modeling_jukebox.py_docs.md)

### `documentation`

Occurrences: 3

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_jukebox.py_docs.md)

### `down_t`

Occurrences: 11

Context: ...nit__(self, config, embed_dim, hidden_dim, depth, down_t, stride_t):         super().__init__()         bl...

[View in documentation](modeling_jukebox.py_docs.md)

### `downs_t`

Occurrences: 9

Context: ... def __init__(self, config, width, depth, levels, downs_t, strides_t):         super().__init__()         s...

[View in documentation](modeling_jukebox.py_docs.md)

### `downsample_block`

Occurrences: 2

Context: ...dden_dim, config.embed_dim, 3, 1, 1)         self.downsample_block = nn.ModuleList(blocks)      def forward(self, hi...

[View in documentation](modeling_jukebox.py_docs.md)

### `elementwise_affine`

Occurrences: 3

Context: ...   def __init__(self, normalized_shape, eps=1e-5, elementwise_affine=True):         super().__init__(normalized_shape,...

[View in documentation](modeling_jukebox.py_docs.md)

### `emb_dropout`

Occurrences: 2

Context: ...    self.embed_tokens_dropout = nn.Dropout(config.emb_dropout)         self.metadata_conditioning = metadata_co...

[View in documentation](modeling_jukebox.py_docs.md)

### `embed_dim`

Occurrences: 93

Context: ...vBlock(nn.Module):     def __init__(self, config, embed_dim, hidden_dim, depth, down_t, stride_t):         su...

[View in documentation](modeling_jukebox.py_docs.md)

### `embed_dim_shift`

Occurrences: 4

Context: ...vant_lyric_tokens, config.n_ctx]             self.embed_dim_shift = [0, config.lyric_vocab_size]             self.w...

[View in documentation](modeling_jukebox.py_docs.md)

### `embed_tokens`

Occurrences: 11

Context: ...:         if isinstance(module, nn.Embedding):  # embed_tokens             init.normal_(module.weight, mean=0.0,...

[View in documentation](modeling_jukebox.py_docs.md)

### `embed_tokens_dropout`

Occurrences: 2

Context: ...(self.embed_dim, config.hidden_size)         self.embed_tokens_dropout = nn.Dropout(config.emb_dropout)         self.met...

[View in documentation](modeling_jukebox.py_docs.md)

### `embed_width`

Occurrences: 2

Context: ...     def _tile(self, hidden_states):         dim, embed_width = hidden_states.shape         if dim < self.nb_di...

[View in documentation](modeling_jukebox.py_docs.md)

### `encode`

Occurrences: 10

Context: ...ebook)         return dequantised_states      def encode(self, latent_states):         samples, _, seq_len...

[View in documentation](modeling_jukebox.py_docs.md)

### `encoder_blocks`

Occurrences: 2

Context: ...):         encoder_len = self.encoder_len         encoder_blocks = (encoder_len // self.blocks) + 1         return...

[View in documentation](modeling_jukebox.py_docs.md)

### `encoder_config`

Occurrences: 5

Context: ... Separate encoder-decoder transformer             encoder_config = config.encoder_config              if self.nb_r...

[View in documentation](modeling_jukebox.py_docs.md)

### `encoder_dim`

Occurrences: 3

Context: ...r_width = config.hidden_size                 self.encoder_dim = config.lyric_vocab_size                 self.en...

[View in documentation](modeling_jukebox.py_docs.md)

### `encoder_len`

Occurrences: 16

Context: ...sample_t = 0         self.cache = {}         self.encoder_len = config.nb_relevant_lyric_tokens  # length of th...

[View in documentation](modeling_jukebox.py_docs.md)

### `encoder_loss`

Occurrences: 8

Context: ...r.lm_head(last_encoder_hidden_states)             encoder_loss = nn.functional.cross_entropy(                 la...

[View in documentation](modeling_jukebox.py_docs.md)

### `encoder_loss_fraction`

Occurrences: 3

Context: ...ns = config.nb_relevant_lyric_tokens         self.encoder_loss_fraction = config.encoder_loss_fraction          # Audio c...

[View in documentation](modeling_jukebox.py_docs.md)

### `encoder_width`

Occurrences: 1

Context: ...= encoder_config.hidden_size                 self.encoder_width = config.hidden_size                 self.encoder...

[View in documentation](modeling_jukebox.py_docs.md)

### `end_level`

Occurrences: 36

Context: ...    def decode(self, music_tokens, start_level=0, end_level=None):         if end_level is None:             ...

[View in documentation](modeling_jukebox.py_docs.md)

### `factored_qkv`

Occurrences: 2

Context: ...ime_qkv         else:             self.qkv = self.factored_qkv          ATTENTION_MAP = {             "dense_att...

[View in documentation](modeling_jukebox.py_docs.md)

### `fc_proj_out`

Occurrences: 7

Context: ...True          if not is_encoder:             self.fc_proj_out = nn.Linear(config.hidden_size, self.embed_dim, b...

[View in documentation](modeling_jukebox.py_docs.md)

### `filter_logits`

Occurrences: 3

Context: ...fig   logger = logging.get_logger(__name__)   def filter_logits(logits, top_k=0, top_p=0.0, filter_value=-float("...

[View in documentation](modeling_jukebox.py_docs.md)

### `filter_t`

Occurrences: 4

Context: ...   super().__init__()         blocks = []         filter_t = stride_t * 2         pad_t = stride_t // 2     ...

[View in documentation](modeling_jukebox.py_docs.md)

### `filter_value`

Occurrences: 3

Context: ...)   def filter_logits(logits, top_k=0, top_p=0.0, filter_value=-float("Inf")):     """     Filter a distribution...

[View in documentation](modeling_jukebox.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ... config.hidden_size)                 self.encoder.final_layer_norm = JukeboxLayerNorm(config.hidden_size)           ...

[View in documentation](modeling_jukebox.py_docs.md)

### `forward`

Occurrences: 31

Context: ...)         self.bias = nn.Parameter(bias)      def forward(self, hidden_states):         size_out = (*hidden...

[View in documentation](modeling_jukebox.py_docs.md)

### `forward_tokens`

Occurrences: 4

Context: ...okens_bs, metadata_bs):             w_hop = prior.forward_tokens(tokens_i[:, start:end], [], metadata_i, get_attn_...

[View in documentation](modeling_jukebox.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...         is nest, and is thus unreachable in the `from_dict` function         """         for config in model...

[View in documentation](modeling_jukebox.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """   @add_st...

[View in documentation](modeling_jukebox.py_docs.md)

### `full_tokens`

Occurrences: 17

Context: ...    return logits   def get_relevant_lyric_tokens(full_tokens, max_n_lyric_tokens, total_length, offset, durati...

[View in documentation](modeling_jukebox.py_docs.md)

### `genre_emb`

Occurrences: 2

Context: ... mask = (genre >= 0).float().unsqueeze(2)         genre_emb = (self.bow_genre_emb(genre.clamp(0)) * mask).sum...

[View in documentation](modeling_jukebox.py_docs.md)

### `genre_id`

Occurrences: 3

Context: ...           List of metadata such as `artist_id`, `genre_id` and the full list of lyric tokens which are used...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_acts`

Occurrences: 2

Context: ...den_states=None,         get_preds=False,         get_acts=False,         get_sep_loss=False,     ):        ...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_alignment`

Occurrences: 2

Context: ...     starts.append(start)     return starts   def get_alignment(music_tokens, labels, prior, config):     level =...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_attn_weights`

Occurrences: 5

Context: ...rd_tokens(tokens_i[:, start:end], [], metadata_i, get_attn_weights=attn_layers)             w_hops.append(w_hop[0][:...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_cond`

Occurrences: 3

Context: ...unks             )         return output      def get_cond(self, music_tokens_conds, metadata):         """ ...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_emb`

Occurrences: 4

Context: ...     else:             return loss, None      def get_emb(self, sample_t, n_samples, tokens, audio_conditio...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_encoder_loss`

Occurrences: 2

Context: ...       return last_encoder_hidden_states      def get_encoder_loss(self, last_encoder_hidden_states, target_lyrics):...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_encoder_states`

Occurrences: 3

Context: ...                last_encoder_hidden_states = self.get_encoder_states(lyric_tokens, sample=True)                 if no_...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_indices`

Occurrences: 3

Context: ...get_metadata(labels, start, config.sample_length, get_indices=True, offset=0)         tokens_bs = torch.chunk(t...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...riorConfig, JukeboxVQVAEConfig   logger = logging.get_logger(__name__)   def filter_logits(logits, top_k=0, to...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_mask`

Occurrences: 2

Context: ...ve(f"{fname}/lvl_{lvl}-sample-{i}", aud[i])   def get_mask(mask, query_length, key_value_length, blocks, spr...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_metadata`

Occurrences: 3

Context: ...rics tokens         metadata, indices_hop = prior.get_metadata(labels, start, config.sample_length, get_indices=...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_music_tokens_conds`

Occurrences: 2

Context: ...   else:             return labels, None      def get_music_tokens_conds(self, music_tokens, start, end):         """     ...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_preds`

Occurrences: 25

Context: ...         last_encoder_hidden_states=None,         get_preds=False,         get_acts=False,         get_sep_lo...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_relevant_lyric_tokens`

Occurrences: 2

Context: ...to_remove] = filter_value     return logits   def get_relevant_lyric_tokens(full_tokens, max_n_lyric_tokens, total_length, of...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_sep_loss`

Occurrences: 3

Context: ... get_preds=False,         get_acts=False,         get_sep_loss=False,     ):         """         Args:          ...

[View in documentation](modeling_jukebox.py_docs.md)

### `get_starts`

Occurrences: 4

Context: ...windows of size n_ctx separated by hop_length def get_starts(total_length, n_ctx, hop_length):     starts = []...

[View in documentation](modeling_jukebox.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...ention_multiplier * self.embed_dim)          self.head_dim = hidden_dim // config.n_heads         self.n_ctx...

[View in documentation](modeling_jukebox.py_docs.md)

### `hidden_dim`

Occurrences: 28

Context: ...es_scale=1.0):         super().__init__()         hidden_dim = config.res_convolution_multiplier * conv_width ...

[View in documentation](modeling_jukebox.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ...    super().__init__()         embed_dim = config.hidden_size         hidden_dim = int(config.mlp_multiplier * ...

[View in documentation](modeling_jukebox.py_docs.md)

### `hidden_state`

Occurrences: 8

Context: ...rd(self, hidden_states, all_levels=True):         hidden_state = hidden_states[-1]          # 32, 64 ...        ...

[View in documentation](modeling_jukebox.py_docs.md)

### `hidden_states`

Occurrences: 222

Context: ....bias = nn.Parameter(bias)      def forward(self, hidden_states):         size_out = (*hidden_states.size()[:-1],...

[View in documentation](modeling_jukebox.py_docs.md)

### `hop_fraction`

Occurrences: 2

Context: ...  padding_length = 0      hop_length = int(config.hop_fraction[-level - 1] * prior.n_ctx)     alignment_head, al...

[View in documentation](modeling_jukebox.py_docs.md)

### `hop_length`

Occurrences: 14

Context: ...ngth into hops/windows of size n_ctx separated by hop_length def get_starts(total_length, n_ctx, hop_length): ...

[View in documentation](modeling_jukebox.py_docs.md)

### `hop_lengths`

Occurrences: 2

Context: ...de, down in zip(strides_t, downs_t)]         self.hop_lengths = np.cumprod(self.downsamples)         self.level...

[View in documentation](modeling_jukebox.py_docs.md)

### `include_time_signal`

Occurrences: 6

Context: ...tioner(nn.Module):     def __init__(self, config, include_time_signal):         super().__init__()          embed_dim =...

[View in documentation](modeling_jukebox.py_docs.md)

### `indices_hop`

Occurrences: 3

Context: ...sample_length and lyrics tokens         metadata, indices_hop = prior.get_metadata(labels, start, config.sample...

[View in documentation](modeling_jukebox.py_docs.md)

### `indices_hops`

Occurrences: 3

Context: ...s = {alignment_layer}     alignment_hops = {}     indices_hops = {}     for start in tqdm(get_starts(total_lengt...

[View in documentation](modeling_jukebox.py_docs.md)

### `indices_list`

Occurrences: 3

Context: ...g, device=labels.device             )             indices_list = []  # what's the index of each current characte...

[View in documentation](modeling_jukebox.py_docs.md)

### `indices_to_remove`

Occurrences: 5

Context: ...ity less than the last token of the top-k         indices_to_remove = logits < torch.topk(logits, top_k, dim=-1)[0][....

[View in documentation](modeling_jukebox.py_docs.md)

### `init_codebook`

Occurrences: 2

Context: ...ates) * std         return hidden_states      def init_codebook(self, hidden_states):         nb_discrete_codes =...

[View in documentation](modeling_jukebox.py_docs.md)

### `init_cond`

Occurrences: 2

Context: ...         if missing_cond_len > 0:                 init_cond = torch.zeros(1, missing_cond_len).to(music_token...

[View in documentation](modeling_jukebox.py_docs.md)

### `init_scale`

Occurrences: 10

Context: ..._(module.weight, mean=0.0, std=0.02 * self.config.init_scale)         elif isinstance(module, JukeboxConv1D): ...

[View in documentation](modeling_jukebox.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...ort LayerNorm as FusedLayerNorm  from .... import initialization as init from ....activations import ACT2FN from ....

[View in documentation](modeling_jukebox.py_docs.md)

### `input_audio`

Occurrences: 12

Context: ...    return quantised_audio      def forward(self, input_audio):         music_tokens, quantised_states, commit_...

[View in documentation](modeling_jukebox.py_docs.md)

### `input_embeddings`

Occurrences: 1

Context: ...         """         Converts the input tokens to input_embeddings. Splits the lyrics form the rest of the metadata....

[View in documentation](modeling_jukebox.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ....eval()          >>> labels = tokenizer(**metas)["input_ids"]         >>> set_seed(0)         >>> zs = [torch...

[View in documentation](modeling_jukebox.py_docs.md)

### `input_shapes`

Occurrences: 4

Context: ...   # encoder-decoder transformer             self.input_shapes = [config.nb_relevant_lyric_tokens, config.n_ctx]...

[View in documentation](modeling_jukebox.py_docs.md)

### `input_tokens`

Occurrences: 4

Context: ...be merged into (lyrics, music tokens)             input_tokens = sampled_audio[-1]              itererator = tqd...

[View in documentation](modeling_jukebox.py_docs.md)

### `input_width`

Occurrences: 4

Context: ... JukeboxConv1D(nn.Module):     def __init__(self, input_width, output_width):         super().__init__()       ...

[View in documentation](modeling_jukebox.py_docs.md)

### `is_encoder`

Occurrences: 7

Context: ...lse,         metadata_conditioning=False,         is_encoder=False,     ):         """         Autoregressive ...

[View in documentation](modeling_jukebox.py_docs.md)

### `is_encoder_decoder`

Occurrences: 5

Context: ...coder-decoder or encoder and decoder         self.is_encoder_decoder = config.is_encoder_decoder         if config.is_...

[View in documentation](modeling_jukebox.py_docs.md)

### `is_key`

Occurrences: 3

Context: ..._shape)      def split_heads(self, hidden_states, is_key=False):         new_hidden_states_shape = (      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `key_len`

Occurrences: 5

Context: ...ed_dim = value.shape  # For sample, query_len= 1, key_len = value_len = sample_t         if sample:        ...

[View in documentation](modeling_jukebox.py_docs.md)

### `key_states`

Occurrences: 4

Context: ...d_attn = False      def _attn(self, query_states, key_states, value_states, sample):         scale = self.scal...

[View in documentation](modeling_jukebox.py_docs.md)

### `key_value_length`

Occurrences: 8

Context: ...-{i}", aud[i])   def get_mask(mask, query_length, key_value_length, blocks, spread, device, sample, sample_t):     #...

[View in documentation](modeling_jukebox.py_docs.md)

### `l_cache`

Occurrences: 3

Context: ...alue = self._append_cache(key, value)             l_cache = self._suff_cache_len()             if self._cac...

[View in documentation](modeling_jukebox.py_docs.md)

### `last_encoder_hidden_states`

Occurrences: 43

Context: ...ample)      def factored_qkv(self, hidden_states, last_encoder_hidden_states=None, sample=False):         curr_ctx = hidden_st...

[View in documentation](modeling_jukebox.py_docs.md)

### `latent_state`

Occurrences: 4

Context: ...       encoder = self.encoders[level]             latent_state = encoder(input_audio)             latent_states....

[View in documentation](modeling_jukebox.py_docs.md)

### `latent_states`

Occurrences: 27

Context: ...ce)      def update_codebook(self, hidden_states, latent_states):         mu, codebook_width, nb_discrete_codes =...

[View in documentation](modeling_jukebox.py_docs.md)

### `latent_states_onehot`

Occurrences: 4

Context: ...screte_codes, batch_size * seq_length             latent_states_onehot = torch.zeros(nb_discrete_codes, hidden_states.sh...

[View in documentation](modeling_jukebox.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...all.         """          def _should_record_attn(layer_idx):             if isinstance(record_attn, bool):  ...

[View in documentation](modeling_jukebox.py_docs.md)

### `layer_norm`

Occurrences: 3

Context: ...ut.numel() > self.max_numel:             return F.layer_norm(input, self.normalized_shape, self.weight, self.b...

[View in documentation](modeling_jukebox.py_docs.md)

### `level`

Occurrences: 118

Context: ...ignment(music_tokens, labels, prior, config):     level = prior.levels - 1  # Top level used     n_ctx = ...

[View in documentation](modeling_jukebox.py_docs.md)

### `level_block`

Occurrences: 10

Context: ...     for level in range(self.levels):             level_block = self.level_blocks[level]             hidden_sta...

[View in documentation](modeling_jukebox.py_docs.md)

### `level_blocks`

Occurrences: 11

Context: ...nit__()         self.levels = levels         self.level_blocks = nn.ModuleList()          iterator = zip(list(ra...

[View in documentation](modeling_jukebox.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...oxConditionalAutoregressive) and hasattr(module, "lm_head"):             init.normal_(module.lm_head.weight...

[View in documentation](modeling_jukebox.py_docs.md)

### `loss_fn`

Occurrences: 4

Context: ...fc_proj_out(hidden_states)  # Predictions         loss_fn = nn.CrossEntropyLoss()         if get_sep_loss: ...

[View in documentation](modeling_jukebox.py_docs.md)

### `lower`

Occurrences: 2

Context: ... timing, artist,     genre, lyrics and codes from lower-levels Priors.      Args:         config (`Jukebo...

[View in documentation](modeling_jukebox.py_docs.md)

### `lower_batch_size`

Occurrences: 3

Context: ...ze=32,         sampling_temperature=0.98,         lower_batch_size=16,         max_batch_size=16,         sample_len...

[View in documentation](modeling_jukebox.py_docs.md)

### `lyric_acts`

Occurrences: 4

Context: ... self.encoder.to(lyric_tokens.device)             lyric_acts = self.encoder(lyric_tokens, None, None, None)   ...

[View in documentation](modeling_jukebox.py_docs.md)

### `lyric_acts_width`

Occurrences: 1

Context: ...and self.lyric_conditioning:                 self.lyric_acts_width = encoder_config.hidden_size                 self...

[View in documentation](modeling_jukebox.py_docs.md)

### `lyric_alignments`

Occurrences: 1

Context: ...torch.save({"alignments": alignments}, f"{logdir}/lyric_alignments.pt")          return music_tokens      @add_start...

[View in documentation](modeling_jukebox.py_docs.md)

### `lyric_and_music_tokens`

Occurrences: 9

Context: ..._sample(         self,         n_samples,         lyric_and_music_tokens,         audio_conditioning=None,         metadat...

[View in documentation](modeling_jukebox.py_docs.md)

### `lyric_conditioning`

Occurrences: 4

Context: ...          self.n_ctx = config.n_ctx          self.lyric_conditioning = config.nb_relevant_lyric_tokens > 0         sel...

[View in documentation](modeling_jukebox.py_docs.md)

### `lyric_hidden_states`

Occurrences: 2

Context: ...ntropyLoss()         if get_sep_loss:             lyric_hidden_states = hidden_states[:, : self.encoder_len].reshape(-1...

[View in documentation](modeling_jukebox.py_docs.md)

### `lyric_loss`

Occurrences: 2

Context: ...r_len :].reshape(-1, self.embed_dim)              lyric_loss = loss_fn(lyric_hidden_states, target[:, : self.e...

[View in documentation](modeling_jukebox.py_docs.md)

### `lyric_sequence_length`

Occurrences: 3

Context: ...d shape `(self.levels, self.config.max_nb_genre + lyric_sequence_length)` :                 List of metadata such as `art...

[View in documentation](modeling_jukebox.py_docs.md)

### `lyric_tokens`

Occurrences: 14

Context: ...lf.nb_relevant_lyric_tokens             metadata, lyric_tokens = metadata[:, :n_labels], metadata[:, n_labels:] ...

[View in documentation](modeling_jukebox.py_docs.md)

### `lyric_vocab_size`

Occurrences: 6

Context: ...tx]             self.embed_dim_shift = [0, config.lyric_vocab_size]             self.width = config.hidden_size     ...

[View in documentation](modeling_jukebox.py_docs.md)

### `math`

Occurrences: 2

Context: ...the License. """PyTorch Jukebox model."""  import math import os from typing import Optional  import num...

[View in documentation](modeling_jukebox.py_docs.md)

### `max_batch_size`

Occurrences: 14

Context: ...offset, sampling_kwargs, level, tokens_to_sample, max_batch_size     ):         prior = self.priors[level]        ...

[View in documentation](modeling_jukebox.py_docs.md)

### `max_duration`

Occurrences: 4

Context: ...ge = (config.min_duration * sampling_rate, config.max_duration * sampling_rate)             absolute_pos_range =...

[View in documentation](modeling_jukebox.py_docs.md)

### `max_n_lyric_tokens`

Occurrences: 13

Context: ...gits   def get_relevant_lyric_tokens(full_tokens, max_n_lyric_tokens, total_length, offset, duration):     """     Ext...

[View in documentation](modeling_jukebox.py_docs.md)

### `max_nb_genre`

Occurrences: 3

Context: ... `n_sample`, and shape `(self.levels, self.config.max_nb_genre + lyric_sequence_length)` :                 List ...

[View in documentation](modeling_jukebox.py_docs.md)

### `max_nb_genres`

Occurrences: 6

Context: ...  music_tokens_shape = config.n_ctx          self.max_nb_genres = config.max_nb_genres         self.bow_genre_emb...

[View in documentation](modeling_jukebox.py_docs.md)

### `max_numel`

Occurrences: 2

Context: ...lf.width = np.prod(normalized_shape)         self.max_numel = 65535 * self.width      def forward(self, input...

[View in documentation](modeling_jukebox.py_docs.md)

### `merge_heads`

Occurrences: 2

Context: ...ue_states)         return context_states      def merge_heads(self, hidden_states):         hidden_states = hid...

[View in documentation](modeling_jukebox.py_docs.md)

### `merged_decoder`

Occurrences: 1

Context: ...onfig.nb_relevant_lyric_tokens          if config.merged_decoder:             # Merged piped model uses this setup...

[View in documentation](modeling_jukebox.py_docs.md)

### `metadata_bs`

Occurrences: 2

Context: ... = torch.chunk(tokens, batch_size, dim=0)         metadata_bs = torch.chunk(metadata, batch_size, dim=0)       ...

[View in documentation](modeling_jukebox.py_docs.md)

### `metadata_conditioning`

Occurrences: 37

Context: ...m=None,         audio_conditioning=False,         metadata_conditioning=False,         is_encoder=False,     ):         "...

[View in documentation](modeling_jukebox.py_docs.md)

### `metadata_dims`

Occurrences: 1

Context: ...pling_rate         nb_genres, nb_artists = config.metadata_dims         music_tokens_shape = config.n_ctx        ...

[View in documentation](modeling_jukebox.py_docs.md)

### `metadata_embedding`

Occurrences: 4

Context: ...  if self.metadata_conditioning:             self.metadata_embedding = JukeboxLabelConditioner(config, include_time_si...

[View in documentation](modeling_jukebox.py_docs.md)

### `metadata_i`

Occurrences: 4

Context: ... dim=0)         w_hops = []         for tokens_i, metadata_i in zip(tokens_bs, metadata_bs):             w_hop...

[View in documentation](modeling_jukebox.py_docs.md)

### `metadata_list`

Occurrences: 2

Context: ..._tokens_conds, n_samples, max_batch_size)         metadata_list = self.split_batch(metadata, n_samples, max_batch...

[View in documentation](modeling_jukebox.py_docs.md)

### `metadata_pos`

Occurrences: 2

Context: ...okens = None, None         metadata_conditioning, metadata_pos = (             self.metadata_embedding(metadata)...

[View in documentation](modeling_jukebox.py_docs.md)

### `min_distance`

Occurrences: 2

Context: ..._size * latent_states , codebook_weights)         min_distance, music_tokens = torch.min(distance, dim=-1)      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `min_duration`

Occurrences: 5

Context: ..._signal:             total_length_range = (config.min_duration * sampling_rate, config.max_duration * sampling_r...

[View in documentation](modeling_jukebox.py_docs.md)

### `missing_cond_len`

Occurrences: 3

Context: ...sample : end // self.cond_downsample]             missing_cond_len = self.n_ctx // self.cond_downsample - music_toke...

[View in documentation](modeling_jukebox.py_docs.md)

### `mlp_multiplier`

Occurrences: 1

Context: ...onfig.hidden_size         hidden_dim = int(config.mlp_multiplier * embed_dim)          self.c_fc = JukeboxConv1D(e...

[View in documentation](modeling_jukebox.py_docs.md)

### `model_config`

Occurrences: 8

Context: ...iors)]         )      def set_shared_params(self, model_config):         """         Initialises the parameters ...

[View in documentation](modeling_jukebox.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... init from ....activations import ACT2FN from ....modeling_utils import PreTrainedModel from ....utils import add_...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_token_loss`

Occurrences: 2

Context: ...coder_len].reshape(-1)) / np.log(2.0)             music_token_loss = loss_fn(token_hidden_states, target[:, self.enc...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_tokens`

Occurrences: 130

Context: ...pend(start)     return starts   def get_alignment(music_tokens, labels, prior, config):     level = prior.levels...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_tokens_cond`

Occurrences: 9

Context: ...      """         if self.level != 0:             music_tokens_cond = music_tokens[self.level - 1]             music_...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_tokens_conds`

Occurrences: 22

Context: ...kens_cond, init_cond), dim=-1).long()             music_tokens_conds = [music_tokens_cond]         else:             m...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_tokens_conds_i`

Occurrences: 2

Context: ...a_list), leave=False)         for music_tokens_i, music_tokens_conds_i, metadata_i in iterator:             name = ["Anc...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_tokens_conds_list`

Occurrences: 2

Context: ...ampled_tokens, n_samples, max_batch_size)         music_tokens_conds_list = self.split_batch(music_tokens_conds, n_samples,...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_tokens_i`

Occurrences: 8

Context: ...[]         for i in range(bs_chunks):             music_tokens_i = [chunks[i] for chunks in token_chunks]         ...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_tokens_level`

Occurrences: 2

Context: ...music_tokens_i)         music_tokens = [torch.cat(music_tokens_level, dim=0) for music_tokens_level in zip(*music_toke...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_tokens_list`

Occurrences: 5

Context: ...orch.chunk(input_audio, bs_chunks, dim=0)         music_tokens_list = []         for chunk_i in audio_chunks:        ...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_tokens_new`

Occurrences: 2

Context: ...    # Update music_tokens with new sample         music_tokens_new = sampled_tokens[:, -new_tokens:]         music_t...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_tokens_shape`

Occurrences: 5

Context: ...dint(0, self.nb_discrete_codes, size=(n_samples, *music_tokens_shape), device="cpu")             for music_tokens_shap...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_tokens_shapes`

Occurrences: 2

Context: ...self.levels = levels = config.levels         self.music_tokens_shapes = [             (int(self.sample_length // self.h...

[View in documentation](modeling_jukebox.py_docs.md)

### `music_vocab_size`

Occurrences: 4

Context: ... = embed_dim if embed_dim is not None else config.music_vocab_size         self.embed_tokens = nn.Embedding(self.emb...

[View in documentation](modeling_jukebox.py_docs.md)

### `n_blocks`

Occurrences: 2

Context: ...t = self._offset(seq_len) if query else 0         n_blocks = (seq_len + offset + self.block_ctx - 1) // self...

[View in documentation](modeling_jukebox.py_docs.md)

### `n_ctx`

Occurrences: 66

Context: ...   # Break total_length into hops/windows of size n_ctx separated by hop_length def get_starts(total_leng...

[View in documentation](modeling_jukebox.py_docs.md)

### `n_depth`

Occurrences: 3

Context: ...dule):     def __init__(self, config, conv_width, n_depth, reverse_dilation=False):         super().__init_...

[View in documentation](modeling_jukebox.py_docs.md)

### `n_heads`

Occurrences: 7

Context: ... self.embed_dim = config.hidden_size         self.n_heads = config.n_heads         self.dropout = config.at...

[View in documentation](modeling_jukebox.py_docs.md)

### `n_labels`

Occurrences: 3

Context: ... """         if metadata is not None:             n_labels = metadata.shape[1] - self.nb_relevant_lyric_toke...

[View in documentation](modeling_jukebox.py_docs.md)

### `n_passes`

Occurrences: 4

Context: ...f split_chunks(self, length, chunk_size):         n_passes = (length + chunk_size - 1) // chunk_size        ...

[View in documentation](modeling_jukebox.py_docs.md)

### `n_repeats`

Occurrences: 2

Context: ...     if dim < self.nb_discrete_codes:             n_repeats = (self.nb_discrete_codes + dim - 1) // dim      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `n_sample`

Occurrences: 3

Context: ...      labels (`list[torch.LongTensor]` of length `n_sample`, and shape `(self.levels, self.config.max_nb_gen...

[View in documentation](modeling_jukebox.py_docs.md)

### `n_samples`

Occurrences: 30

Context: ...        return music_tokens      def sample(self, n_samples):         music_tokens = [             torch.rand...

[View in documentation](modeling_jukebox.py_docs.md)

### `n_time`

Occurrences: 9

Context: ...d, not <=     end     """      def __init__(self, n_time, embed_dim, range, out_width, clamp=False):      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `n_vocab`

Occurrences: 2

Context: ...s to the dimension of the codebook, or the sum of n_vocab (lyrics) and codebook dimension,                 ...

[View in documentation](modeling_jukebox.py_docs.md)

### `nb_artists`

Occurrences: 2

Context: ...ng_rate = config.sampling_rate         nb_genres, nb_artists = config.metadata_dims         music_tokens_shape...

[View in documentation](modeling_jukebox.py_docs.md)

### `nb_discrete_codes`

Occurrences: 23

Context: ...EConfig):         super().__init__()         self.nb_discrete_codes = config.nb_discrete_codes         self.codebook_...

[View in documentation](modeling_jukebox.py_docs.md)

### `nb_genres`

Occurrences: 2

Context: ...     sampling_rate = config.sampling_rate         nb_genres, nb_artists = config.metadata_dims         music_...

[View in documentation](modeling_jukebox.py_docs.md)

### `nb_key_blocks`

Occurrences: 3

Context: ...locks = query_length // block_ctx                 nb_key_blocks = seq_len // block_ctx                 seq_len = ...

[View in documentation](modeling_jukebox.py_docs.md)

### `nb_priors`

Occurrences: 6

Context: ...urrent level of the Prior. Should be in range `[0,nb_priors]`.         nb_priors (`int`, *optional*, defaults...

[View in documentation](modeling_jukebox.py_docs.md)

### `nb_query_blocks`

Occurrences: 5

Context: ...       if query_length < seq_len:                 nb_query_blocks = query_length // block_ctx                 nb_ke...

[View in documentation](modeling_jukebox.py_docs.md)

### `nb_relevant_lyric_tokens`

Occurrences: 24

Context: ...ts          # alignment_hop has shape (bs, n_ctx, nb_relevant_lyric_tokens)         # indices_hop is a list of len=bs, each ...

[View in documentation](modeling_jukebox.py_docs.md)

### `nb_sampled_tokens`

Occurrences: 4

Context: ...tokens[level]         n_ctx = prior.n_ctx         nb_sampled_tokens = sampled_tokens.shape[1]         if nb_sampled_t...

[View in documentation](modeling_jukebox.py_docs.md)

### `new_hidden_states_shape`

Occurrences: 4

Context: ...n_states.permute(0, 2, 1, 3).contiguous()         new_hidden_states_shape = (*hidden_states.size()[:-2], hidden_states.size...

[View in documentation](modeling_jukebox.py_docs.md)

### `new_tokens`

Occurrences: 3

Context: ...tokens = previous_sampled_tokens.shape[1]         new_tokens = sample_tokens - previous_sampled_tokens.shape[1...

[View in documentation](modeling_jukebox.py_docs.md)

### `next_token_prediction_loss`

Occurrences: 6

Context: ...tioning]             )             (encoder_loss, next_token_prediction_loss), preds = self.prior(                 tokens, aud...

[View in documentation](modeling_jukebox.py_docs.md)

### `next_token_prediction_loss_dims`

Occurrences: 3

Context: ...etadata_conditioning,             )          self.next_token_prediction_loss_dims = config.n_ctx         self.total_loss_dims = sel...

[View in documentation](modeling_jukebox.py_docs.md)

### `no_grad`

Occurrences: 16

Context: ..._width, self.nb_discrete_codes         with torch.no_grad():             # Calculate new centres           ...

[View in documentation](modeling_jukebox.py_docs.md)

### `no_past_context`

Occurrences: 4

Context: ... Number of tokens to sample.          """         no_past_context = music_tokens is None or music_tokens.shape[1] =...

[View in documentation](modeling_jukebox.py_docs.md)

### `norm_code`

Occurrences: 2

Context: ...codes, 1) >= self.threshold).float()              norm_code = self.codebook_sum.view(nb_discrete_codes, codeb...

[View in documentation](modeling_jukebox.py_docs.md)

### `normalised_position`

Occurrences: 2

Context: ... [0,1..,embed_dim) -> [0,1...,embed_dim-1         normalised_position = (position - self.pos_min) / (self.pos_max - sel...

[View in documentation](modeling_jukebox.py_docs.md)

### `normalized_shape`

Occurrences: 4

Context: ...LayerNorm(FusedLayerNorm):     def __init__(self, normalized_shape, eps=1e-5, elementwise_affine=True):         supe...

[View in documentation](modeling_jukebox.py_docs.md)

### `num_layers`

Occurrences: 6

Context: ...idden_size)         self.res_scale = 1.0 / config.num_layers if config.attn_res_scale else 1.0         self.at...

[View in documentation](modeling_jukebox.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ath import os from typing import Optional  import numpy as np import torch import torch.nn.functional as ...

[View in documentation](modeling_jukebox.py_docs.md)

### `old_codebook`

Occurrences: 3

Context: ..._codes]              # Update centres             old_codebook = self.codebook             self.codebook_sum = m...

[View in documentation](modeling_jukebox.py_docs.md)

### `old_key`

Occurrences: 3

Context: ....cache["value"] = value         else:             old_key, old_value = key, value             key = torch.c...

[View in documentation](modeling_jukebox.py_docs.md)

### `old_value`

Occurrences: 3

Context: ...alue"] = value         else:             old_key, old_value = key, value             key = torch.cat([self.ca...

[View in documentation](modeling_jukebox.py_docs.md)

### `out_width`

Occurrences: 2

Context: ...     def __init__(self, n_time, embed_dim, range, out_width, clamp=False):         super().__init__()        ...

[View in documentation](modeling_jukebox.py_docs.md)

### `output_states`

Occurrences: 5

Context: ...tes, last_encoder_hidden_states, sample)          output_states = self.layer_norm_1(residuals + hidden_states)   ...

[View in documentation](modeling_jukebox.py_docs.md)

### `output_width`

Occurrences: 6

Context: ...D(nn.Module):     def __init__(self, input_width, output_width):         super().__init__()         self.input_w...

[View in documentation](modeling_jukebox.py_docs.md)

### `pad_t`

Occurrences: 4

Context: ...ocks = []         filter_t = stride_t * 2         pad_t = stride_t // 2         if down_t > 0:           ...

[View in documentation](modeling_jukebox.py_docs.md)

### `padding_length`

Occurrences: 3

Context: ...ens.shape[1]     if total_length < n_ctx:         padding_length = n_ctx - total_length         tokens = torch.cat...

[View in documentation](modeling_jukebox.py_docs.md)

### `pos_emb`

Occurrences: 11

Context: ..., width):         super().__init__()         self.pos_emb = nn.Parameter(torch.empty((embed_dim, width)))  ...

[View in documentation](modeling_jukebox.py_docs.md)

### `pos_emb_dropout`

Occurrences: 2

Context: ...ding(self.n_ctx, config.hidden_size)         self.pos_emb_dropout = nn.Dropout(config.emb_dropout)          self.tr...

[View in documentation](modeling_jukebox.py_docs.md)

### `pos_end`

Occurrences: 10

Context: ...RangeEmbedding` interpolate the given [pos_start, pos_end] to obtain an equivalent of time positional     e...

[View in documentation](modeling_jukebox.py_docs.md)

### `pos_max`

Occurrences: 6

Context: ...(embed_dim, out_width)         self.pos_min, self.pos_max = range         self.clamp = clamp      def forwa...

[View in documentation](modeling_jukebox.py_docs.md)

### `pos_min`

Occurrences: 7

Context: ...= nn.Embedding(embed_dim, out_width)         self.pos_min, self.pos_max = range         self.clamp = clamp ...

[View in documentation](modeling_jukebox.py_docs.md)

### `pos_start`

Occurrences: 15

Context: ...he `JukeboxRangeEmbedding` interpolate the given [pos_start, pos_end] to obtain an equivalent of time positio...

[View in documentation](modeling_jukebox.py_docs.md)

### `postprocess`

Occurrences: 2

Context: ...2          return hidden_states, prenorm      def postprocess(self, latent_states, dequantised_states, x_shape)...

[View in documentation](modeling_jukebox.py_docs.md)

### `preprocess`

Occurrences: 4

Context: ...r": used_curr, "usage": usage, "dk": dk}      def preprocess(self, hidden_states):         hidden_states = hid...

[View in documentation](modeling_jukebox.py_docs.md)

### `prev_block_attn`

Occurrences: 4

Context: ...spose_block_attn, "autoregressive"),             "prev_block_attn": (self.prev_block_attn, None),             "summ...

[View in documentation](modeling_jukebox.py_docs.md)

### `prev_l`

Occurrences: 5

Context: ...   block = (seq_len - 1) // block_ctx             prev_l = (block - 1) * block_ctx             if block > ...

[View in documentation](modeling_jukebox.py_docs.md)

### `previous`

Occurrences: 2

Context: ...ioning on music tokens (either from audio or from previous levels or both)         self.audio_conditioning =...

[View in documentation](modeling_jukebox.py_docs.md)

### `previous_block_length`

Occurrences: 2

Context: ...     location in the context.         """         previous_block_length = (self.sample_t - 1) % self.block_ctx + 1 + self...

[View in documentation](modeling_jukebox.py_docs.md)

### `previous_sampled_tokens`

Occurrences: 4

Context: ...c_tokens already sampled at current level         previous_sampled_tokens = music_tokens[level][:, start:end]          samp...

[View in documentation](modeling_jukebox.py_docs.md)

### `prime_attn`

Occurrences: 6

Context: ....qkv = self.decode_qkv         elif attn_func == "prime_attn":             self.qkv = self.prime_qkv         e...

[View in documentation](modeling_jukebox.py_docs.md)

### `prime_qkv`

Occurrences: 2

Context: ...func == "prime_attn":             self.qkv = self.prime_qkv         else:             self.qkv = self.factore...

[View in documentation](modeling_jukebox.py_docs.md)

### `prime_sample`

Occurrences: 1

Context: ...coder:                 if no_past_context:  # the prime_sample function will be used with music_tokens set to No...

[View in documentation](modeling_jukebox.py_docs.md)

### `primed_sample`

Occurrences: 5

Context: ...unk_size + 1]         return chunk_sizes      def primed_sample(         self,         n_samples,         lyric_a...

[View in documentation](modeling_jukebox.py_docs.md)

### `prior_alignment_head`

Occurrences: 1

Context: ...ctx)     alignment_head, alignment_layer = config.prior_alignment_head[0], config.prior_alignment_layer[0]     attn_laye...

[View in documentation](modeling_jukebox.py_docs.md)

### `prior_alignment_layer`

Occurrences: 1

Context: ...nt_layer = config.prior_alignment_head[0], config.prior_alignment_layer[0]     attn_layers = {alignment_layer}     alignm...

[View in documentation](modeling_jukebox.py_docs.md)

### `prior_configs`

Occurrences: 2

Context: ...= nn.ModuleList(             [JukeboxPrior(config.prior_configs[level], level) for level in range(config.nb_prior...

[View in documentation](modeling_jukebox.py_docs.md)

### `prior_embed_dim_shift`

Occurrences: 1

Context: ...cture. As the embedding layer is         shared, `prior_embed_dim_shift` shifts the music token ids by `lyric_vocab_size`...

[View in documentation](modeling_jukebox.py_docs.md)

### `prior_postprocess`

Occurrences: 2

Context: ...(tokens, dim=1), torch.cat(conds, dim=1)      def prior_postprocess(self, tokens):         """         Shifts back th...

[View in documentation](modeling_jukebox.py_docs.md)

### `prior_preprocess`

Occurrences: 4

Context: ...= None         return music_tokens_conds      def prior_preprocess(self, tokens, conds):         """         Shifts ...

[View in documentation](modeling_jukebox.py_docs.md)

### `proj_in`

Occurrences: 4

Context: ...           pad_t = stride_t // 2             self.proj_in = nn.Conv1d(embed_dim, hidden_dim, 3, 1, 1)      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `proj_out`

Occurrences: 2

Context: ...Resnet1D(config, hidden_dim, depth))         self.proj_out = nn.Conv1d(hidden_dim, config.embed_dim, 3, 1, 1...

[View in documentation](modeling_jukebox.py_docs.md)

### `quantise`

Occurrences: 3

Context: ...return latent_states, dequantised_states      def quantise(self, latent_states):         # Calculate latent ...

[View in documentation](modeling_jukebox.py_docs.md)

### `quantised_audio`

Occurrences: 2

Context: ...None:             end_level = self.levels         quantised_audio = [             level_block.decode(z) for (level_...

[View in documentation](modeling_jukebox.py_docs.md)

### `quantised_state`

Occurrences: 4

Context: ... = input_audio[level]             sampled_tokens, quantised_state, commit_loss, metric = level_block(              ...

[View in documentation](modeling_jukebox.py_docs.md)

### `quantised_states`

Occurrences: 3

Context: ...forward(self, input_audio):         music_tokens, quantised_states, commit_losses, metrics = [], [], [], []         ...

[View in documentation](modeling_jukebox.py_docs.md)

### `query_len`

Occurrences: 5

Context: ..., seq_len, embed_dim = value.shape  # For sample, query_len= 1, key_len = value_len = sample_t         if sam...

[View in documentation](modeling_jukebox.py_docs.md)

### `query_length`

Occurrences: 29

Context: ...l_{lvl}-sample-{i}", aud[i])   def get_mask(mask, query_length, key_value_length, blocks, spread, device, sample...

[View in documentation](modeling_jukebox.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...    self.record_attn = False      def _attn(self, query_states, key_states, value_states, sample):         scale...

[View in documentation](modeling_jukebox.py_docs.md)

### `randn_like`

Occurrences: 1

Context: ...            hidden_states = hidden_states + torch.randn_like(hidden_states) * std         return hidden_states...

[View in documentation](modeling_jukebox.py_docs.md)

### `raw_audio`

Occurrences: 17

Context: ...boxBottleneckBlock(config))      def encode(self, raw_audio):         music_tokens = [             level_bloc...

[View in documentation](modeling_jukebox.py_docs.md)

### `raw_audio_conditioning`

Occurrences: 5

Context: ...hidden_size)      def forward(self, music_tokens, raw_audio_conditioning=None):         """         Args:             musi...

[View in documentation](modeling_jukebox.py_docs.md)

### `raw_to_tokens`

Occurrences: 10

Context: ....level] if self.level != 0 else None         self.raw_to_tokens = np.prod(self.downsamples[: nb_priors - self.lev...

[View in documentation](modeling_jukebox.py_docs.md)

### `record_attn`

Occurrences: 10

Context: ...s  # length of the encoder input ids         self.record_attn = False      def _attn(self, query_states, key_st...

[View in documentation](modeling_jukebox.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...ne         self.codebook_elem = None         self.register_buffer("codebook", torch.zeros(self.nb_discrete_codes, s...

[View in documentation](modeling_jukebox.py_docs.md)

### `relative_pos_emb`

Occurrences: 2

Context: ...s_range, embed_dim             )             self.relative_pos_emb = JukeboxRangeEmbedding(                 music_to...

[View in documentation](modeling_jukebox.py_docs.md)

### `relative_pos_range`

Occurrences: 2

Context: ... config.max_duration * sampling_rate)             relative_pos_range = (0.0, 1.0)             self.total_length_emb = ...

[View in documentation](modeling_jukebox.py_docs.md)

### `res_conv_depth`

Occurrences: 2

Context: ...elf.multipliers[level]             depth = config.res_conv_depth * self.multipliers[level]             self.encode...

[View in documentation](modeling_jukebox.py_docs.md)

### `res_conv_width`

Occurrences: 2

Context: ...evel in range(levels):             width = config.res_conv_width * self.multipliers[level]             depth = con...

[View in documentation](modeling_jukebox.py_docs.md)

### `res_convolution_multiplier`

Occurrences: 1

Context: ...   super().__init__()         hidden_dim = config.res_convolution_multiplier * conv_width         dilation = config.res_dilati...

[View in documentation](modeling_jukebox.py_docs.md)

### `res_dilation_cycle`

Occurrences: 1

Context: ...).__init__()         self.dilation_cycle = config.res_dilation_cycle         res_scale = 1.0 if not config.conv_res_sc...

[View in documentation](modeling_jukebox.py_docs.md)

### `res_dilation_growth_rate`

Occurrences: 1

Context: ...multiplier * conv_width         dilation = config.res_dilation_growth_rate**depth         padding = dilation          self.r...

[View in documentation](modeling_jukebox.py_docs.md)

### `res_downs_t`

Occurrences: 3

Context: ...super().__init__(config)         downs_t = config.res_downs_t         strides_t = config.res_strides_t         ...

[View in documentation](modeling_jukebox.py_docs.md)

### `res_scale`

Occurrences: 9

Context: ...  def __init__(self, config, conv_width, depth=1, res_scale=1.0):         super().__init__()         hidden_d...

[View in documentation](modeling_jukebox.py_docs.md)

### `res_strides_t`

Occurrences: 3

Context: ...t = config.res_downs_t         strides_t = config.res_strides_t         if not config.sample_length:             ...

[View in documentation](modeling_jukebox.py_docs.md)

### `resid_dropout`

Occurrences: 4

Context: ....act_fn]         self.dropout = nn.Dropout(config.resid_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modeling_jukebox.py_docs.md)

### `resnet_block`

Occurrences: 2

Context: ...lation:             blocks.reverse()         self.resnet_block = nn.ModuleList(blocks)      def forward(self, hi...

[View in documentation](modeling_jukebox.py_docs.md)

### `reverse_dilation`

Occurrences: 5

Context: ...  def __init__(self, config, conv_width, n_depth, reverse_dilation=False):         super().__init__()         self.d...

[View in documentation](modeling_jukebox.py_docs.md)

### `sample`

Occurrences: 75

Context: ...les.         offset (`int`):             Starting sample in the music. If the offset is greater than 0, th...

[View in documentation](modeling_jukebox.py_docs.md)

### `sample_length`

Occurrences: 20

Context: ...nd = start + n_ctx         # set metadata offset, sample_length and lyrics tokens         metadata, indices_hop =...

[View in documentation](modeling_jukebox.py_docs.md)

### `sample_length_in_seconds`

Occurrences: 4

Context: ...  config.sample_length = (                 config.sample_length_in_seconds * config.sampling_rate // top_raw_to_tokens      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `sample_level`

Occurrences: 2

Context: ...at level=level with hop_length=hop_length     def sample_level(         self, music_tokens, labels, offset, samp...

[View in documentation](modeling_jukebox.py_docs.md)

### `sample_levels`

Occurrences: 18

Context: ...lf,         music_tokens,         labels,         sample_levels,         metas=None,         chunk_size=32,      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `sample_partial_window`

Occurrences: 2

Context: ...okens_to_sample new tokens on level=level     def sample_partial_window(         self, music_tokens, labels, offset, samp...

[View in documentation](modeling_jukebox.py_docs.md)

### `sample_single_window`

Occurrences: 3

Context: ...s - n_ctx + tokens_to_sample          return self.sample_single_window(music_tokens, labels, offset, sampling_kwargs, le...

[View in documentation](modeling_jukebox.py_docs.md)

### `sample_t`

Occurrences: 36

Context: ...key_value_length, blocks, spread, device, sample, sample_t):     # returns a mask of shape 1 x 1 x query_len...

[View in documentation](modeling_jukebox.py_docs.md)

### `sample_tokens`

Occurrences: 34

Context: ...      top_p=0.0,         get_preds=False,         sample_tokens=None,     ):         if sample_tokens is None:   ...

[View in documentation](modeling_jukebox.py_docs.md)

### `sampled_audio`

Occurrences: 11

Context: ...music_tokens.view(batch_size, -1).long()          sampled_audio = torch.split(lyric_and_music_tokens, 1, dim=1)  ...

[View in documentation](modeling_jukebox.py_docs.md)

### `sampled_audio_prime`

Occurrences: 4

Context: ...ng past key value", leave=False):                 sampled_audio_prime, conds_prime = [], []                 for sample_...

[View in documentation](modeling_jukebox.py_docs.md)

### `sampled_tokens`

Occurrences: 9

Context: ...   hidden_states = input_audio[level]             sampled_tokens, quantised_state, commit_loss, metric = level_blo...

[View in documentation](modeling_jukebox.py_docs.md)

### `sampling_kwargs`

Occurrences: 27

Context: ...            condition the generation.             sampling_kwargs (`dict[Any]`):                 Various additional...

[View in documentation](modeling_jukebox.py_docs.md)

### `sampling_rate`

Occurrences: 9

Context: ...         config.sample_length_in_seconds * config.sampling_rate // top_raw_to_tokens             ) * top_raw_to_t...

[View in documentation](modeling_jukebox.py_docs.md)

### `sampling_temperature`

Occurrences: 3

Context: ...       metas=None,         chunk_size=32,         sampling_temperature=0.98,         lower_batch_size=16,         max_ba...

[View in documentation](modeling_jukebox.py_docs.md)

### `save_results`

Occurrences: 4

Context: ...    sample_tokens=None,         offset=0,         save_results=True,         sample_length=None,     ) -> list[t...

[View in documentation](modeling_jukebox.py_docs.md)

### `save_temp_audio`

Occurrences: 2

Context: ...nts.append(alignment)     return alignments   def save_temp_audio(fname, lvl, metas, aud):     aud = torch.clamp(au...

[View in documentation](modeling_jukebox.py_docs.md)

### `saved_attn_weights`

Occurrences: 7

Context: ...ttn_func=attention_pattern(depth)))          self.saved_attn_weights = []      def set_record_attn(self, record_attn):...

[View in documentation](modeling_jukebox.py_docs.md)

### `seq_len`

Occurrences: 44

Context: ... encode(self, latent_states):         samples, _, seq_len = latent_states.shape          # Preprocess.     ...

[View in documentation](modeling_jukebox.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...res             # nb_discrete_codes, batch_size * seq_length             latent_states_onehot = torch.zeros(nb...

[View in documentation](modeling_jukebox.py_docs.md)

### `set_description`

Occurrences: 2

Context: ...       for sample_t in iter:                 iter.set_description(f"Ancestral sampling {sample_tokens} music tokens...

[View in documentation](modeling_jukebox.py_docs.md)

### `set_metadata_lyric_tokens`

Occurrences: 2

Context: ...Set lyric tokens         metadata, indices = self.set_metadata_lyric_tokens(metadata)         if get_indices:             ret...

[View in documentation](modeling_jukebox.py_docs.md)

### `set_record_attn`

Occurrences: 3

Context: ...))          self.saved_attn_weights = []      def set_record_attn(self, record_attn):         """         Makes for...

[View in documentation](modeling_jukebox.py_docs.md)

### `set_seed`

Occurrences: 6

Context: ...       >>> from transformers import JukeboxVQVAE, set_seed         >>> import torch          >>> model = Juk...

[View in documentation](modeling_jukebox.py_docs.md)

### `set_shared_params`

Occurrences: 2

Context: ...f.vqvae = JukeboxVQVAE(vqvae_config)         self.set_shared_params(config)         self.priors = nn.ModuleList(     ...

[View in documentation](modeling_jukebox.py_docs.md)

### `share_embed_tokens_fc_proj_out`

Occurrences: 3

Context: ...d_cond_after_transformer = False             self.share_embed_tokens_fc_proj_out = False         else:             self.add_cond_a...

[View in documentation](modeling_jukebox.py_docs.md)

### `size_out`

Occurrences: 2

Context: ...s)      def forward(self, hidden_states):         size_out = (*hidden_states.size()[:-1], self.output_width)...

[View in documentation](modeling_jukebox.py_docs.md)

### `sorted_indices`

Occurrences: 3

Context: ...value      if top_p > 0.0:         sorted_logits, sorted_indices = torch.sort(logits, descending=True, dim=-1)    ...

[View in documentation](modeling_jukebox.py_docs.md)

### `sorted_indices_to_remove`

Occurrences: 6

Context: ...umulative probability above the threshold         sorted_indices_to_remove = cumulative_probs > top_p         # Shift the in...

[View in documentation](modeling_jukebox.py_docs.md)

### `sorted_logits`

Occurrences: 2

Context: ...move] = filter_value      if top_p > 0.0:         sorted_logits, sorted_indices = torch.sort(logits, descending=T...

[View in documentation](modeling_jukebox.py_docs.md)

### `split_batch`

Occurrences: 4

Context: ...udio, start_level, end_level, bs_chunks)      def split_batch(self, obj, n_samples, split_size):         n_pass...

[View in documentation](modeling_jukebox.py_docs.md)

### `split_chunks`

Occurrences: 2

Context: ...         else:             return tokens      def split_chunks(self, length, chunk_size):         n_passes = (le...

[View in documentation](modeling_jukebox.py_docs.md)

### `split_heads`

Occurrences: 4

Context: ...en_states.view(*new_hidden_states_shape)      def split_heads(self, hidden_states, is_key=False):         new_h...

[View in documentation](modeling_jukebox.py_docs.md)

### `split_size`

Occurrences: 5

Context: ...hunks)      def split_batch(self, obj, n_samples, split_size):         n_passes = (n_samples + split_size - 1)...

[View in documentation](modeling_jukebox.py_docs.md)

### `start_emb`

Occurrences: 2

Context: ...lamp(0)) * mask).sum(dim=1, keepdim=True)         start_emb = genre_emb + artist_emb          # Pos embedding...

[View in documentation](modeling_jukebox.py_docs.md)

### `start_level`

Occurrences: 34

Context: ... music_tokens      def decode(self, music_tokens, start_level=0, end_level=None):         if end_level is None:...

[View in documentation](modeling_jukebox.py_docs.md)

### `start_token`

Occurrences: 5

Context: ...   if not metadata_conditioning:             self.start_token = nn.Parameter(torch.empty((1, config.hidden_size...

[View in documentation](modeling_jukebox.py_docs.md)

### `straight`

Occurrences: 1

Context: ...coder weights can't                 # change from straight-through estimator                 quantised_state...

[View in documentation](modeling_jukebox.py_docs.md)

### `stride_t`

Occurrences: 12

Context: ...lf, config, embed_dim, hidden_dim, depth, down_t, stride_t):         super().__init__()         blocks = [] ...

[View in documentation](modeling_jukebox.py_docs.md)

### `strides_t`

Occurrences: 9

Context: ...it__(self, config, width, depth, levels, downs_t, strides_t):         super().__init__()         self.levels ...

[View in documentation](modeling_jukebox.py_docs.md)

### `summary_attn`

Occurrences: 3

Context: ...attn": (self.prev_block_attn, None),             "summary_attn": (self.summary_attn, "summary"),             "su...

[View in documentation](modeling_jukebox.py_docs.md)

### `summary_spread_attn`

Occurrences: 3

Context: ...tn": (self.summary_attn, "summary"),             "summary_spread_attn": (self.summary_spread_attn, "summary"),         ...

[View in documentation](modeling_jukebox.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...keboxConfig     base_model_prefix = "jukebox"     supports_gradient_checkpointing = False      @torch.no_grad()     def _init_weigh...

[View in documentation](modeling_jukebox.py_docs.md)

### `target_lyrics`

Occurrences: 2

Context: ...et_encoder_loss(self, last_encoder_hidden_states, target_lyrics):         """         Computes the loss for the l...

[View in documentation](modeling_jukebox.py_docs.md)

### `timing_dims`

Occurrences: 7

Context: ...)          embed_dim = config.hidden_size         timing_dims = config.timing_dims         sampling_rate = conf...

[View in documentation](modeling_jukebox.py_docs.md)

### `token_chunks`

Occurrences: 2

Context: ... to process at the same time.         """         token_chunks = [torch.chunk(token, bs_chunks, dim=0) for token...

[View in documentation](modeling_jukebox.py_docs.md)

### `token_hidden_states`

Occurrences: 2

Context: ...oder_len].reshape(-1, self.embed_dim)             token_hidden_states = hidden_states[:, self.encoder_len :].reshape(-1...

[View in documentation](modeling_jukebox.py_docs.md)

### `token_list`

Occurrences: 1

Context: ...okens)         # here since metadata has the full token_list, we just need to selected the ones that are relev...

[View in documentation](modeling_jukebox.py_docs.md)

### `tokens_bs`

Occurrences: 2

Context: ...ample_length, get_indices=True, offset=0)         tokens_bs = torch.chunk(tokens, batch_size, dim=0)         ...

[View in documentation](modeling_jukebox.py_docs.md)

### `tokens_i`

Occurrences: 4

Context: ...atch_size, dim=0)         w_hops = []         for tokens_i, metadata_i in zip(tokens_bs, metadata_bs):      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `tokens_list`

Occurrences: 3

Context: ...if self.nb_relevant_lyric_tokens > 0:             tokens_list = torch.zeros(                 (labels.shape[0], ...

[View in documentation](modeling_jukebox.py_docs.md)

### `tokens_to_sample`

Occurrences: 5

Context: ...   # Sample a partial window of length<n_ctx with tokens_to_sample new tokens on level=level     def sample_partial_...

[View in documentation](modeling_jukebox.py_docs.md)

### `top_k`

Occurrences: 23

Context: ....get_logger(__name__)   def filter_logits(logits, top_k=0, top_p=0.0, filter_value=-float("Inf")):     ""...

[View in documentation](modeling_jukebox.py_docs.md)

### `top_p`

Occurrences: 22

Context: ...er(__name__)   def filter_logits(logits, top_k=0, top_p=0.0, filter_value=-float("Inf")):     """     Fil...

[View in documentation](modeling_jukebox.py_docs.md)

### `top_prior`

Occurrences: 4

Context: ...gnment between the lyrics and the audio using the top_prior             sample_tokens (`int`, *optional*):   ...

[View in documentation](modeling_jukebox.py_docs.md)

### `top_raw_to_tokens`

Occurrences: 3

Context: ...ide, down in zip(strides_t, downs_t)]             top_raw_to_tokens = np.prod(downsamples)             config.sample_...

[View in documentation](modeling_jukebox.py_docs.md)

### `torch`

Occurrences: 168

Context: ...typing import Optional  import numpy as np import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_jukebox.py_docs.md)

### `torch.nn`

Occurrences: 14

Context: ... Optional  import numpy as np import torch import torch.nn.functional as F from torch import nn from torch.n...

[View in documentation](modeling_jukebox.py_docs.md)

### `torch.nn.functional`

Occurrences: 10

Context: ... Optional  import numpy as np import torch import torch.nn.functional as F from torch import nn from torch.nn import La...

[View in documentation](modeling_jukebox.py_docs.md)

### `total_length`

Occurrences: 40

Context: ...ant_lyric_tokens(full_tokens, max_n_lyric_tokens, total_length, offset, duration):     """     Extract only the ...

[View in documentation](modeling_jukebox.py_docs.md)

### `total_length_emb`

Occurrences: 2

Context: ... relative_pos_range = (0.0, 1.0)             self.total_length_emb = JukeboxRangeEmbedding(1, timing_dims, total_len...

[View in documentation](modeling_jukebox.py_docs.md)

### `total_length_range`

Occurrences: 2

Context: ...         if self.include_time_signal:             total_length_range = (config.min_duration * sampling_rate, config.ma...

[View in documentation](modeling_jukebox.py_docs.md)

### `total_loss_dims`

Occurrences: 3

Context: ..._prediction_loss_dims = config.n_ctx         self.total_loss_dims = self.nb_relevant_lyric_tokens + self.next_token...

[View in documentation](modeling_jukebox.py_docs.md)

### `total_token_to_sample`

Occurrences: 2

Context: ...labels and sampling_kwargs for level              total_token_to_sample = total_length // self.priors[level].raw_to_token...

[View in documentation](modeling_jukebox.py_docs.md)

### `tqdm`

Occurrences: 6

Context: ...docstrings, logging from ....utils.logging import tqdm from .configuration_jukebox import ATTENTION_PATT...

[View in documentation](modeling_jukebox.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...      Example:         ```python         >>> from transformers import JukeboxVQVAE, set_seed         >>> import ...

[View in documentation](modeling_jukebox.py_docs.md)

### `transpose_block_attn`

Occurrences: 4

Context: ...(self.block_attn, "autoregressive"),             "transpose_block_attn": (self.transpose_block_attn, "autoregressive"), ...

[View in documentation](modeling_jukebox.py_docs.md)

### `type_as`

Occurrences: 6

Context: ...idden_states = torch.addmm(             self.bias.type_as(hidden_states),             hidden_states.view(-1...

[View in documentation](modeling_jukebox.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rch Jukebox model."""  import math import os from typing import Optional  import numpy as np import torch ...

[View in documentation](modeling_jukebox.py_docs.md)

### `update_codebook`

Occurrences: 6

Context: ...rete_codes, device=self.codebook.device)      def update_codebook(self, hidden_states, latent_states):         mu, ...

[View in documentation](modeling_jukebox.py_docs.md)

### `update_metrics`

Occurrences: 3

Context: ...mbeddings         if update_codebook:             update_metrics = self.update_codebook(hidden_states, music_token...

[View in documentation](modeling_jukebox.py_docs.md)

### `upsample`

Occurrences: 3

Context: ...ling techniques are supported : `primed_sample`, `upsample`,     `continue_sample` and `ancestral_sample`. I...

[View in documentation](modeling_jukebox.py_docs.md)

### `upsample_block`

Occurrences: 2

Context: ...                 )                 )         self.upsample_block = nn.ModuleList(blocks)      def forward(self, hi...

[View in documentation](modeling_jukebox.py_docs.md)

### `used_curr`

Occurrences: 3

Context: ...ob + 1e-8))  # entropy ie how diverse             used_curr = (_codebook_elem >= self.threshold).sum()       ...

[View in documentation](modeling_jukebox.py_docs.md)

### `value_len`

Occurrences: 5

Context: ...alue.shape  # For sample, query_len= 1, key_len = value_len = sample_t         if sample:             return ...

[View in documentation](modeling_jukebox.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...se      def _attn(self, query_states, key_states, value_states, sample):         scale = self.scale         if s...

[View in documentation](modeling_jukebox.py_docs.md)

### `vqvae_config`

Occurrences: 3

Context: ...config):         super().__init__(config)         vqvae_config = config.vqvae_config         self.vqvae = Jukebo...

[View in documentation](modeling_jukebox.py_docs.md)

### `vqvae_decoder`

Occurrences: 5

Context: ...e module to avoid getting the parameters.         vqvae_decoder (`Callable`, *optional*):             Decoding me...

[View in documentation](modeling_jukebox.py_docs.md)

### `vqvae_encoder`

Occurrences: 5

Context: ...o 3):             Total number of priors.         vqvae_encoder (`Callable`, *optional*):             Encoding me...

[View in documentation](modeling_jukebox.py_docs.md)

### `w_hop`

Occurrences: 3

Context: ...ata_i in zip(tokens_bs, metadata_bs):             w_hop = prior.forward_tokens(tokens_i[:, start:end], []...

[View in documentation](modeling_jukebox.py_docs.md)

### `w_hops`

Occurrences: 4

Context: ... torch.chunk(metadata, batch_size, dim=0)         w_hops = []         for tokens_i, metadata_i in zip(toke...

[View in documentation](modeling_jukebox.py_docs.md)

### `with`

Occurrences: 36

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_jukebox.py_docs.md)

### `x_cond`

Occurrences: 1

Context: ....add_cond_after_transformer:  # Piped doesn't add x_cond             hidden_states = hidden_states + audio...

[View in documentation](modeling_jukebox.py_docs.md)

### `x_prime`

Occurrences: 13

Context: ... start + current_chunk_size):                     x_prime, cond_prime = self.get_emb(                      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `x_primes`

Occurrences: 3

Context: ...hunks(len(sampled_audio), chunk_size)             x_primes = []             start = 0             token = No...

[View in documentation](modeling_jukebox.py_docs.md)

### `x_shape`

Occurrences: 2

Context: ...tprocess(self, latent_states, dequantised_states, x_shape):         batch_size, time = x_shape         dequ...

[View in documentation](modeling_jukebox.py_docs.md)

### `zero_out`

Occurrences: 4

Context: ...odule, JukeboxConv1D):             if self.config.zero_out:                 init.zeros_(module.weight)      ...

[View in documentation](modeling_jukebox.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...ices_to_remove]         indices_to_remove = torch.zeros_like(logits, dtype=torch.bool).scatter_(             d...

[View in documentation](modeling_jukebox.py_docs.md)

