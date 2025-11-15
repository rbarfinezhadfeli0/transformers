# Keywords: modeling_chinese_clip.py

**File**: `src/transformers/models/chinese_clip/modeling_chinese_clip.py`
**Keywords extracted**: 276

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...modeling...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...dCrossAttentions, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import app...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `AlignTextAttention`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextAttention with Align->ChineseCLIP class ChineseCLIPTextAtte...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `AlignTextEmbeddings`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextEmbeddings with Align->ChineseCLIP class ChineseCLIPTextEmbe...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `AlignTextEncoder`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextEncoder with Align->ChineseCLIP class ChineseCLIPTextEnco...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `AlignTextLayer`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextLayer with Align->ChineseCLIP class ChineseCLIPTextLaye...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `AlignTextSelfAttention`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextSelfAttention with Align->ChineseCLIP class ChineseCLIPTextSelf...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...import torch         >>> from transformers import AutoProcessor, ChineseCLIPModel         >>> from transformers.i...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoTokenizer, ChineseCLIPModel          >>> model = ChineseCLI...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     BaseModelOut...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 8

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 5

Context: ...eModelOutput,     BaseModelOutputWithPooling,     BaseModelOutputWithPoolingAndCrossAttentions, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->ChineseCLIPText class ChineseCLIPTextI...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->ChineseCLIPText class ChineseCLIPTextO...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler with Bert->ChineseCLIPText class ChineseCLIPTextP...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->ChineseCLIPText class ChineseCLIPTextS...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `CHINESE_CLIP`

Occurrences: 3

Context: ...ing(     custom_intro="""     The text model from CHINESE_CLIP without any head or projection on top.     """ ) ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `CLIPProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import CLIPProcessor, ChineseCLIPVisionModel          >>> model = Chin...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...inese-CLIP model."""  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPConfig`

Occurrences: 7

Context: ...torch_int from .configuration_chinese_clip import ChineseCLIPConfig, ChineseCLIPTextConfig, ChineseCLIPVisionConfig  ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPModel`

Occurrences: 9

Context: ... std=in_proj_std)         elif isinstance(module, ChineseCLIPModel):             init.normal_(                 modul...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPOutput`

Occurrences: 3

Context: ...ge_loss) / 2.0   @dataclass @auto_docstring class ChineseCLIPOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPPreTrainedModel`

Occurrences: 5

Context: ...     return pooled_output   @auto_docstring class ChineseCLIPPreTrainedModel(PreTrainedModel):     config: ChineseCLIPConfig  ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextAttention`

Occurrences: 2

Context: ....AlignTextAttention with Align->ChineseCLIP class ChineseCLIPTextAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextEmbeddings`

Occurrences: 4

Context: ...AlignTextEmbeddings with Align->ChineseCLIP class ChineseCLIPTextEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextEncoder`

Occurrences: 2

Context: ...gn.AlignTextEncoder with Align->ChineseCLIP class ChineseCLIPTextEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextIntermediate`

Occurrences: 2

Context: ...BertIntermediate with Bert->ChineseCLIPText class ChineseCLIPTextIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextLayer`

Occurrences: 2

Context: ...lign.AlignTextLayer with Align->ChineseCLIP class ChineseCLIPTextLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextModel`

Occurrences: 5

Context: ...rojection layer to the pooled output of         [`ChineseCLIPTextModel`].     image_embeds (`torch.FloatTensor` of shape...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextOutput`

Occurrences: 2

Context: ..._bert.BertOutput with Bert->ChineseCLIPText class ChineseCLIPTextOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextPooler`

Occurrences: 2

Context: ..._bert.BertPooler with Bert->ChineseCLIPText class ChineseCLIPTextPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextSelfAttention`

Occurrences: 2

Context: ...gnTextSelfAttention with Align->ChineseCLIP class ChineseCLIPTextSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPTextSelfOutput`

Occurrences: 2

Context: ...t.BertSelfOutput with Bert->ChineseCLIPText class ChineseCLIPTextSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPVisionAttention`

