# Keywords: modeling_openai.py

**File**: `src/transformers/models/openai/modeling_openai.py`
**Keywords extracted**: 160

---

## Keyword Index

### `Attention`

Occurrences: 5

Context: ...": silu, "gelu": gelu_new, "swish": silu}   class Attention(nn.Module):     def __init__(self, nx, n_position...

[View in documentation](modeling_openai.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, OpenAIGPTDoubleHeadsModel         >>> import tor...

[View in documentation](modeling_openai.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_openai.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutput, CausalLMOutput, SequenceClassifierOutput from .....

[View in documentation](modeling_openai.py_docs.md)

### `Block`

Occurrences: 2

Context: ...c_proj(h)         return self.dropout(h2)   class Block(nn.Module):     def __init__(self, n_positions, c...

[View in documentation](modeling_openai.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_openai.py_docs.md)

### `Conv1D`

Occurrences: 5

Context: ...port PreTrainedModel from ...pytorch_utils import Conv1D from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_openai.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import gelu_new, ge...

[View in documentation](modeling_openai.py_docs.md)

### `FloatTensor`

Occurrences: 22

Context: ...  def forward(         self, hidden_states: torch.FloatTensor, cls_index: Optional[torch.LongTensor] = None    ...

[View in documentation](modeling_openai.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...w, get_activation, silu from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_openai.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2018 The OpenAI Team Authors and HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modeling_openai.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ..._positions, config, scale)         self.ln_1 = nn.LayerNorm(nx, eps=config.layer_norm_epsilon)         self.m...

[View in documentation](modeling_openai.py_docs.md)

### `LongTensor`

Occurrences: 25

Context: ...tes: torch.FloatTensor, cls_index: Optional[torch.LongTensor] = None     ) -> torch.FloatTensor:         """  ...

[View in documentation](modeling_openai.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ch_utils import Conv1D from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from .configu...

[View in documentation](modeling_openai.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([Block(config.n_positions, config, scale=True) fo...

[View in documentation](modeling_openai.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...ntion module of PyTorch >=1.1.0             raise NotImplementedError          self.summary = nn.Identity()         if ...

[View in documentation](modeling_openai.py_docs.md)

### `OpenAIGPTConfig`

Occurrences: 4

Context: ...     logging, ) from .configuration_openai import OpenAIGPTConfig   logger = logging.get_logger(__name__)   ACT_FNS...

[View in documentation](modeling_openai.py_docs.md)

### `OpenAIGPTDoubleHeadsModel`

Occurrences: 4

Context: ...index in the     input sequence).     """ ) class OpenAIGPTDoubleHeadsModel(OpenAIGPTPreTrainedModel):     _tied_weights_keys...

[View in documentation](modeling_openai.py_docs.md)

### `OpenAIGPTDoubleHeadsModelOutput`

Occurrences: 3

Context: ...sentences are consecutive or not.     """ ) class OpenAIGPTDoubleHeadsModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_openai.py_docs.md)

### `OpenAIGPTForSequenceClassification`

Occurrences: 3

Context: ... classification head on top (linear layer).     [`OpenAIGPTForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_openai.py_docs.md)

### `OpenAIGPTLMHeadModel`

Occurrences: 2

Context: ...ied to the input     embeddings).     """ ) class OpenAIGPTLMHeadModel(OpenAIGPTPreTrainedModel, GenerationMixin):     _...

[View in documentation](modeling_openai.py_docs.md)

### `OpenAIGPTModel`

Occurrences: 5

Context: ...orch.FloatTensor]] = None   @auto_docstring class OpenAIGPTModel(OpenAIGPTPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_openai.py_docs.md)

### `OpenAIGPTPreTrainedModel`

Occurrences: 6

Context: ...t)          return output   @auto_docstring class OpenAIGPTPreTrainedModel(PreTrainedModel):     config: OpenAIGPTConfig    ...

[View in documentation](modeling_openai.py_docs.md)

### `OpenAIGPTSequenceSummary`

Occurrences: 2

Context: ..._xlm.XLMSequenceSummary with XLM->OpenAIGPT class OpenAIGPTSequenceSummary(nn.Module):     r"""     Compute a single vector ...

[View in documentation](modeling_openai.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...nceClassifierOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils import Conv1D from ...utils...

[View in documentation](modeling_openai.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch OpenAI GPT model."""  import math from collection...

[View in documentation](modeling_openai.py_docs.md)

### `RocStories`

Occurrences: 1

Context: ...le-choice classification head on top e.g. for     RocStories/SWAG tasks. The two heads are two linear layers. ...

