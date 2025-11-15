# Keywords: modeling_mgp_str.py

**File**: `src/transformers/models/mgp_str/modeling_mgp_str.py`
**Keywords extracted**: 134

---

## Keyword Index

### `BaseModelOutput`

Occurrences: 4

Context: ...alization as init from ...modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_mgp_str.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->Mgpstr class MgpstrDropPath(nn.Module)...

[View in documentation](modeling_mgp_str.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_mgp_str.py_docs.md)

### `FloatTensor`

Occurrences: 12

Context: ...t(ModelOutput):     r"""     logits (`tuple(torch.FloatTensor)` of shape `(batch_size, config.num_character_lab...

[View in documentation](modeling_mgp_str.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2023 Alibaba Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_mgp_str.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ne   class MgpstrEmbeddings(nn.Module):     """2D Image to Patch Embedding"""      def __init__(self, con...

[View in documentation](modeling_mgp_str.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...       super().__init__()         self.norm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrA3Module`

Occurrences: 4

Context: ...attentions=all_self_attentions,         )   class MgpstrA3Module(nn.Module):     def __init__(self, config: Mgpstr...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrAttention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class MgpstrAttention(nn.Module):     def __init__(self, config: Mgpstr...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrConfig`

Occurrences: 11

Context: ...tring, logging from .configuration_mgp_str import MgpstrConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrDropPath`

Occurrences: 2

Context: ...odeling_beit.BeitDropPath with Beit->Mgpstr class MgpstrDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrEmbeddings`

Occurrences: 3

Context: ...Optional[tuple[torch.FloatTensor]] = None   class MgpstrEmbeddings(nn.Module):     """2D Image to Patch Embedding"""...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrEncoder`

Occurrences: 2

Context: ...r_output, outputs)         return outputs   class MgpstrEncoder(nn.Module):     def __init__(self, config: Mgpstr...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrForSceneTextRecognition`

Occurrences: 4

Context: ...or scene text recognition (STR) .     """ ) class MgpstrForSceneTextRecognition(MgpstrPreTrainedModel):     config: MgpstrConfig ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrLayer`

Occurrences: 2

Context: ...  return (context_layer, attention_probs)   class MgpstrLayer(nn.Module):     def __init__(self, config: Mgpstr...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrMlp`

Occurrences: 2

Context: ..._output)          return embedding_output   class MgpstrMlp(nn.Module):     """MLP as used in Vision Transfor...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrModel`

Occurrences: 3

Context: ...init.ones_(module.weight)   @auto_docstring class MgpstrModel(MgpstrPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrModelOutput`

Occurrences: 3

Context: ...ooling of the last hidden states.     """ ) class MgpstrModelOutput(ModelOutput):     r"""     logits (`tuple(torch.F...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrPreTrainedModel`

Occurrences: 4

Context: ...turn (a3_out, attentions)   @auto_docstring class MgpstrPreTrainedModel(PreTrainedModel):     config: MgpstrConfig     ba...

[View in documentation](modeling_mgp_str.py_docs.md)

### `MgpstrProcessor`

Occurrences: 2

Context: ...   >>> from transformers import (         ...     MgpstrProcessor,         ...     MgpstrForSceneTextRecognition,  ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_mgp_...

[View in documentation](modeling_mgp_str.py_docs.md)

### `Optional`

Occurrences: 13

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_mgp_str.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_mgp_str.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MGP-STR model."""  import collections.abc from da...