Occurrences: 4

Context: ... if we output them         return outputs   class ChineseCLIPVisionAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPVisionEmbeddings`

Occurrences: 4

Context: ...CLIPVisionEmbeddings with CLIP->ChineseCLIP class ChineseCLIPVisionEmbeddings(nn.Module):     def __init__(self, config: Chines...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPVisionEncoder`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class ChineseCLIPVisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPVisionLayer`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class ChineseCLIPVisionLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPVisionMLP`

Occurrences: 3

Context: ...g_clip.CLIPMLP with CLIP->ChineseCLIPVision class ChineseCLIPVisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPVisionModel`

Occurrences: 6

Context: ...rojection layer to the pooled output of         [`ChineseCLIPVisionModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ChineseCLIPVisionTransformer`

Occurrences: 3

Context: ...ates, attentions=all_attentions         )   class ChineseCLIPVisionTransformer(nn.Module):     def __init__(self, config: Chines...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `FloatTensor`

Occurrences: 27

Context: ...LIPOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `retu...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...utils import Cache from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The OFA-Sys Team Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `Image`

Occurrences: 2

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `LayerNorm`

Occurrences: 14

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...     self.config = config         self.layer = nn.ModuleList([ChineseCLIPTextLayer(config) for i in range(conf...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Chinese-CLIP model."""  from collections.abc impo...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...config, ChineseCLIPTextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...e or width != self.image_size):             raise ValueError(                 f"Input image size ({height}*{wi...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `__init__`

Occurrences: 36

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...tialized with both `is_decoder` argument and     `add_cross_attention` set to `True`; an `encoder_hidden_states` is the...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `add_pooling_layer`

Occurrences: 4

Context: ...PTextEmbeddings"]      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          hidd...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...on[tuple[torch.Tensor], BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...ONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...config.attention_probs_dropout_prob)         self.attention_dropout = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...ates).view(hidden_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `attention_mask`

Occurrences: 26

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...tentions,             **kwargs,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.attention_dropout = config.attentio...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `attn_output`

Occurrences: 15

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...king_to_forward from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwarg...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: ChineseCLIPConfig     base_model_prefix = "chinese_clip"     input_modalities = ["image",...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ....     text_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim`):         The text embeddings obtain...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...modeling_layers import Gradi...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `can_return_tuple`

Occurrences: 6

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs, logging, torch_...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `caption_loss`

Occurrences: 2

Context: ...ss(similarity: torch.Tensor) -> torch.Tensor:     caption_loss = contrastive_loss(similarity)     image_loss = c...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `chinese_clip`

Occurrences: 1

Context: ...onfig: ChineseCLIPConfig     base_model_prefix = "chinese_clip"     input_modalities = ["image", "text"]     sup...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `chinese_clip_loss`

Occurrences: 2

Context: ....arange(len(logits), device=logits.device))   def chinese_clip_loss(similarity: torch.Tensor) -> torch.Tensor:     ca...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `class_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.class_embedding = nn.Parameter(torch.randn(self.embed_dim))      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `class_embeds`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          class_embeds = self.class_embedding.expand(batch_size, 1, -1) ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `class_pos_embed`

Occurrences: 2

Context: ...lf.position_embedding(self.position_ids)          class_pos_embed = position_embedding[:, :1]         patch_pos_emb...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... License. """PyTorch Chinese-CLIP model."""  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `configuration_chinese_clip`

Occurrences: 1

Context: ...ut_non_signature_kwargs, logging, torch_int from .configuration_chinese_clip import ChineseCLIPConfig, ChineseCLIPTextConfig, ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `contrastive_loss`

Occurrences: 4

Context: ...opied from transformers.models.clip.modeling_clip.contrastive_loss def contrastive_loss(logits: torch.Tensor) -> tor...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...Tensor) -> torch.Tensor:     return nn.functional.cross_entropy(logits, torch.arange(len(logits), device=logits.d...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The text model from CHINESE_CLIP without ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `eager_attention_forward`

Occurrences: 4

Context: ...ied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `embed_dim`

Occurrences: 28

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.image_size = co...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ention_mask(attention_mask, input_shape)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `encoder_attention_mask`

Occurrences: 1

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `encoder_hidden_states`

Occurrences: 2

Context: ... and     `add_cross_attention` set to `True`; an `encoder_hidden_states` is then expected as an input to the forward pass...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...   hidden_states = inputs_embeds         for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `encoder_outputs`

Occurrences: 8

Context: ...tates = self.pre_layrnorm(hidden_states)          encoder_outputs = self.encoder(             inputs_embeds=hidden_...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `encoder_states`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             fc_std = (2 * module.config.hidden_size) ** -0.5 * facto...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...rt ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs, logging, torch_int from .configuration_chinese_c...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `forward`

Occurrences: 19

Context: ...=torch.long), persistent=False         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_chinese_clip.py_docs.md)

### `from`

Occurrences: 38

Context: ...r the License. """PyTorch Chinese-CLIP model."""  from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...Model          >>> model = ChineseCLIPVisionModel.from_pretrained("OFA-Sys/chinese-clip-vit-base-patch16")         ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          embedding_o...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...onfig, ChineseCLIPVisionConfig   logger = logging.get_logger(__name__)   # https://sachinruk.github.io/blog/py...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         if sel...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `hidden_shape`

Occurrences: 8

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `hidden_states`

Occurrences: 89

Context: ...ize**-0.5      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `image_embeds`

Occurrences: 13

Context: ...):         The scaled dot product scores between `image_embeds` and `text_embeds`. This represents the image-tex...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `image_features`

Occurrences: 7

Context: ...Tensor:         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `image_loss`

Occurrences: 2

Context: ...  caption_loss = contrastive_loss(similarity)     image_loss = contrastive_loss(similarity.t())     return (ca...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `image_size`

Occurrences: 7

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ...r, ChineseCLIPModel         >>> from transformers.image_utils import load_image          >>> model = ChineseCLI...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `in_proj_std`

Occurrences: 6

Context: ...ctor = self.config.initializer_factor             in_proj_std = (module.embed_dim**-0.5) * ((2 * module.config....

[View in documentation](modeling_chinese_clip.py_docs.md)

### `inference_mode`

Occurrences: 3

Context: ...True, return_tensors="pt")         >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_chinese_clip.py_docs.md)

### `initializer_factor`

Occurrences: 6

Context: ...alize the weights"""         factor = self.config.initializer_factor         if isinstance(module, ChineseCLIPVisionEm...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `initializer_range`

Occurrences: 6

Context: ...(module.patch_embedding.weight, std=module.config.initializer_range * factor)             init.normal_(module.positio...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...Config     base_model_prefix = "chinese_clip"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `input_shape`

Occurrences: 16

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `inputs_embeds`

Occurrences: 18

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 17

Context: ...ions).expand((1, -1)), persistent=False)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...coder the model needs to be initialized with the `is_decoder` argument of the configuration set     to `True`....

[View in documentation](modeling_chinese_clip.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ....dropout = config.attention_dropout          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `key_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.key(hidden_states).view(hidden_shape).tran...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...es,)          return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `layer_norm_eps`

Occurrences: 7

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...attentions if we output attention weights         layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `layer_outputs`

Occurrences: 6

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states=hid...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...         >>> from transformers.image_utils import load_image          >>> model = ChineseCLIPModel.from_pretra...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `logit_scale`

Occurrences: 4

Context: ...im, self.projection_dim, bias=False)         self.logit_scale = nn.Parameter(torch.tensor(self.config.logit_sca...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `logit_scale_init_value`

Occurrences: 1

Context: ...git_scale = nn.Parameter(torch.tensor(self.config.logit_scale_init_value))          # Initialize weights and apply final p...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `logits_per_image`

Occurrences: 8

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `logits_per_text`

Occurrences: 7

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...edModel):     config: ChineseCLIPVisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `modeling_align`

Occurrences: 6

Context: ...      )   # Copied from transformers.models.align.modeling_align.AlignTextEmbeddings with Align->ChineseCLIP class...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `modeling_bert`

Occurrences: 4

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->ChineseCLIPText class C...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `modeling_clip`

Occurrences: 3

Context: .../CLIP.html # Copied from transformers.models.clip.modeling_clip.contrastive_loss def contrastive_loss(logits: tor...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...delOutputWithPoolingAndCrossAttentions, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `new_height`

Occurrences: 2

Context: ... 1:]          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=self.embed_dim,        ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... = (module.embed_dim**-0.5) * ((2 * module.config.num_hidden_layers) ** -0.5) * factor             out_proj_std = (mo...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...,             bias=False,         )          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `num_positions`

Occurrences: 6

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches + 1         self.position_embe...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `out_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `out_proj_std`

Occurrences: 2

Context: ....num_hidden_layers) ** -0.5) * factor             out_proj_std = (module.embed_dim**-0.5) * factor             i...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `output_attentions`

Occurrences: 55

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,         **kwargs,     ) ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim`):         The text embeddings obtained by applyi...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `output_hidden_states`

Occurrences: 39

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         use_cache: Optio...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `patch_embedding`

Occurrences: 5

Context: ...ameter(torch.randn(self.embed_dim))          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `patch_embeds`

Occurrences: 4

Context: ...dtype = self.patch_embedding.weight.dtype         patch_embeds = self.patch_embedding(pixel_values.to(dtype=targ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...ass_pos_embed = position_embedding[:, :1]         patch_pos_embed = position_embedding[:, 1:]          dim = embedd...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... self.image_size = config.image_size         self.patch_size = config.patch_size          self.class_embedding...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `pixel_values`

Occurrences: 17

Context: ..., patch_pos_embed), dim=1)      def forward(self, pixel_values: torch.FloatTensor, interpolate_pos_encoding=Fals...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `pooled_output`

Occurrences: 15

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `pooler_output`

Occurrences: 5

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `position_embedding`

Occurrences: 9

Context: ...num_positions = self.num_patches + 1         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `position_ids`

Occurrences: 21

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...r = ChineseCLIPVisionEncoder(config)         self.post_layernorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `pre_layrnorm`

Occurrences: 2

Context: ... ChineseCLIPVisionEmbeddings(config)         self.pre_layrnorm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...ation = config._attn_implementation          self.projection_dim = config.projection_dim         self.text_embed_d...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...put_shape, -1, self.attention_head_size)          query_states = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_chinese_clip.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import CLIPProcesso...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `return_dict`

Occurrences: 25

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,         **kwargs,     ) -...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...aw)          >>> inputs = processor(images=image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...  **kwargs,     ) -> tuple[torch.Tensor]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.self_attn = ChineseCLIPVisionAttention(config)         self...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...  **kwargs,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             output_attentions (`bool...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = ChineseCLIPTextAtten...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):                 Optionally, inst...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...,             return_dict=True,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...lip"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ..._size}*{self.image_size})."             )         target_dtype = self.patch_embedding.weight.dtype         patch...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `text_config`