[View in documentation](modeling_openai.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...g_outputs import BaseModelOutput, CausalLMOutput, SequenceClassifierOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_openai.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     mc_logits (`torch.FloatTensor` of shape `(b...

[View in documentation](modeling_openai.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...f n_state % config.n_head != 0:             raise ValueError(f"Attention n_state shape: {n_state} must be divi...

[View in documentation](modeling_openai.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...ish": silu}   class Attention(nn.Module):     def __init__(self, nx, n_positions, config, scale=False):     ...

[View in documentation](modeling_openai.py_docs.md)

### `_attn`

Occurrences: 2

Context: ...dropout = nn.Dropout(config.resid_pdrop)      def _attn(self, q, k, v, attention_mask=None, output_attent...

[View in documentation](modeling_openai.py_docs.md)

### `activation_string`

Occurrences: 3

Context: ....Linear(config.hidden_size, num_classes)          activation_string = getattr(config, "summary_activation", None)    ...

[View in documentation](modeling_openai.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...enai-community/openai-gpt")         >>> tokenizer.add_special_tokens(         ...     {"cls_token": "[CLS]"}         ....

[View in documentation](modeling_openai.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ... input_shape + (hidden_states.size(-1),)          all_attentions = () if output_attentions else None         all_h...

[View in documentation](modeling_openai.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_openai.py_docs.md)

### `attention_mask`

Occurrences: 28

Context: ...config.resid_pdrop)      def _attn(self, q, k, v, attention_mask=None, output_attentions=False):         w = torch...

[View in documentation](modeling_openai.py_docs.md)

### `attn_dropout`

Occurrences: 2

Context: ...   self.c_proj = Conv1D(n_state, nx)         self.attn_dropout = nn.Dropout(config.attn_pdrop)         self.resi...

[View in documentation](modeling_openai.py_docs.md)

### `attn_outputs`

Occurrences: 6

Context: ...         value = self.split_heads(value)          attn_outputs = self._attn(query, key, value, attention_mask, o...

[View in documentation](modeling_openai.py_docs.md)

### `attn_pdrop`

Occurrences: 1

Context: ...nx)         self.attn_dropout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.r...

[View in documentation](modeling_openai.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...onv1D from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from .configuration_openai import...

[View in documentation](modeling_openai.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: OpenAIGPTConfig     base_model_prefix = "transformer"   @dataclass @auto_docstring(    ...

[View in documentation](modeling_openai.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...    hidden_states (`torch.FloatTensor` of shape `[batch_size, seq_len, hidden_size]`):                 The hid...

[View in documentation](modeling_openai.py_docs.md)

### `c_attn`

Occurrences: 2

Context: ... n_state         self.scale = scale          self.c_attn = Conv1D(n_state * 3, nx)         self.c_proj = C...

[View in documentation](modeling_openai.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ..._init__()         nx = config.n_embd         self.c_fc = Conv1D(n_state, nx)         self.c_proj = Conv1...

[View in documentation](modeling_openai.py_docs.md)

### `c_proj`

Occurrences: 4

Context: ...elf.c_attn = Conv1D(n_state * 3, nx)         self.c_proj = Conv1D(n_state, nx)         self.attn_dropout =...

[View in documentation](modeling_openai.py_docs.md)

### `cls_index`

Occurrences: 14

Context: ...n of all tokens hidden states                 - `"cls_index"` -- Supply a Tensor of classification token posi...

[View in documentation](modeling_openai.py_docs.md)

### `cls_token`

Occurrences: 1

Context: ...> tokenizer.add_special_tokens(         ...     {"cls_token": "[CLS]"}         ... )  # Add a [CLS] to the vo...

[View in documentation](modeling_openai.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ..."""PyTorch OpenAI GPT model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_openai.py_docs.md)

### `configuration_openai`

Occurrences: 1

Context: ...lOutput,     auto_docstring,     logging, ) from .configuration_openai import OpenAIGPTConfig   logger = logging.get_log...

[View in documentation](modeling_openai.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...= "transformer"   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of models predicti...

[View in documentation](modeling_openai.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_openai.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_openai.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ...fig.n_embd)         self.drop = nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([Block(config.n_p...

[View in documentation](modeling_openai.py_docs.md)

### `first_dropout`

Occurrences: 3

Context: ...ctivation_string else nn.Identity()          self.first_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_openai.py_docs.md)

### `forward`

Occurrences: 8

Context: ...            return x.permute(0, 2, 1, 3)      def forward(self, x, attention_mask=None, output_attentions=F...

[View in documentation](modeling_openai.py_docs.md)

### `from`

Occurrences: 17

Context: ...nse. """PyTorch OpenAI GPT model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_openai.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("openai-community/openai-gpt")         >>> model ...

[View in documentation](modeling_openai.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... # So we can broadcast to [batch_size, num_heads, from_seq_length, to_seq_length]             # this attention mask...

[View in documentation](modeling_openai.py_docs.md)

### `full_like`

Occurrences: 1

Context: ..._index is None:                 cls_index = torch.full_like(                     hidden_states[..., :1, :],  ...

[View in documentation](modeling_openai.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...sEntropyLoss, MSELoss  from ...activations import gelu_new, get_activation, silu from ...generation import G...

[View in documentation](modeling_openai.py_docs.md)

### `get_activation`

Occurrences: 2

Context: ...ss, MSELoss  from ...activations import gelu_new, get_activation, silu from ...generation import GenerationMixin f...

[View in documentation](modeling_openai.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.tokens_embed      def ...

[View in documentation](modeling_openai.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._openai import OpenAIGPTConfig   logger = logging.get_logger(__name__)   ACT_FNS = {"relu": nn.ReLU(), "silu":...

[View in documentation](modeling_openai.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...bels` classes               (otherwise to `config.hidden_size`).             - **summary_activation** (`Optiona...

[View in documentation](modeling_openai.py_docs.md)

### `hidden_states`

Occurrences: 38

Context: ...ary_last_dropout)      def forward(         self, hidden_states: torch.FloatTensor, cls_index: Optional[torch.Lon...

[View in documentation](modeling_openai.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_openai.py_docs.md)

### `input_shape`

Occurrences: 5

Context: ...ntion_mask(input_ids, attention_mask)             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_openai.py_docs.md)

### `inputs_embeds`

Occurrences: 22

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_openai.py_docs.md)

### `last_dropout`

Occurrences: 3

Context: ...opout(config.summary_first_dropout)          self.last_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_openai.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...one)          return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_openai.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_openai.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 2

Context: ...)         self.ln_1 = nn.LayerNorm(nx, eps=config.layer_norm_epsilon)         self.mlp = MLP(4 * nx, config)         s...

[View in documentation](modeling_openai.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.tokens_embed.weight"}      ...

[View in documentation](modeling_openai.py_docs.md)

### `lm_logits`

Occurrences: 5

Context: ...input_ids, mc_token_ids=mc_token_ids)         >>> lm_logits = outputs.logits         >>> mc_logits = outputs....

[View in documentation](modeling_openai.py_docs.md)

### `lm_loss`

Occurrences: 5

Context: ...hidden_states, mc_token_ids).squeeze(-1)          lm_loss, mc_loss = None, None         if mc_labels is not...

[View in documentation](modeling_openai.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...      return_dict: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_openai.py_docs.md)

### `loss_fct`

Occurrences: 11

Context: ...one         if mc_labels is not None:             loss_fct = CrossEntropyLoss()             mc_loss = loss_f...

[View in documentation](modeling_openai.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_openai.py_docs.md)

### `math`

Occurrences: 2

Context: ... License. """PyTorch OpenAI GPT model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_openai.py_docs.md)

### `mc_labels`

Occurrences: 5

Context: ...nsor` of shape `(1,)`, *optional*, returned when `mc_labels` is provided):         Multiple choice classifica...

[View in documentation](modeling_openai.py_docs.md)

### `mc_logits`

Occurrences: 10

Context: ...es for each vocabulary token before SoftMax).     mc_logits (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_openai.py_docs.md)

### `mc_loss`

Occurrences: 8

Context: ...is provided):         Language modeling loss.     mc_loss (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_openai.py_docs.md)