[View in documentation](modeling_mgp_str.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...abels)`) .          Classification scores (before SoftMax) of character, bpe and wordpiece.     a3_attentio...

[View in documentation](modeling_mgp_str.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...or width != self.image_size[1]:             raise ValueError(                 f"Input image size ({height}*{wi...

[View in documentation](modeling_mgp_str.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_mgp_str.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._split_modules = []      @torch.no_grad()     def _init_weights(self, module: nn.Module) -> None:         """Init...

[View in documentation](modeling_mgp_str.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...t_hidden_states=False, return_dict=True):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_mgp_str.py_docs.md)

### `all_logits`

Occurrences: 3

Context: ...ention) if output_a3_attentions else None         all_logits = (char_logits, bpe_logits, wp_logits)          i...

[View in documentation](modeling_mgp_str.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...ts = self.attn(self.norm1(hidden_states))         attention_output = self_attention_outputs[0]         outputs = sel...

[View in documentation](modeling_mgp_str.py_docs.md)

### `attention_probs`

Occurrences: 7

Context: ...ery, key, value = qkv[0], qkv[1], qkv[2]          attention_probs = (query @ key.transpose(-2, -1)) * self.scale   ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `attn_drop`

Occurrences: 2

Context: ...dden_size * 3, bias=config.qkv_bias)         self.attn_drop = nn.Dropout(config.attn_drop_rate)         self....

[View in documentation](modeling_mgp_str.py_docs.md)

### `attn_drop_rate`

Occurrences: 1

Context: ..._bias)         self.attn_drop = nn.Dropout(config.attn_drop_rate)         self.proj = nn.Linear(config.hidden_size...

[View in documentation](modeling_mgp_str.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_mgp_str import Mgpst...

[View in documentation](modeling_mgp_str.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: MgpstrConfig     base_model_prefix = "mgp_str"     _no_split_modules = []      @torc...

[View in documentation](modeling_mgp_str.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...el(pixel_values)         >>> out_strs = processor.batch_decode(outputs.logits)         >>> out_strs["generated_t...

[View in documentation](modeling_mgp_str.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...    logits (`tuple(torch.FloatTensor)` of shape `(batch_size, config.num_character_labels)`):         Tuple of...

[View in documentation](modeling_mgp_str.py_docs.md)

### `bpe_attention`

Occurrences: 2

Context: ...ar_a3_module(sequence_output)         bpe_a3_out, bpe_attention = self.bpe_a3_module(sequence_output)         wp_...

[View in documentation](modeling_mgp_str.py_docs.md)

### `bpe_head`

Occurrences: 2

Context: ...n_size, config.num_character_labels)         self.bpe_head = nn.Linear(config.hidden_size, config.num_bpe_la...

[View in documentation](modeling_mgp_str.py_docs.md)

### `bpe_logits`

Occurrences: 2

Context: ...char_logits = self.char_head(char_a3_out)         bpe_logits = self.bpe_head(bpe_a3_out)         wp_logits = s...

[View in documentation](modeling_mgp_str.py_docs.md)

### `char_attention`

Occurrences: 2

Context: ...nce_output = mgp_outputs[0]          char_a3_out, char_attention = self.char_a3_module(sequence_output)         bp...

[View in documentation](modeling_mgp_str.py_docs.md)

### `char_head`

Occurrences: 2

Context: ..._a3_module = MgpstrA3Module(config)          self.char_head = nn.Linear(config.hidden_size, config.num_charac...

[View in documentation](modeling_mgp_str.py_docs.md)

### `char_logits`

Occurrences: 2

Context: ...ion = self.wp_a3_module(sequence_output)          char_logits = self.char_head(char_a3_out)         bpe_logits ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...size=patch_size, stride=patch_size)          self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_mgp_str.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...latten(2).transpose(1, 2)  # BCHW -> BNC          cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `collections.abc`

Occurrences: 3

Context: ...the License. """PyTorch MGP-STR model."""  import collections.abc from dataclasses import dataclass from typing imp...

[View in documentation](modeling_mgp_str.py_docs.md)

### `configuration_mgp_str`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_mgp_str import MgpstrConfig   logger = logging.get_logger...

[View in documentation](modeling_mgp_str.py_docs.md)

### `context_layer`

Occurrences: 6

Context: ..._probs = self.attn_drop(attention_probs)          context_layer = (attention_probs @ value).transpose(1, 2).resha...

[View in documentation](modeling_mgp_str.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...elf.drop_prob}"   @dataclass @auto_docstring(     custom_intro="""     Base class for vision model's outputs tha...

[View in documentation](modeling_mgp_str.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ..."  import collections.abc from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ch MGP-STR model."""  import collections.abc from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_mgp_str.py_docs.md)

### `drop_path`

Occurrences: 10

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_mgp_str.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...dpr = [x.item() for x in torch.linspace(0, config.drop_path_rate, config.num_hidden_layers, device="cpu")]        ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_mgp_str.py_docs.md)

### `drop_rate`

Occurrences: 3

Context: ...ize))         self.pos_drop = nn.Dropout(p=config.drop_rate)      def forward(self, pixel_values):         ba...

[View in documentation](modeling_mgp_str.py_docs.md)

### `embedding_output`

Occurrences: 8

Context: ...self.cls_token.expand(batch_size, -1, -1)         embedding_output = torch.cat((cls_tokens, patch_embeddings), dim=1...

[View in documentation](modeling_mgp_str.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...g_output = self.embeddings(pixel_values)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_mgp_str.py_docs.md)

### `forward`

Occurrences: 9

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_mgp_str.py_docs.md)

### `from`

Occurrences: 13

Context: ...PyTorch MGP-STR model."""  import collections.abc from dataclasses import dataclass from typing import O...

[View in documentation](modeling_mgp_str.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...t("RGB")          >>> processor = MgpstrProcessor.from_pretrained("alibaba-damo/mgp-str-base")         >>> pixel_va...

[View in documentation](modeling_mgp_str.py_docs.md)

### `generated_text`

Occurrences: 1

Context: ...atch_decode(outputs.logits)         >>> out_strs["generated_text"]         '["ticket"]'         ```"""         out...

[View in documentation](modeling_mgp_str.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.embedding...

[View in documentation](modeling_mgp_str.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_mgp_str import MgpstrConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.bei...

[View in documentation](modeling_mgp_str.py_docs.md)

### `grid_size`

Occurrences: 3

Context: ...        self.patch_size = patch_size         self.grid_size = (image_size[0] // patch_size[0], image_size[1] ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...lf.num_heads = config.num_attention_heads         head_dim = config.hidden_size // config.num_attention_head...

[View in documentation](modeling_mgp_str.py_docs.md)

### `hidden_features`

Occurrences: 5

Context: ..."""      def __init__(self, config: MgpstrConfig, hidden_features):         super().__init__()         hidden_featu...