Occurrences: 7

Context: ..._init__(config)          if not isinstance(config.text_config, ChineseCLIPTextConfig):             raise TypeEr...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `text_embed_dim`

Occurrences: 3

Context: ...ext_projection.weight,                 std=module.text_embed_dim**-0.5 * self.config.initializer_factor,          ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `text_embeds`

Occurrences: 13

Context: ...ed dot product scores between `image_embeds` and `text_embeds`. This represents the image-text         similari...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `text_features`

Occurrences: 7

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `text_model`

Occurrences: 3

Context: ...bed_dim = vision_config.hidden_size          self.text_model = ChineseCLIPTextModel(text_config, add_pooling_l...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ...output of         [`ChineseCLIPVisionModel`].     text_model_output (`BaseModelOutputWithPoolingAndCrossAttentions`):...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `text_outputs`

Occurrences: 5

Context: ...p=2, dim=-1, keepdim=True)         ```"""         text_outputs: BaseModelOutputWithPooling = self.text_model(   ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `text_projection`

Occurrences: 4

Context: ...             init.normal_(                 module.text_projection.weight,                 std=module.text_embed_dim...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...tputWithPoolingAndCrossAttentions = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `token_type_embeddings`

Occurrences: 6

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `token_type_ids`

Occurrences: 24

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `torch`

Occurrences: 113

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ..._tuple, filter_out_non_signature_kwargs, logging, torch_int from .configuration_chinese_clip import ChineseCL...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers`

