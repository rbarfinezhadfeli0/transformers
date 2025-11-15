# Keywords: modeling_ctrl.py

**File**: `src/transformers/models/ctrl/modeling_ctrl.py`
**Keywords extracted**: 137

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 8

Context: ...   ```python         >>> from transformers import AutoTokenizer, CTRLModel         >>> import torch          >>> ...

[View in documentation](modeling_ctrl.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...cache_utils i...

[View in documentation](modeling_ctrl.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutput...

[View in documentation](modeling_ctrl.py_docs.md)

### `CTRLConfig`

Occurrences: 2

Context: ...g,     logging, ) from .configuration_ctrl import CTRLConfig   logger = logging.get_logger(__name__)   def ang...

[View in documentation](modeling_ctrl.py_docs.md)

### `CTRLForSequenceClassification`

Occurrences: 9

Context: ... classification head on top (linear layer).     [`CTRLForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_ctrl.py_docs.md)

### `CTRLLMHeadModel`

Occurrences: 4

Context: ...ied to the input     embeddings).     """ ) class CTRLLMHeadModel(CTRLPreTrainedModel, GenerationMixin):     _tied_...

[View in documentation](modeling_ctrl.py_docs.md)

### `CTRLModel`

Occurrences: 7

Context: ...el_prefix = "transformer"   @auto_docstring class CTRLModel(CTRLPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_ctrl.py_docs.md)

### `CTRLPreTrainedModel`

Occurrences: 5

Context: ...:]         return outputs   @auto_docstring class CTRLPreTrainedModel(PreTrainedModel):     config: CTRLConfig     base...

[View in documentation](modeling_ctrl.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...sEntropyLoss, MSELoss  from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_ctrl.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...cache_utils import Cache, Dynam...

[View in documentation](modeling_ctrl.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...yLoss, MSELoss  from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_ctrl.py_docs.md)

### `EncoderLayer`

Occurrences: 2

Context: ... nn.ReLU(), nn.Linear(dff, d_model_size))   class EncoderLayer(nn.Module):     def __init__(self, d_model_size, ...

[View in documentation](modeling_ctrl.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...e] = None,         attention_mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_ctrl.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_ctrl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 Salesforce and HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modeling_ctrl.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...(d_model_size, dff)          self.layernorm1 = nn.LayerNorm(d_model_size, eps=1e-6)         self.layernorm2 =...

[View in documentation](modeling_ctrl.py_docs.md)

### `LongTensor`

Occurrences: 13

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_ctrl.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList(             [                 EncoderLayer(confi...

[View in documentation](modeling_ctrl.py_docs.md)

### `MultiHeadAttention`

Occurrences: 2

Context: ... v)      return output, attention_weights   class MultiHeadAttention(nn.Module):     def __init__(self, d_model_size, ...

[View in documentation](modeling_ctrl.py_docs.md)

### `Optional`

Occurrences: 35

Context: ...se. """PyTorch CTRL model."""  from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_ctrl.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...nceClassifierOutput from ...modeling_utils import PreTrainedModel from ...utils import (     auto_docstring,     lo...

[View in documentation](modeling_ctrl.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch CTRL model."""  from typing import Optional, Unio...