### `mc_token_ids`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         mc_token_ids: Optional[torch.LongTensor] = None,         label...

[View in documentation](modeling_openai.py_docs.md)

### `merge_heads`

Occurrences: 2

Context: ...outputs.append(w)         return outputs      def merge_heads(self, x):         x = x.permute(0, 2, 1, 3).conti...

[View in documentation](modeling_openai.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...rwritten -- old model with reduced inputs         model_inputs = {"input_ids": input_ids}          # Forward ALL...

[View in documentation](modeling_openai.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutput, CausalLMOutput, SequenceC...

[View in documentation](modeling_openai.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... CausalLMOutput, SequenceClassifierOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_openai.py_docs.md)

### `modeling_xlm`

Occurrences: 1

Context: ...n outputs   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->OpenAIGPT class Open...

[View in documentation](modeling_openai.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_openai.py_docs.md)

### `multiple_choice_head`

Occurrences: 2

Context: ...embd, config.vocab_size, bias=False)         self.multiple_choice_head = OpenAIGPTSequenceSummary(config)          # Ini...

[View in documentation](modeling_openai.py_docs.md)

### `n_embd`

Occurrences: 9

Context: ...    n_state = nx  # in Attention: n_state=768 (nx=n_embd)         if n_state % config.n_head != 0:        ...

[View in documentation](modeling_openai.py_docs.md)

### `n_head`

Occurrences: 7

Context: ...state=768 (nx=n_embd)         if n_state % config.n_head != 0:             raise ValueError(f"Attention n_...

[View in documentation](modeling_openai.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...itions, config, scale=True) for _ in range(config.n_layer)])          self.register_buffer("position_ids", ...

[View in documentation](modeling_openai.py_docs.md)

### `n_positions`

Occurrences: 10

Context: ... Attention(nn.Module):     def __init__(self, nx, n_positions, config, scale=False):         super().__init__()...

[View in documentation](modeling_openai.py_docs.md)

### `n_state`

Occurrences: 12

Context: ... scale=False):         super().__init__()         n_state = nx  # in Attention: n_state=768 (nx=n_embd)    ...