Occurrences: 19

Context: ...20function/gpu/2021/03/07/CLIP.html # Copied from transformers.models.clip.modeling_clip.contrastive_loss def co...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.image_utils`

Occurrences: 2

Context: ... AutoProcessor, ChineseCLIPModel         >>> from transformers.image_utils import load_image          >>> model = ChineseCLI...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextAttention`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.align.modeling_align.AlignTextAttention with Align->ChineseCLIP class ChineseCLIPTextAtte...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextEmbeddings`

Occurrences: 1

Context: ...   for k in self.keys()         )   # Copied from transformers.models.align.modeling_align.AlignTextEmbeddings with Align->ChineseCLIP class ChineseCLIPTextEmbe...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextEncoder`

Occurrences: 1

Context: ...         init.zeros_(module.bias)   # Copied from transformers.models.align.modeling_align.AlignTextEncoder with Align->ChineseCLIP class ChineseCLIPTextEnco...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.align.modeling_align.AlignTextLayer with Align->ChineseCLIP class ChineseCLIPTextLaye...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.align.modeling_align.AlignTextSelfAttention with Align->ChineseCLIP class ChineseCLIPTextSelf...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.align.modeling_align.eager_attention_forward`

Occurrences: 1

Context: ...on_ids)         return embeddings   # Copied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->ChineseCLIPText class ChineseCLIPTextI...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->ChineseCLIPText class ChineseCLIPTextO...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...weights,)          return outputs   # Copied from transformers.models.bert.modeling_bert.BertPooler with Bert->ChineseCLIPText class ChineseCLIPTextP...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...n_output,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->ChineseCLIPText class ChineseCLIPTextS...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPMLP`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.clip.modeling_clip.CLIPMLP with CLIP->ChineseCLIPVision class ChineseCLIPVis...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.clip.modeling_clip.CLIPVisionEmbeddings`