[View in documentation](modeling_ctrl.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ... BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_ctrl.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... and inputs_embeds is not None:             raise ValueError("You cannot specify both input_ids and inputs_emb...

[View in documentation](modeling_ctrl.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...ts   class MultiHeadAttention(nn.Module):     def __init__(self, d_model_size, num_heads, layer_idx=None):  ...

[View in documentation](modeling_ctrl.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         for i...

[View in documentation](modeling_ctrl.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...den_states = self.dropout(hidden_states)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_ctrl.py_docs.md)

### `angle_defn`

Occurrences: 2

Context: ...fig   logger = logging.get_logger(__name__)   def angle_defn(pos, i, d_model_size):     angle_rates = 1 / torc...

[View in documentation](modeling_ctrl.py_docs.md)

### `angle_rads`

Occurrences: 3

Context: ...inusoidal pattern for the positional encoding     angle_rads = angle_defn(         torch.arange(position, dtyp...

[View in documentation](modeling_ctrl.py_docs.md)

### `angle_rates`

Occurrences: 2

Context: ...me__)   def angle_defn(pos, i, d_model_size):     angle_rates = 1 / torch.pow(10000, (2 * (i // 2)) / d_model_s...

[View in documentation](modeling_ctrl.py_docs.md)

### `attention_mask`

Occurrences: 28

Context: ...  def scaled_dot_product_attention(q, k, v, mask, attention_mask=None):     # calculate attention     matmul_qk = ...

[View in documentation](modeling_ctrl.py_docs.md)

### `attention_weights`

Occurrences: 3

Context: ...s = scaled_attention_logits + attention_mask      attention_weights = torch.softmax(scaled_attention_logits, dim=-1) ...

[View in documentation](modeling_ctrl.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ... cache_position=cache_position,         )         attn_output = attn_outputs[0]         attn_output = self.drop...

[View in documentation](modeling_ctrl.py_docs.md)

### `attn_outputs`

Occurrences: 3

Context: ...   ):         normed = self.layernorm1(x)         attn_outputs = self.multi_head_attention(             normed, ...

[View in documentation](modeling_ctrl.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...import PreTrainedModel from ...utils import (     auto_docstring,     logging, ) from .configuration_ctrl import C...

[View in documentation](modeling_ctrl.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: CTRLConfig     base_model_prefix = "transformer"   @auto_docstring class CTRLModel...

[View in documentation](modeling_ctrl.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s["input_ids"])         >>> sequences = tokenizer.batch_decode(sequence_ids)         >>> sequences         ['Wik...

[View in documentation](modeling_ctrl.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ... d_model_size)      def split_into_heads(self, x, batch_size):         x = x.reshape(batch_size, -1, self.num_...

[View in documentation](modeling_ctrl.py_docs.md)

### `cache_position`

Occurrences: 12

Context: ...e=False,         output_attentions=False,         cache_position=None,     ):         batch_size = q.shape[0]     ...

[View in documentation](modeling_ctrl.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ithLogitsLoss, CrossEntropyLoss, MSELoss  from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_ctrl.py_docs.md)

### `configuration_ctrl`

Occurrences: 1

Context: ...import (     auto_docstring,     logging, ) from .configuration_ctrl import CTRLConfig   logger = logging.get_logger(_...

[View in documentation](modeling_ctrl.py_docs.md)

### `control_codes`

Occurrences: 4

Context: ...ert inputs["input_ids"][0, 0].item() in tokenizer.control_codes.values()          >>> outputs = model(**inputs)  ...

[View in documentation](modeling_ctrl.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...=all_attentions,         )   @auto_docstring(     custom_intro="""     The CTRL Model transformer with a languag...

[View in documentation](modeling_ctrl.py_docs.md)

### `d_model_size`

Occurrences: 30

Context: ...ing.get_logger(__name__)   def angle_defn(pos, i, d_model_size):     angle_rates = 1 / torch.pow(10000, (2 * (i ...

[View in documentation](modeling_ctrl.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ...n_embd)          self.dropout = nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList(             [   ...

[View in documentation](modeling_ctrl.py_docs.md)

### `ffn_output`

Occurrences: 4

Context: ...put          out2 = self.layernorm2(out1)         ffn_output = self.ffn(out2)         ffn_output = self.dropou...

[View in documentation](modeling_ctrl.py_docs.md)

### `forward`

Occurrences: 6

Context: ...)         return x.permute([0, 2, 1, 3])      def forward(         self,         v,         k,         q,  ...

[View in documentation](modeling_ctrl.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("Salesforce/ctrl")         >>> model = CTRLModel....

[View in documentation](modeling_ctrl.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... # So we can broadcast to [batch_size, num_heads, from_seq_length, to_seq_length]             # this attention mask...

[View in documentation](modeling_ctrl.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.w      def set_input_e...

[View in documentation](modeling_ctrl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_ctrl import CTRLConfig   logger = logging.get_logger(__name__)   def angle_defn(pos, i, d_model_size):...

[View in documentation](modeling_ctrl.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...lf.config)          past_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_ctrl.py_docs.md)

### `hidden_states`

Occurrences: 20

Context: ...eds = self.pos_encoding[position_ids, :]          hidden_states = inputs_embeds + pos_embeds + token_type_embeds ...

[View in documentation](modeling_ctrl.py_docs.md)

### `input_ids`

Occurrences: 38

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_ctrl.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...ntion_mask(input_ids, attention_mask)             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_ctrl.py_docs.md)

### `inputs_embeds`

Occurrences: 24

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_ctrl.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ... working properly          # only last tokens for inputs_ids if past is defined in kwargs         if past_key_...

[View in documentation](modeling_ctrl.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...inputs)          >>> last_hidden_states = outputs.last_hidden_state         >>> list(last_hidden_states.shape)       ...

[View in documentation](modeling_ctrl.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...       >>> outputs = model(**inputs)          >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_ctrl.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_ctrl.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...:     def __init__(self, d_model_size, num_heads, layer_idx=None):         super().__init__()         self.nu...

[View in documentation](modeling_ctrl.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 1

Context: ...ayernorm = nn.LayerNorm(config.n_embd, eps=config.layer_norm_epsilon)          # Initialize weights and apply final pr...

[View in documentation](modeling_ctrl.py_docs.md)

### `layer_past`

Occurrences: 7

Context: ...   v,         k,         q,         mask,         layer_past=None,         attention_mask=None,         use_ca...

[View in documentation](modeling_ctrl.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.w.weight"}      def __init_...

[View in documentation](modeling_ctrl.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_ctrl.py_docs.md)

### `loss_fct`

Occurrences: 7

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_ctrl.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_ctrl.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...ython         >>> import torch          >>> torch.manual_seed(42)  # doctest: +IGNORE_RESULT         >>> # To t...

[View in documentation](modeling_ctrl.py_docs.md)

### `matmul_qk`

Occurrences: 2

Context: ...tention_mask=None):     # calculate attention     matmul_qk = torch.matmul(q, k.permute(0, 1, 3, 2))      dk ...

[View in documentation](modeling_ctrl.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ds = input_ids[:, remove_prefix_length:]          model_inputs = {"input_ids": input_ids, "past_key_values": pas...

[View in documentation](modeling_ctrl.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_ctrl.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...MOutputWithPast, SequenceClassifierOutput from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_ctrl.py_docs.md)

### `multi_head_attention`

Occurrences: 2

Context: ...x=None):         super().__init__()          self.multi_head_attention = MultiHeadAttention(d_model_size, num_heads, lay...

[View in documentation](modeling_ctrl.py_docs.md)

### `multi_label_classification`

Occurrences: 3

Context: ...         ...     "Salesforce/ctrl", problem_type="multi_label_classification"         ... )          >>> # CTRL was trained wi...

[View in documentation](modeling_ctrl.py_docs.md)

### `n_embd`

Occurrences: 6

Context: ...nit__(config)          self.d_model_size = config.n_embd         self.num_layers = config.n_layer         ...

[View in documentation](modeling_ctrl.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...               EncoderLayer(config.n_embd, config.n_head, config.dff, config.resid_pdrop, layer_idx=i)    ...

[View in documentation](modeling_ctrl.py_docs.md)

### `n_layer`

Occurrences: 2

Context: ... = config.n_embd         self.num_layers = config.n_layer          self.pos_encoding = positional_encoding(...

[View in documentation](modeling_ctrl.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...   self.pos_encoding = positional_encoding(config.n_positions, self.d_model_size, torch.float)          self.w ...

[View in documentation](modeling_ctrl.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...return self.w      def set_input_embeddings(self, new_embeddings):         self.w = new_embeddings      @auto_docs...

[View in documentation](modeling_ctrl.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...er.control_codes.values()          >>> with torch.no_grad():         ...     logits = model(**inputs).logit...

[View in documentation](modeling_ctrl.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_ctrl.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...ional.one_hot(torch.tensor([predicted_class_id]), num_classes=num_labels).to(         ...     torch.float      ...

[View in documentation](modeling_ctrl.py_docs.md)

### `num_heads`

Occurrences: 8

Context: ...(nn.Module):     def __init__(self, d_model_size, num_heads, layer_idx=None):         super().__init__()     ...

[View in documentation](modeling_ctrl.py_docs.md)

### `num_labels`

Occurrences: 24

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.transformer = CT...

[View in documentation](modeling_ctrl.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...   self.d_model_size = config.n_embd         self.num_layers = config.n_layer          self.pos_encoding = pos...

[View in documentation](modeling_ctrl.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...l."""  from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_ctrl.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...d2label)         >>> labels = torch.nn.functional.one_hot(torch.tensor([predicted_class_id]), num_classes=n...

[View in documentation](modeling_ctrl.py_docs.md)

### `original_size_attention`

Occurrences: 2

Context: ...te([0, 2, 1, 3])         attn = output[1]         original_size_attention = scaled_attention.reshape(batch_size, -1, self.d...

[View in documentation](modeling_ctrl.py_docs.md)

### `output_attentions`

Occurrences: 19

Context: ...ntion_mask=None,         use_cache=False,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_ctrl.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_ctrl.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...to know the position of the last     token. If a `pad_token_id` is defined in the configuration, it finds the la...

[View in documentation](modeling_ctrl.py_docs.md)

### `past_key_values`

Occurrences: 22

Context: ...t_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_ctrl.py_docs.md)

### `past_length`

Occurrences: 8

Context: ...alues = DynamicCache(config=self.config)          past_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_ctrl.py_docs.md)

### `point_wise_feed_forward_network`

Occurrences: 2

Context: ...size_attention)         return output, attn   def point_wise_feed_forward_network(d_model_size, dff):     return nn.Sequential(nn.L...

[View in documentation](modeling_ctrl.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_ctrl.py_docs.md)

### `pos_embeds`

Occurrences: 2

Context: ...s_encoding = self.pos_encoding.to(device)         pos_embeds = self.pos_encoding[position_ids, :]          hid...

[View in documentation](modeling_ctrl.py_docs.md)

### `pos_encoding`

Occurrences: 7

Context: ...    cosines = torch.cos(angle_rads[:, 1::2])      pos_encoding = torch.cat([sines, cosines], dim=-1)     return ...

[View in documentation](modeling_ctrl.py_docs.md)

### `position_ids`

Occurrences: 12

Context: ...e_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_ctrl.py_docs.md)

### `positional_encoding`

Occurrences: 2

Context: ... d_model_size)     return pos * angle_rates   def positional_encoding(position, d_model_size, dtype):     # create the ...

[View in documentation](modeling_ctrl.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_ctrl.py_docs.md)

### `predicted_class_id`

Occurrences: 5

Context: ...     logits = model(**inputs).logits          >>> predicted_class_id = logits.argmax().item()         >>> model.config...

[View in documentation](modeling_ctrl.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...ransformer_outputs.attentions,         )      def prepare_inputs_for_generation(self, input_ids, past_key_values=None, use_cache=...

[View in documentation](modeling_ctrl.py_docs.md)

### `problem_type`

Occurrences: 8

Context: ...om_pretrained(         ...     "Salesforce/ctrl", problem_type="multi_label_classification"         ... )       ...

[View in documentation](modeling_ctrl.py_docs.md)

### `remove_prefix_length`

Occurrences: 3

Context: ...input_ids.shape[1] > past_length:                 remove_prefix_length = past_length             else:                 #...

[View in documentation](modeling_ctrl.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ...(config.n_embd, config.n_head, config.dff, config.resid_pdrop, layer_idx=i)                 for i in range(conf...

[View in documentation](modeling_ctrl.py_docs.md)

### `return_dict`

Occurrences: 19

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_ctrl.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ... >>> inputs = tokenizer("Opinion My dog is cute", return_tensors="pt")         >>> assert inputs["input_ids"][0, 0...

[View in documentation](modeling_ctrl.py_docs.md)

### `scaled_attention`

Occurrences: 2

Context: ..._attention(q, k, v, mask, attention_mask)         scaled_attention = output[0].permute([0, 2, 1, 3])         attn = ...

[View in documentation](modeling_ctrl.py_docs.md)

### `scaled_attention_logits`

Occurrences: 7

Context: ... k.permute(0, 1, 3, 2))      dk = k.shape[-1]     scaled_attention_logits = matmul_qk / np.sqrt(dk)      if mask is not Non...

[View in documentation](modeling_ctrl.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 2

Context: ..., cosines], dim=-1)     return pos_encoding   def scaled_dot_product_attention(q, k, v, mask, attention_mask=None):     # calcul...

[View in documentation](modeling_ctrl.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...) if len(input_ids.shape)<2 else embedded         seq_len = input_shape[-1]         mask = torch.triu(torch...

[View in documentation](modeling_ctrl.py_docs.md)

### `sequence_ids`

Occurrences: 2

Context: ... in tokenizer.control_codes.values()          >>> sequence_ids = model.generate(inputs["input_ids"])         >>>...

[View in documentation](modeling_ctrl.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for language m...

[View in documentation](modeling_ctrl.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ..._embeddings(self):         return self.w      def set_input_embeddings(self, new_embeddings):         self.w = new_embed...

[View in documentation](modeling_ctrl.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_ctrl.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_ctrl.py_docs.md)

### `split_into_heads`

Occurrences: 4

Context: ... = nn.Linear(d_model_size, d_model_size)      def split_into_heads(self, x, batch_size):         x = x.reshape(batch...

[View in documentation](modeling_ctrl.py_docs.md)

### `to_seq_length`

Occurrences: 2

Context: ... mask.             # Sizes are [batch_size, 1, 1, to_seq_length]             # So we can broadcast to [batch_size...

[View in documentation](modeling_ctrl.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_ctrl.py_docs.md)

### `token_type_embeds`

Occurrences: 4

Context: ...en_type_ids.view(-1, input_shape[-1])             token_type_embeds = self.w(token_type_ids)             token_type_e...

[View in documentation](modeling_ctrl.py_docs.md)

### `token_type_ids`

Occurrences: 13

Context: ...mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_ctrl.py_docs.md)

### `torch`

Occurrences: 63

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_ctrl.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...umpy as np import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_ctrl.py_docs.md)

### `transformer_outputs`

Occurrences: 11

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_ctrl.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, CTRLModel         >>> impor...

[View in documentation](modeling_ctrl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nder the License. """PyTorch CTRL model."""  from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_ctrl.py_docs.md)

### `use_cache`

Occurrences: 22

Context: ...r_past=None,         attention_mask=None,         use_cache=False,         output_attentions=False,         c...

[View in documentation](modeling_ctrl.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_ctrl.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...orch.float)          self.w = nn.Embedding(config.vocab_size, config.n_embd)          self.dropout = nn.Dropou...

[View in documentation](modeling_ctrl.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_ctrl.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...       last_non_pad_token = -1             logger.warning_once(                 f"{self.__class__.__name__} will...

[View in documentation](modeling_ctrl.py_docs.md)