[View in documentation](modeling_openai.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ....tokens_embed      def set_input_embeddings(self, new_embeddings):         self.tokens_embed = new_embeddings     ...

[View in documentation](modeling_openai.py_docs.md)

### `new_x_shape`

Occurrences: 4

Context: ...   x = x.permute(0, 2, 1, 3).contiguous()         new_x_shape = x.size()[:-2] + (x.size(-2) * x.size(-1),)     ...

[View in documentation](modeling_openai.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_openai.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_choices, sequence_length, config.vocab_size)`):         P...

[View in documentation](modeling_openai.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...labels and config.num_labels > 0:                 num_classes = config.num_labels             else:            ...

[View in documentation](modeling_openai.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...            # So we can broadcast to [batch_size, num_heads, from_seq_length, to_seq_length]             # th...

[View in documentation](modeling_openai.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...) -- If `True`, the projection outputs to `config.num_labels` classes               (otherwise to `config.hidd...

[View in documentation](modeling_openai.py_docs.md)

### `output_attentions`

Occurrences: 25

Context: ...    def _attn(self, q, k, v, attention_mask=None, output_attentions=False):         w = torch.matmul(q, k)         if...

[View in documentation](modeling_openai.py_docs.md)

### `output_hidden_states`

Occurrences: 17

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_openai.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ...hidden_states = self.drop(hidden_states)          output_shape = input_shape + (hidden_states.size(-1),)        ...

[View in documentation](modeling_openai.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...to know the position of the     last token. If a `pad_token_id` is defined in the configuration, it finds the la...

[View in documentation](modeling_openai.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_openai.py_docs.md)

### `position`

Occurrences: 3

Context: ...ndex"` -- Supply a Tensor of classification token position (GPT/GPT-2)                 - `"attn"` -- Not imp...

[View in documentation](modeling_openai.py_docs.md)

### `position_embeds`

Occurrences: 2

Context: ...uts_embeds = self.tokens_embed(input_ids)         position_embeds = self.positions_embed(position_ids)         if t...

[View in documentation](modeling_openai.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ...(config.n_layer)])          self.register_buffer("position_ids", torch.arange(config.n_positions), persistent=Fa...

[View in documentation](modeling_openai.py_docs.md)

### `positions_embed`

Occurrences: 2

Context: ...ng(config.vocab_size, config.n_embd)         self.positions_embed = nn.Embedding(config.n_positions, config.n_embd)...

[View in documentation](modeling_openai.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_openai.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...ransformer_outputs.attentions,         )      def prepare_inputs_for_generation(self, input_ids: torch.LongTensor, **kwargs) -> d...

[View in documentation](modeling_openai.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_openai.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import Conv1D from ...utils import (     ModelOut...

[View in documentation](modeling_openai.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...e by config.n_head {config.n_head}")         self.register_buffer(             "bias",             torch.tril(torch...

[View in documentation](modeling_openai.py_docs.md)

### `resid_dropout`

Occurrences: 2

Context: ...pout = nn.Dropout(config.attn_pdrop)         self.resid_dropout = nn.Dropout(config.resid_pdrop)      def _attn(s...

[View in documentation](modeling_openai.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ...p)         self.resid_dropout = nn.Dropout(config.resid_pdrop)      def _attn(self, q, k, v, attention_mask=Non...

[View in documentation](modeling_openai.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...lary (we should train it also!)         >>> model.resize_token_embeddings(len(tokenizer))          >>> choices = ["Hello, m...

[View in documentation](modeling_openai.py_docs.md)

### `return_dict`

Occurrences: 26

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple[torc...

[View in documentation](modeling_openai.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...tates (`torch.FloatTensor` of shape `[batch_size, seq_len, hidden_size]`):                 The hidden state...

[View in documentation](modeling_openai.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ....FloatTensor` of shape `(batch_size, num_choices, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_openai.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...(self):         return self.tokens_embed      def set_input_embeddings(self, new_embeddings):         self.tokens_embed ...

[View in documentation](modeling_openai.py_docs.md)

### `shift_labels`

Occurrences: 2

Context: ...= lm_logits[..., :-1, :].contiguous()             shift_labels = labels[..., 1:].contiguous()             loss_f...

[View in documentation](modeling_openai.py_docs.md)

### `shift_logits`

Occurrences: 3

Context: ...w(-1))         if labels is not None:             shift_logits = lm_logits[..., :-1, :].contiguous()            ...

[View in documentation](modeling_openai.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_openai.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_openai.py_docs.md)

### `split_heads`

Occurrences: 4

Context: ...1),)         return x.view(*new_x_shape)      def split_heads(self, x, k=False):         new_x_shape = x.size()...

[View in documentation](modeling_openai.py_docs.md)

### `split_size`

Occurrences: 2

Context: ...         self.n_head = config.n_head         self.split_size = n_state         self.scale = scale          sel...

[View in documentation](modeling_openai.py_docs.md)

### `summary_activation`

Occurrences: 2

Context: ...herwise to `config.hidden_size`).             - **summary_activation** (`Optional[str]`) -- Set to `"tanh"` to add a t...

[View in documentation](modeling_openai.py_docs.md)

### `summary_first_dropout`

Occurrences: 4

Context: ...or `None` will add no activation.             - **summary_first_dropout** (`float`) -- Optional dropout probability befor...

[View in documentation](modeling_openai.py_docs.md)

### `summary_last_dropout`

Occurrences: 4

Context: ...re the projection and activation.             - **summary_last_dropout** (`float`)-- Optional dropout probability after ...

[View in documentation](modeling_openai.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 3

Context: ...tion after the vector extraction.             - **summary_proj_to_labels** (`bool`) -- If `True`, the projection outputs t...

[View in documentation](modeling_openai.py_docs.md)

### `summary_type`

Occurrences: 10

Context: ...for the default values it uses):              - **summary_type** (`str`) -- The method to use to make this summa...

[View in documentation](modeling_openai.py_docs.md)

### `summary_use_proj`

Occurrences: 3

Context: ...ed now, use multi-head attention              - **summary_use_proj** (`bool`) -- Add a projection after the vector e...

[View in documentation](modeling_openai.py_docs.md)

### `to_seq_length`

Occurrences: 2

Context: ... mask.             # Sizes are [batch_size, 1, 1, to_seq_length]             # So we can broadcast to [batch_size...

[View in documentation](modeling_openai.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_openai.py_docs.md)

### `token_type_embeds`

Occurrences: 3

Context: ...ids.view(-1, token_type_ids.size(-1))             token_type_embeds = self.tokens_embed(token_type_ids)         else:...

[View in documentation](modeling_openai.py_docs.md)

### `token_type_ids`

Occurrences: 15

Context: ...mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_openai.py_docs.md)

### `tokens_embed`

Occurrences: 7

Context: ...):         super().__init__(config)          self.tokens_embed = nn.Embedding(config.vocab_size, config.n_embd) ...

[View in documentation](modeling_openai.py_docs.md)

### `torch`

Occurrences: 72

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_openai.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_openai.py_docs.md)

### `transformer_outputs`

Occurrences: 15

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_openai.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...utputs[1:]         return outputs   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with X...

[View in documentation](modeling_openai.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMSequenceSummary`

Occurrences: 1

Context: ...utputs[1:]         return outputs   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->OpenAIGPT class OpenAIGPTSequenceSummar...

[View in documentation](modeling_openai.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_openai.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ... Forward ALL kwargs that are uninitialized (e.g. `use_cache`).         for key, value in kwargs.items():     ...

[View in documentation](modeling_openai.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_openai.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...(batch_size, num_choices, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_openai.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_openai.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...       last_non_pad_token = -1             logger.warning_once(                 f"{self.__class__.__name__} will...

[View in documentation](modeling_openai.py_docs.md)

### `when`

Occurrences: 4

Context: ...loatTensor` of shape `(1,)`, *optional*, returned when `labels` is provided):         Language modeling ...

[View in documentation](modeling_openai.py_docs.md)

