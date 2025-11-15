# Keywords: modeling_git.py

**File**: `src/transformers/models/git/modeling_git.py`
**Keywords extracted**: 305

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_git.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...LMOutputWithPast, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import app...

[View in documentation](modeling_git.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModel         >>> import requests         >>> from PIL ...

[View in documentation](modeling_git.py_docs.md)

### `AutoProcessor`

Occurrences: 10

Context: ...ort requests         >>> from transformers import AutoProcessor, GitVisionModel          >>> processor = AutoProc...

[View in documentation](modeling_git.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutput...

[View in documentation](modeling_git.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPooling,     CausalLMOutp...

[View in documentation](modeling_git.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ...BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPooling,     CausalLMOutputWithPast, ) from ...modeling_u...

[View in documentation](modeling_git.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class GitIntermediate(nn.Module):     def __init_...

[View in documentation](modeling_git.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput class GitOutput(nn.Module):     def __init__(self...

[View in documentation](modeling_git.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput class GitSelfOutput(nn.Module):     def __init__(...

[View in documentation](modeling_git.py_docs.md)

### `CLIP`

Occurrences: 6

Context: ...els.clip.modeling_clip.CLIPVisionModelOutput with CLIP->Git class GitVisionModelOutput(ModelOutput):    ...

[View in documentation](modeling_git.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_git.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_git.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_git.py_docs.md)

### `FloatTensor`

Occurrences: 17

Context: ...t(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* r...

[View in documentation](modeling_git.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_git.py_docs.md)

### `GitAttention`

Occurrences: 2

Context: ...SSES = {     "eager": GitSelfAttention, }   class GitAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_git.py_docs.md)

### `GitConfig`

Occurrences: 3

Context: ...,     torch_int, ) from .configuration_git import GitConfig, GitVisionConfig   logger = logging.get_logger(__...

[View in documentation](modeling_git.py_docs.md)

### `GitEmbeddings`

Occurrences: 2

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class GitEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_git.py_docs.md)

### `GitEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class GitEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_git.py_docs.md)

### `GitForCausalLM`

Occurrences: 2

Context: ...autoregressive language modeling.     """ ) class GitForCausalLM(GitPreTrainedModel, GenerationMixin):     _tied_w...

[View in documentation](modeling_git.py_docs.md)

### `GitIntermediate`

Occurrences: 2

Context: ....models.bert.modeling_bert.BertIntermediate class GitIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_git.py_docs.md)

### `GitLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class GitLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_git.py_docs.md)

### `GitModel`

Occurrences: 4

Context: ... attention mask is (precomputed for all layers in GitModel forward() function)             attention_scores ...

[View in documentation](modeling_git.py_docs.md)

### `GitOutput`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertOutput class GitOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_git.py_docs.md)

### `GitPreTrainedModel`

Occurrences: 5

Context: ...elf_attentions,         )   @auto_docstring class GitPreTrainedModel(PreTrainedModel):     config: GitConfig     base_...

[View in documentation](modeling_git.py_docs.md)

### `GitProjection`

Occurrences: 2

Context: ...       return_dict=return_dict,         )   class GitProjection(nn.Module):     def __init__(self, config: GitCon...

[View in documentation](modeling_git.py_docs.md)

### `GitSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class GitSelfAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_git.py_docs.md)

### `GitSelfOutput`

Occurrences: 2

Context: ...rs.models.bert.modeling_bert.BertSelfOutput class GitSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_git.py_docs.md)

### `GitVision`

Occurrences: 2

Context: ...odeling_altclip.AltCLIPEncoderLayer with AltCLIP->GitVision class GitVisionEncoderLayer(GradientCheckpointing...

[View in documentation](modeling_git.py_docs.md)

### `GitVisionAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class GitVisionAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_git.py_docs.md)

### `GitVisionConfig`

Occurrences: 8

Context: ..._int, ) from .configuration_git import GitConfig, GitVisionConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_git.py_docs.md)

### `GitVisionEmbeddings`

Occurrences: 3

Context: ...lize the weights"""         if isinstance(module, GitVisionEmbeddings):             init.normal_(module.class_embedding...

[View in documentation](modeling_git.py_docs.md)

### `GitVisionEncoder`

Occurrences: 3

Context: ...Encoder with AltCLIP->GitVision, CLIPConfig class GitVisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_git.py_docs.md)

### `GitVisionEncoderLayer`

Occurrences: 3

Context: ...AltCLIPEncoderLayer with AltCLIP->GitVision class GitVisionEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_git.py_docs.md)

### `GitVisionMLP`

Occurrences: 2

Context: ...f.position_ids)         return embeddings   class GitVisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_git.py_docs.md)

### `GitVisionModel`

Occurrences: 5

Context: ...ut any head or projection on top.     """ ) class GitVisionModel(GitPreTrainedModel):     config: GitVisionConfig ...

[View in documentation](modeling_git.py_docs.md)

### `GitVisionModelOutput`

Occurrences: 1

Context: ...g_clip.CLIPVisionModelOutput with CLIP->Git class GitVisionModelOutput(ModelOutput):     r"""     image_embeds (`torch.F...

[View in documentation](modeling_git.py_docs.md)

### `GitVisionTransformer`

Occurrences: 2

Context: ...ates, attentions=all_attentions         )   class GitVisionTransformer(nn.Module):     # Copied from transformers.models...

[View in documentation](modeling_git.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_git.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 Microsoft Research and The HuggingFace Inc. team. # All rights reserved. # # Licensed un...

[View in documentation](modeling_git.py_docs.md)

### `Image`

Occurrences: 10

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_git.py_docs.md)

### `InputContainer`

Occurrences: 1

Context: ...       ...         container (`av.container.input.InputContainer`): PyAV container.         ...         indices (`...

[View in documentation](modeling_git.py_docs.md)

### `LayerNorm`

Occurrences: 15

Context: ...ion_embeddings, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_git.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_git.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...ly_chunking_to_forward from ...utils import (     ModelOutput,     auto_docstring,     can_return_tuple,     lo...

[View in documentation](modeling_git.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...     self.config = config         self.layer = nn.ModuleList([GitLayer(config, i) for i in range(config.num_hi...

[View in documentation](modeling_git.py_docs.md)

### `Optional`

Occurrences: 68

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_git.py_docs.md)

### `ParameterList`

Occurrences: 1

Context: ...one:             self.img_temporal_embedding = nn.ParameterList(                 nn.Parameter(torch.zeros(1, 1, c...

[View in documentation](modeling_git.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_git.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch GIT model."""  import math from collections.abc i...

[View in documentation](modeling_git.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_git.py_docs.md)

### `__init__`

Occurrences: 38

Context: ...gs from word and position embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_git.py_docs.md)

### `_generate_future_mask`

Occurrences: 2

Context: ... self.embeddings.word_embeddings = value      def _generate_future_mask(self, size: int, dtype: torch.dtype, device: torc...

[View in documentation](modeling_git.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_git.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...tionMixin from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_git.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_git.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...         >>> input_ids = processor(text=question, add_special_tokens=False).input_ids         >>> input_ids = [process...

[View in documentation](modeling_git.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_git.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          hidd...

[View in documentation](modeling_git.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_git.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...alues = DynamicCache(config=self.config)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_git.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         for i...

[View in documentation](modeling_git.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...ONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_git.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...self.head_dim**-0.5         self.dropout = config.attention_dropout         self.is_causal = False          self.k_pr...

[View in documentation](modeling_git.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_git.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...usal = causal_attention_mask is not None          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_git.py_docs.md)

### `attention_mask`

Occurrences: 39

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_git.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...          pixel_values_present,         )         attention_output = self.output(attn_output, hidden_states)        ...

[View in documentation](modeling_git.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_git.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         hidden_s...

[View in documentation](modeling_git.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_git.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         attn_output, self_attn_weights = self.self(             hidde...

[View in documentation](modeling_git.py_docs.md)

### `attn_weights`

Occurrences: 14

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_git.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...rward from ...utils import (     ModelOutput,     auto_docstring,     can_return_tuple,     logging,     torch_int...

[View in documentation](modeling_git.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: GitConfig     base_model_prefix = "git"     input_modalities = ["image", "text"] ...

[View in documentation](modeling_git.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...gth=50)         >>> generated_caption = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modeling_git.py_docs.md)

### `batch_size`

Occurrences: 19

Context: ...     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is i...

[View in documentation](modeling_git.py_docs.md)

### `bottom_left`

Occurrences: 2

Context: ...evice,             dtype=dtype,         )         bottom_left = torch.zeros(             (num_tgt, num_memory),...

[View in documentation](modeling_git.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_git.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...import (     ModelOutput,     auto_docstring,     can_return_tuple,     logging,     torch_int, ) from .configuratio...

[View in documentation](modeling_git.py_docs.md)

### `causal_attention_mask`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         causal_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_git.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_git.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...isionEmbeddings):             init.normal_(module.class_embedding, mean=0.0, std=self.config.initializer_range)    ...

[View in documentation](modeling_git.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](modeling_git.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...lf.position_embedding(self.position_ids)          class_pos_embed = position_embedding[:, :1]         patch_pos_emb...

[View in documentation](modeling_git.py_docs.md)

### `clip_len`

Occurrences: 5

Context: ...n frames])           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''...

[View in documentation](modeling_git.py_docs.md)

### `cls_token_id`

Occurrences: 1

Context: ..._ids         >>> input_ids = [processor.tokenizer.cls_token_id] + input_ids         >>> input_ids = torch.tensor...

[View in documentation](modeling_git.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...cense. """PyTorch GIT model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_git.py_docs.md)

### `combined_attention_mask`

Occurrences: 3

Context: ...(batch_size, 1, tgt_seq_len, src_seq_len)         combined_attention_mask = self.create_attention_mask(             tgt=emb...

[View in documentation](modeling_git.py_docs.md)

### `configuration_git`

Occurrences: 1

Context: ...return_tuple,     logging,     torch_int, ) from .configuration_git import GitConfig, GitVisionConfig   logger = logg...

[View in documentation](modeling_git.py_docs.md)

### `context_layer`

Occurrences: 7

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_git.py_docs.md)

### `converted_len`

Occurrences: 3

Context: ...frame indices         ...     '''         ...     converted_len = int(clip_len * frame_sample_rate)         ...  ...

[View in documentation](modeling_git.py_docs.md)

### `create_attention_mask`

Occurrences: 2

Context: ...== 1, float("-inf"))         return mask      def create_attention_mask(self, tgt, memory, tgt_mask, past_key_values_leng...

[View in documentation](modeling_git.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for vision model's outputs tha...

[View in documentation](modeling_git.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_git.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_git.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...enerating from `inputs_embeds` atm          # cut decoder_input_ids if past_key_values is used         if past_key_va...

[View in documentation](modeling_git.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...d from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_git.py_docs.md)

### `eating_spaghetti`

Occurrences: 1

Context: ...   ...     repo_id="nielsr/video-demo", filename="eating_spaghetti.mp4", repo_type="dataset"         ... )         >...

[View in documentation](modeling_git.py_docs.md)

### `embed_dim`

Occurrences: 27

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_git.py_docs.md)

### `embedding_output`

Occurrences: 12

Context: ... self.visual_projection(visual_features)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_git.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_git.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...y large negative values.                 `(config.encoder_attention_heads,)`.             output_attentions (`bool`, *optio...

[View in documentation](modeling_git.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...   hidden_states = inputs_embeds         for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_git.py_docs.md)

### `encoder_outputs`

Occurrences: 11

Context: ...tates = self.pre_layrnorm(hidden_states)          encoder_outputs = self.encoder(             inputs_embeds=hidden_...

[View in documentation](modeling_git.py_docs.md)

### `encoder_states`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_git.py_docs.md)

### `end_idx`

Occurrences: 4

Context: ...int(clip_len * frame_sample_rate)         ...     end_idx = np.random.randint(converted_len, seg_len)      ...

[View in documentation](modeling_git.py_docs.md)

### `end_index`

Occurrences: 2

Context: ... ...     start_index = indices[0]         ...     end_index = indices[-1]         ...     for i, frame in enu...

[View in documentation](modeling_git.py_docs.md)

### `expanded_attn_mask`

Occurrences: 4

Context: ...-> [bsz, 1, tgt_seq_len, src_seq_len]             expanded_attn_mask = _prepare_4d_attention_mask(                 att...

[View in documentation](modeling_git.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_git.py_docs.md)

### `file_path`

Occurrences: 4

Context: ...rained("microsoft/git-base-textvqa")          >>> file_path = hf_hub_download(repo_id="nielsr/textvqa-sample"...

[View in documentation](modeling_git.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ... = torch.full((memory.shape[0], memory.shape[1]), fill_value=False, device=device)         # if it is False, i...

[View in documentation](modeling_git.py_docs.md)

### `forward`

Occurrences: 21

Context: ...and((1, -1)), persistent=False         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_git.py_docs.md)

### `frame_idx`

Occurrences: 3

Context: ...         visual_features = []                 for frame_idx in range(pixel_values.shape[1]):                 ...

[View in documentation](modeling_git.py_docs.md)

### `frame_sample_rate`

Occurrences: 4

Context: ...           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''         ...     Sa...

[View in documentation](modeling_git.py_docs.md)

### `from`

Occurrences: 45

Context: ...he License. """PyTorch GIT model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_git.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...isionModel          >>> processor = AutoProcessor.from_pretrained("microsoft/git-base")         >>> model = GitVisi...

[View in documentation](modeling_git.py_docs.md)

### `full_attention_mask`

Occurrences: 10

Context: ...((top_right, tgt_mask.to(dtype)), dim=0)          full_attention_mask = torch.cat((left, right), dim=1)[None, :]       ...

[View in documentation](modeling_git.py_docs.md)

### `generated_caption`

Occurrences: 2

Context: ...l_values=pixel_values, max_length=50)         >>> generated_caption = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_git.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...e, return_tensors="pt").pixel_values          >>> generated_ids = model.generate(pixel_values=pixel_values, max_l...

[View in documentation](modeling_git.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.vision_mo...

[View in documentation](modeling_git.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort GitConfig, GitVisionConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_git.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.output      def set_ou...

[View in documentation](modeling_git.py_docs.md)

### `get_seq_length`

Occurrences: 3

Context: ...values_length = (                 past_key_values.get_seq_length()                 if not isinstance(past_key_valu...

[View in documentation](modeling_git.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_git.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_git.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...rCausalLM         >>> from huggingface_hub import hf_hub_download         >>> from PIL import Image          >>> pr...

[View in documentation](modeling_git.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_git.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_git.py_docs.md)

### `hidden_size`

Occurrences: 27

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_git.py_docs.md)

### `hidden_states`

Occurrences: 94

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_git.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...oProcessor, AutoModelForCausalLM         >>> from huggingface_hub import hf_hub_download         >>> from PIL impor...

[View in documentation](modeling_git.py_docs.md)

### `image_embeds`

Occurrences: 2

Context: ...s GitVisionModelOutput(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_git.py_docs.md)

### `image_encoder`

Occurrences: 3

Context: ...f.embeddings = GitEmbeddings(config)         self.image_encoder = GitVisionModel(config.vision_config)         se...

[View in documentation](modeling_git.py_docs.md)

### `image_patch_tokens`

Occurrences: 4

Context: ...ion_heads * self.attention_head_size         self.image_patch_tokens = int((config.vision_config.image_size / config.v...

[View in documentation](modeling_git.py_docs.md)

### `image_size`

Occurrences: 8

Context: ...lf.image_patch_tokens = int((config.vision_config.image_size / config.vision_config.patch_size) ** 2 + 1)     ...

[View in documentation](modeling_git.py_docs.md)

### `img_temporal_embedding`

Occurrences: 2

Context: ...mage_with_embedding is not None:             self.img_temporal_embedding = nn.ParameterList(                 nn.Parameter(...

[View in documentation](modeling_git.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_git.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_git.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...module.class_embedding, mean=0.0, std=self.config.initializer_range)             init.normal_(module.patch_embedding....

[View in documentation](modeling_git.py_docs.md)

### `input_ids`

Occurrences: 35

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_git.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...nfig: GitConfig     base_model_prefix = "git"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_git.py_docs.md)

### `input_shape`

Occurrences: 11

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_git.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_git.py_docs.md)

### `inputs_embeds`

Occurrences: 20

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_git.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_git.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_git.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_git.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 19

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_git.py_docs.md)

### `is_causal`

Occurrences: 5

Context: ...f.dropout = config.attention_dropout         self.is_causal = False          self.k_proj = nn.Linear(self.emb...

[View in documentation](modeling_git.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_git.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...pout         self.is_causal = False          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_git.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_git.py_docs.md)

### `key_layer`

Occurrences: 5

Context: ...tch_tokens if pixel_values_present else 0         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_git.py_docs.md)

### `key_layer_past`

Occurrences: 2

Context: ...means we discard the image component.             key_layer_past, value_layer_past = past_key_values.update(      ...

[View in documentation](modeling_git.py_docs.md)

### `last_hidden_state`

Occurrences: 16

Context: ...ge_embeds: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_git.py_docs.md)

### `layer_idx`

Occurrences: 13

Context: ...ention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_git.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... () if output_attentions else None         for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_git.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_git.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ..._present=pixel_values_present,         )          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_git.py_docs.md)

### `layer_outputs`

Occurrences: 6

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_git.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...      return_dict: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_git.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...abels[:, 1:].contiguous()             loss = self.loss_function(                 shifted_logits.view(-1, self.con...

[View in documentation](modeling_git.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...PreTrainedModel):     config: GitVisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_git.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ce, dtype=dtype), diagonal=1)         mask = mask.masked_fill(mask == 1, float("-inf"))         return mask    ...

[View in documentation](modeling_git.py_docs.md)

### `math`

Occurrences: 2

Context: ...der the License. """PyTorch GIT model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_git.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...d_ids = model.generate(pixel_values=pixel_values, max_length=50)         >>> generated_caption = processor.bat...

[View in documentation](modeling_git.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_git.py_docs.md)

### `memory_key_padding_mask`

Occurrences: 7

Context: ...f, tgt, memory, tgt_mask, past_key_values_length, memory_key_padding_mask=None):         num_tgt = tgt.shape[1]         num...

[View in documentation](modeling_git.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...n_mask = input_ids.new_ones(input_shape)          model_inputs = {             "input_ids": input_ids,          ...

[View in documentation](modeling_git.py_docs.md)

### `modeling_altclip`

Occurrences: 3

Context: ...ights   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->GitVision class...

[View in documentation](modeling_git.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_git.py_docs.md)

### `modeling_bert`

Occurrences: 3

Context: ...on_probs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class GitSelfOutput(nn.Module):   ...

[View in documentation](modeling_git.py_docs.md)

### `modeling_clip`

Occurrences: 3

Context: ...     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPVisionModelOutput with CLIP->Git class GitVis...

[View in documentation](modeling_git.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_git.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_git.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...states   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_git.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ithPooling,     CausalLMOutputWithPast, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_git.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_git.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ... self.output      def set_output_embeddings(self, new_embeddings):         self.output = new_embeddings      @auto...

[View in documentation](modeling_git.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_git.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...k is None:             attention_mask = input_ids.new_ones(input_shape)          model_inputs = {           ...

[View in documentation](modeling_git.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_git.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_git.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_git.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_git.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...e we assume pixel_values is of shape (batch_size, num_frames, num_channels, height, width)                 vis...

[View in documentation](modeling_git.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_git.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ...leList([GitLayer(config, i) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_git.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ...rediction scores and input ids by one             num_image_tokens = self.git.encoder.layer[0].attention.self.image_...

[View in documentation](modeling_git.py_docs.md)

### `num_image_with_embedding`

Occurrences: 5

Context: ...on_config.patch_size) ** 2 + 1)         if config.num_image_with_embedding is not None:             self.image_patch_tokens ...

[View in documentation](modeling_git.py_docs.md)

### `num_memory`

Occurrences: 9

Context: ...ask=None):         num_tgt = tgt.shape[1]         num_memory = memory.shape[1]         device = tgt.device    ...

[View in documentation](modeling_git.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...,             bias=False,         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_git.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.position_embe...

[View in documentation](modeling_git.py_docs.md)

### `num_tgt`

Occurrences: 5

Context: ...es_length, memory_key_padding_mask=None):         num_tgt = tgt.shape[1]         num_memory = memory.shape[...

[View in documentation](modeling_git.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...``python         >>> import av         >>> import numpy as np         >>> from PIL import Image         >...

[View in documentation](modeling_git.py_docs.md)

### `origin_left`

Occurrences: 2

Context: ...ention_mask = full_attention_mask.clone()         origin_left = full_attention_mask[:, :, :num_memory]         ...

[View in documentation](modeling_git.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_git.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_git.py_docs.md)

### `output_attentions`

Occurrences: 47

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         pixel_values_pre...

[View in documentation](modeling_git.py_docs.md)

### `output_dim`

Occurrences: 1

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized w...

[View in documentation](modeling_git.py_docs.md)

### `output_hidden_states`

Occurrences: 33

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         pixel_values_pre...

[View in documentation](modeling_git.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_git.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_git.py_docs.md)

### `past_key_values`

Occurrences: 35

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_git.py_docs.md)

### `past_key_values_length`

Occurrences: 17

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if input...

[View in documentation](modeling_git.py_docs.md)

### `past_length`

Occurrences: 3

Context: ...      if past_key_values is not None:             past_length = past_key_values.get_seq_length()              #...

[View in documentation](modeling_git.py_docs.md)

### `patch_embedding`

Occurrences: 5

Context: ...nitializer_range)             init.normal_(module.patch_embedding.weight, std=self.config.initializer_range)       ...

[View in documentation](modeling_git.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_git.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...ass_pos_embed = position_embedding[:, :1]         patch_pos_embed = position_embedding[:, 1:]          dim = embedd...

[View in documentation](modeling_git.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...g.vision_config.image_size / config.vision_config.patch_size) ** 2 + 1)         if config.num_image_with_embed...

[View in documentation](modeling_git.py_docs.md)

### `pixel_values`

Occurrences: 39

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding=Fals...

[View in documentation](modeling_git.py_docs.md)

### `pixel_values_present`

Occurrences: 10

Context: ...utput_attentions: Optional[bool] = False,         pixel_values_present: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_git.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ... obtained by applying the projection layer to the pooler_output.     """      image_embeds: Optional[torch.FloatT...

[View in documentation](modeling_git.py_docs.md)

### `position_embedding`

Occurrences: 9

Context: ...nitializer_range)             init.normal_(module.position_embedding.weight, std=self.config.initializer_range)       ...

[View in documentation](modeling_git.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_git.py_docs.md)

### `position_ids`

Occurrences: 16

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_git.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_git.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...f.encoder = GitVisionEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_git.py_docs.md)

### `pre_layrnorm`

Occurrences: 2

Context: ...ddings = GitVisionEmbeddings(config)         self.pre_layrnorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_git.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self, input_ids, past_key_values=None, a...

[View in documentation](modeling_git.py_docs.md)

### `projected_visual_features`

Occurrences: 9

Context: ...ey_values.get_seq_length()             )          projected_visual_features = None         if pixel_values is not None:      ...

[View in documentation](modeling_git.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_git.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_git.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_git.py_docs.md)

### `read_video_pyav`

Occurrences: 2

Context: ...         >>> np.random.seed(45)           >>> def read_video_pyav(container, indices):         ...     '''         ...

[View in documentation](modeling_git.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_git.py_docs.md)

### `remove_prefix_length`

Occurrences: 3

Context: ...input_ids.shape[1] > past_length:                 remove_prefix_length = past_length             else:                 #...

[View in documentation](modeling_git.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...extvqa")          >>> file_path = hf_hub_download(repo_id="nielsr/textvqa-sample", filename="bus.png", repo...

[View in documentation](modeling_git.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...o_id="nielsr/textvqa-sample", filename="bus.png", repo_type="dataset")         >>> image = Image.open(file_pa...

[View in documentation](modeling_git.py_docs.md)

### `requests`

Occurrences: 6

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_git.py_docs.md)

### `return_dict`

Occurrences: 34

Context: ...l_values_present: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple[torc...

[View in documentation](modeling_git.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...aw)          >>> inputs = processor(images=image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_git.py_docs.md)

### `sample_frame_indices`

Occurrences: 2

Context: ...rmat="rgb24") for x in frames])           >>> def sample_frame_indices(clip_len, frame_sample_rate, seg_len):         .....

[View in documentation](modeling_git.py_docs.md)

### `seg_len`

Occurrences: 4

Context: ...sample_frame_indices(clip_len, frame_sample_rate, seg_len):         ...     '''         ...     Sample a gi...

[View in documentation](modeling_git.py_docs.md)

### `self_attention_weights`

Occurrences: 2

Context: ...ple is at positions 1,2         attention_output, self_attention_weights = self.attention(             hidden_states,     ...

[View in documentation](modeling_git.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = GitVisionAttention(config)         self.layer_n...

[View in documentation](modeling_git.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...   ) -> tuple[torch.Tensor]:         attn_output, self_attn_weights = self.self(             hidden_states,          ...

[View in documentation](modeling_git.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modeling_git.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = GitAttention(config,...

[View in documentation](modeling_git.py_docs.md)

### `seq_length`

Occurrences: 10

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_git.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Optionally, inst...

[View in documentation](modeling_git.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...esent=pixel_values is not None,         )         sequence_output = encoder_outputs[0]          if not return_dict:...

[View in documentation](modeling_git.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_git.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...ddings(self):         return self.output      def set_output_embeddings(self, new_embeddings):         self.output = new_...

[View in documentation](modeling_git.py_docs.md)

### `shifted_logits`

Occurrences: 2

Context: ...[0].attention.self.image_patch_tokens             shifted_logits = logits[:, num_image_tokens:-1, :].contiguous() ...

[View in documentation](modeling_git.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...d_caption = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         >>> print(generated_caption)    ...

[View in documentation](modeling_git.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_git.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_git.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_git.py_docs.md)

### `src_seq_len`

Occurrences: 2

Context: ...ention mask of shape (batch_size, 1, tgt_seq_len, src_seq_len)         combined_attention_mask = self.create_at...

[View in documentation](modeling_git.py_docs.md)

### `start_idx`

Occurrences: 3

Context: ...m.randint(converted_len, seg_len)         ...     start_idx = end_idx - converted_len         ...     indices...

[View in documentation](modeling_git.py_docs.md)

### `start_index`

Occurrences: 2

Context: ...        ...     container.seek(0)         ...     start_index = indices[0]         ...     end_index = indices[...

[View in documentation](modeling_git.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...git"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_git.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ..._size}*{self.image_size})."             )         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_git.py_docs.md)

### `tgt_len`

Occurrences: 2

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modeling_git.py_docs.md)

### `tgt_mask`

Occurrences: 10

Context: ...     def create_attention_mask(self, tgt, memory, tgt_mask, past_key_values_length, memory_key_padding_mask=...

[View in documentation](modeling_git.py_docs.md)

### `tgt_seq_len`

Occurrences: 2

Context: ...Create an attention mask of shape (batch_size, 1, tgt_seq_len, src_seq_len)         combined_attention_mask = s...

[View in documentation](modeling_git.py_docs.md)

### `to_ndarray`

Occurrences: 1

Context: ....append(frame)         ...     return np.stack([x.to_ndarray(format="rgb24") for x in frames])           >>> d...

[View in documentation](modeling_git.py_docs.md)

### `top_left`

Occurrences: 2

Context: ...ce = tgt.device         dtype = tgt.dtype         top_left = torch.zeros((num_memory, num_memory), device=de...

[View in documentation](modeling_git.py_docs.md)

### `top_right`

Occurrences: 2

Context: ... num_memory), device=device, dtype=dtype)         top_right = torch.full(             (num_memory, num_tgt + ...

[View in documentation](modeling_git.py_docs.md)

### `torch`

Occurrences: 111

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_git.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ...docstring,     can_return_tuple,     logging,     torch_int, ) from .configuration_git import GitConfig, GitV...

[View in documentation](modeling_git.py_docs.md)

### `transformers`

Occurrences: 15

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPVisionModelOutput w...

[View in documentation](modeling_git.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoder`

Occurrences: 1

Context: ...weights,)          return outputs   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoder with AltCLIP->GitVision, CLIPConfig class GitVisi...

[View in documentation](modeling_git.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.altclip.modeling_altclip.AltCLIPEncoderLayer with AltCLIP->GitVision class GitVisionEncoderLay...

[View in documentation](modeling_git.py_docs.md)

### `transformers.models.altclip.modeling_altclip.AltCLIPVisionTransformer.__init__`

Occurrences: 1

Context: ...itVisionTransformer(nn.Module):     # Copied from transformers.models.altclip.modeling_altclip.AltCLIPVisionTransformer.__init__ with AltCLIPEncoder->GitVisionEncoder, AltCLIP->G...

[View in documentation](modeling_git.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...tention_output, self_attn_weights   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class GitIntermediate(nn.Module):     def __init_...

[View in documentation](modeling_git.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput class GitOutput(nn.Module):     def __init__(self...

[View in documentation](modeling_git.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class GitSelfOutput(nn.Module):     def __init__(...

[View in documentation](modeling_git.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionEmbeddings`

Occurrences: 1

Context: ...        init.ones_(module.weight)   # Copied from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings with CLIP->Git class GitVisionEmbeddings(nn.Modul...

[View in documentation](modeling_git.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionModel.__init__`

Occurrences: 1

Context: ...    input_modalities = "image"      # Copied from transformers.models.clip.modeling_clip.CLIPVisionModel.__init__ with CLIP->Git     def __init__(self, config: Git...

[View in documentation](modeling_git.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionModelOutput`

Occurrences: 1

Context: ...f the last hidden states.     """ ) # Copied from transformers.models.clip.modeling_clip.CLIPVisionModelOutput with CLIP->Git class GitVisionModelOutput(ModelOu...

[View in documentation](modeling_git.py_docs.md)

### `transformers.models.siglip.modeling_siglip.eager_attention_forward`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_git.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_git.py_docs.md)

### `use_cache`

Occurrences: 21

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_git.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_states = () if output_hidden_sta...

[View in documentation](modeling_git.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_git.py_docs.md)

### `value_layer`

Occurrences: 5

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_git.py_docs.md)

### `value_layer_past`

Occurrences: 2

Context: ... the image component.             key_layer_past, value_layer_past = past_key_values.update(                 key_lay...

[View in documentation](modeling_git.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...ize         self.image_patch_tokens = int((config.vision_config.image_size / config.vision_config.patch_size) ** ...

[View in documentation](modeling_git.py_docs.md)

### `vision_model`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.vision_model = GitVisionTransformer(config)         # Initiali...

[View in documentation](modeling_git.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_git.py_docs.md)

### `visual_features`

Occurrences: 6

Context: ...ize, num_channels, height, width)                 visual_features = self.image_encoder(                     pixel_v...

[View in documentation](modeling_git.py_docs.md)

### `visual_features_frame`

Occurrences: 3

Context: ...range(pixel_values.shape[1]):                     visual_features_frame = self.image_encoder(                         pix...

[View in documentation](modeling_git.py_docs.md)

### `visual_projection`

Occurrences: 4

Context: ...nit__()         self.config = config         self.visual_projection = nn.Sequential(             nn.Linear(config.vis...

[View in documentation](modeling_git.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_git.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_git.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_git.py_docs.md)

### `with_projection`

Occurrences: 1

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The image embeddings obtained by ...

[View in documentation](modeling_git.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word and position embeddings."""      def __init__(sel...

[View in documentation](modeling_git.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_git.py_docs.md)

### `zero_negative_infinity`

Occurrences: 3

Context: ... padding mask must be a boolean tensor.")         zero_negative_infinity = torch.zeros_like(memory_key_padding_mask, dtype...

[View in documentation](modeling_git.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ... tensor.")         zero_negative_infinity = torch.zeros_like(memory_key_padding_mask, dtype=tgt.dtype)        ...

[View in documentation](modeling_git.py_docs.md)