[View in documentation](modeling_mgp_str.py_docs.md)

### `hidden_size`

Occurrences: 24

Context: ...self.proj = nn.Conv2d(config.num_channels, config.hidden_size, kernel_size=patch_size, stride=patch_size)      ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `hidden_states`

Occurrences: 43

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_mgp_str.py_docs.md)

### `image_size`

Occurrences: 13

Context: ...MgpstrConfig):         super().__init__()         image_size = (             config.image_size             if ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...modeling_outputs import BaseModel...

[View in documentation](modeling_mgp_str.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...itialize the weights"""         std = self.config.initializer_range         if isinstance(module, MgpstrEmbeddings): ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_mgp_str.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...n.Conv2d(config.num_channels, config.hidden_size, kernel_size=patch_size, stride=patch_size)          self.cls_...

[View in documentation](modeling_mgp_str.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_mgp_str.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...rm1 = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.attn = MgpstrAttention(config)     ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ...# second residual connection is done here         layer_output = hidden_states + self.drop_path(self.mlp(self.no...

[View in documentation](modeling_mgp_str.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = blk(hidden_states)             hidden_states = ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...strPreTrainedModel):     config: MgpstrConfig     main_input_name = "pixel_values"      def __init__(self, config: ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `max_token_length`

Occurrences: 5

Context: ...f character of shape `(batch_size,         config.max_token_length, config.num_character_labels)`, + one for the out...

[View in documentation](modeling_mgp_str.py_docs.md)

### `mgp_outputs`

Occurrences: 5

Context: ...ot None else self.config.use_return_dict          mgp_outputs = self.mgp_str(             pixel_values,        ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `mgp_str`

Occurrences: 3

Context: ...    config: MgpstrConfig     base_model_prefix = "mgp_str"     _no_split_modules = []      @torch.no_grad()...

[View in documentation](modeling_mgp_str.py_docs.md)

### `mlp_hidden_dim`

Occurrences: 2

Context: ...g.hidden_size, eps=config.layer_norm_eps)         mlp_hidden_dim = int(config.hidden_size * config.mlp_ratio)     ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ... mlp_hidden_dim = int(config.hidden_size * config.mlp_ratio)         self.mlp = MgpstrMlp(config, mlp_hidden_...

[View in documentation](modeling_mgp_str.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ..._name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_mgp_str.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modeling_mgp_str.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_mgp_str.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... "mgp_str"     _no_split_modules = []      @torch.no_grad()     def _init_weights(self, module: nn.Module) ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...uper().__init__()         self.num_heads = config.num_attention_heads         head_dim = config.hidden_size // config.n...

[View in documentation](modeling_mgp_str.py_docs.md)

### `num_bpe_labels`

Occurrences: 2

Context: ...tch_size,         config.max_token_length, config.num_bpe_labels)`, + one for the output of wordpiece of shape `(b...

[View in documentation](modeling_mgp_str.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...lled else 1          self.proj = nn.Conv2d(config.num_channels, config.hidden_size, kernel_size=patch_size, stri...

[View in documentation](modeling_mgp_str.py_docs.md)

### `num_character_labels`

Occurrences: 3

Context: ...torch.FloatTensor)` of shape `(batch_size, config.num_character_labels)`):         Tuple of `torch.FloatTensor` (one for...

[View in documentation](modeling_mgp_str.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...rConfig):         super().__init__()         self.num_heads = config.num_attention_heads         head_dim = c...

[View in documentation](modeling_mgp_str.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...n torch.linspace(0, config.drop_path_rate, config.num_hidden_layers, device="cpu")]          self.blocks = nn.Sequent...

[View in documentation](modeling_mgp_str.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.mgp_str = Mgpstr...

[View in documentation](modeling_mgp_str.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...[0], image_size[1] // patch_size[1])         self.num_patches = self.grid_size[0] * self.grid_size[1]         s...

[View in documentation](modeling_mgp_str.py_docs.md)

### `num_tokens`

Occurrences: 2

Context: ...elf.grid_size[0] * self.grid_size[1]         self.num_tokens = 2 if config.distilled else 1          self.proj...

[View in documentation](modeling_mgp_str.py_docs.md)

### `num_wordpiece_labels`

Occurrences: 2

Context: ...tch_size,         config.max_token_length, config.num_wordpiece_labels)`) .          Classification scores (before SoftM...

[View in documentation](modeling_mgp_str.py_docs.md)

### `out_strs`

Occurrences: 2

Context: ...    >>> outputs = model(pixel_values)         >>> out_strs = processor.batch_decode(outputs.logits)         ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `output_attentions`

Occurrences: 17

Context: ...]         )      def forward(self, hidden_states, output_attentions=False, output_hidden_states=False, return_dict=Tr...

[View in documentation](modeling_mgp_str.py_docs.md)

### `output_hidden_states`

Occurrences: 18

Context: ...ard(self, hidden_states, output_attentions=False, output_hidden_states=False, return_dict=True):         all_hidden_stat...

[View in documentation](modeling_mgp_str.py_docs.md)

### `patch_embeddings`

Occurrences: 4

Context: ...]}*{self.image_size[1]})."             )          patch_embeddings = self.proj(pixel_values)         patch_embedding...

[View in documentation](modeling_mgp_str.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ....image_size, config.image_size)         )         patch_size = (             config.patch_size             if ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...ropout(p=config.drop_rate)      def forward(self, pixel_values):         batch_size, channel, height, width = pi...

[View in documentation](modeling_mgp_str.py_docs.md)

### `pos_drop`

Occurrences: 2

Context: ...elf.num_tokens, config.hidden_size))         self.pos_drop = nn.Dropout(p=config.drop_rate)      def forward...

[View in documentation](modeling_mgp_str.py_docs.md)

### `pos_embed`

Occurrences: 3

Context: ...ch.zeros(1, 1, config.hidden_size))          self.pos_embed = nn.Parameter(torch.zeros(1, self.num_patches + ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_mgp_str.py_docs.md)

### `proj_drop`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.proj_drop = nn.Dropout(config.drop_rate)      def forward(s...

[View in documentation](modeling_mgp_str.py_docs.md)

### `qkv_bias`

Occurrences: 1

Context: ....hidden_size, config.hidden_size * 3, bias=config.qkv_bias)         self.attn_drop = nn.Dropout(config.attn_...

[View in documentation](modeling_mgp_str.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_mgp_str.py_docs.md)

### `requests`

Occurrences: 2

Context: ...TextRecognition,         ... )         >>> import requests         >>> from PIL import Image          >>> # ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `return_dict`

Occurrences: 16

Context: ...put_attentions=False, output_hidden_states=False, return_dict=True):         all_hidden_states = () if output_h...

[View in documentation](modeling_mgp_str.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       >>> pixel_values = processor(images=image, return_tensors="pt").pixel_values          >>> model = MgpstrFor...

[View in documentation](modeling_mgp_str.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...m)      def forward(self, hidden_states):         self_attention_outputs = self.attn(self.norm1(hidden_states))         at...

[View in documentation](modeling_mgp_str.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...) of shape `(batch_size, config.max_token_length, sequence_length)`.          Attentions weights after the attentio...

[View in documentation](modeling_mgp_str.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...      return_dict=return_dict,         )          sequence_output = mgp_outputs[0]          char_a3_out, char_atten...

[View in documentation](modeling_mgp_str.py_docs.md)

### `token_norm`

Occurrences: 2

Context: ...rConfig):         super().__init__()         self.token_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_mgp_str.py_docs.md)

### `torch`

Occurrences: 26

Context: ...aclass from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_mgp_str.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_mgp_str.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path...

[View in documentation](modeling_mgp_str.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->Mgpstr class MgpstrDropPath(nn.Module)...

[View in documentation](modeling_mgp_str.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_mgp_str.py_docs.md)

### `trunc_normal_`

Occurrences: 3

Context: ...tance(module, MgpstrEmbeddings):             init.trunc_normal_(module.pos_embed, mean=0.0, std=std)             ...

[View in documentation](modeling_mgp_str.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ctions.abc from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_mgp_str.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_mgp_str.py_docs.md)

### `wp_attention`

Occurrences: 2

Context: ...bpe_a3_module(sequence_output)         wp_a3_out, wp_attention = self.wp_a3_module(sequence_output)          cha...

[View in documentation](modeling_mgp_str.py_docs.md)

### `wp_head`

Occurrences: 2

Context: ....hidden_size, config.num_bpe_labels)         self.wp_head = nn.Linear(config.hidden_size, config.num_wordpi...

[View in documentation](modeling_mgp_str.py_docs.md)

### `wp_logits`

Occurrences: 2

Context: ...   bpe_logits = self.bpe_head(bpe_a3_out)         wp_logits = self.wp_head(wp_a3_out)          all_a3_attenti...

[View in documentation](modeling_mgp_str.py_docs.md)