Occurrences: 1

Context: ...ddings)         return embeddings   # Copied from transformers.models.clip.modeling_clip.CLIPVisionEmbeddings with CLIP->ChineseCLIP class ChineseCLIPVisionEmb...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `transformers.models.clip.modeling_clip.contrastive_loss`

Occurrences: 1

Context: ...20function/gpu/2021/03/07/CLIP.html # Copied from transformers.models.clip.modeling_clip.contrastive_loss def contrastive_loss(logits: torch.Tensor) -> tor...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_states = () if output_hidden_sta...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...near(self.embed_dim, self.embed_dim)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.value(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `vision_config`

Occurrences: 8

Context: ..."             )          if not isinstance(config.vision_config, ChineseCLIPVisionConfig):             raise Type...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `vision_embed_dim`

Occurrences: 3

Context: ...ual_projection.weight,                 std=module.vision_embed_dim**-0.5 * self.config.initializer_factor,          ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `vision_model`

Occurrences: 6

Context: ...g):         super().__init__(config)         self.vision_model = ChineseCLIPVisionTransformer(config)         # ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...  The output of the [`ChineseCLIPTextModel`].     vision_model_output (`BaseModelOutputWithPoolingAndCrossAttentions`):...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `vision_outputs`

Occurrences: 5

Context: ...p=2, dim=-1, keepdim=True)         ```"""         vision_outputs: BaseModelOutputWithPooling = self.vision_model( ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `visual_projection`

Occurrences: 4

Context: ...             init.normal_(                 module.visual_projection.weight,                 std=module.vision_embed_d...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_chinese_clip.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_chinese_clip.py_docs.md)

