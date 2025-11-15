# Keywords: modeling_opt.py

**File**: `src/transformers/models/opt/modeling_opt.py`
**Keywords extracted**: 225

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_opt.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...erOutputWithPast, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_opt.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_opt.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_opt.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_opt.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 6

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalLMOutputWithPast,     QuestionAnswerin...

[View in documentation](modeling_opt.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_opt.py_docs.md)

### `Cache`

Occurrences: 13

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_opt.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...yTorch OPT model."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_opt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modeling_opt.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_opt.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 4

Context: ...ter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_opt.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_opt.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_opt.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_opt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2022 The Fairseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_opt.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...ayer in enumerate(self.layers):             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_opt.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...function]          self.self_attn_layer_norm = nn.LayerNorm(             self.embed_dim, elementwise_affine=c...

[View in documentation](modeling_opt.py_docs.md)

### `LongTensor`

Occurrences: 23

Context: ...ward(         self,         attention_mask: torch.LongTensor,         past_key_values_length: int = 0,        ...

[View in documentation](modeling_opt.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.             position_...

[View in documentation](modeling_opt.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...final_layer_norm = None          self.layers = nn.ModuleList([OPTDecoderLayer(config, layer_idx=i) for i in ra...

[View in documentation](modeling_opt.py_docs.md)

### `OPTAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class OPTAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_opt.py_docs.md)

### `OPTConfig`

Occurrences: 9

Context: ...available, logging from .configuration_opt import OPTConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_opt.py_docs.md)

### `OPTDecoder`

Occurrences: 2

Context: ... = True     _can_compile_fullgraph = True   class OPTDecoder(OPTPreTrainedModel):     """     Transformer deco...

[View in documentation](modeling_opt.py_docs.md)

### `OPTDecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class OPTDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_opt.py_docs.md)

### `OPTForCausalLM`

Occurrences: 4

Context: ...ons=decoder_outputs.attentions,         )   class OPTForCausalLM(OPTPreTrainedModel, GenerationMixin):     _tied_w...

[View in documentation](modeling_opt.py_docs.md)

### `OPTForQuestionAnswering`

Occurrences: 5

Context: ...oder.embed_tokens = value   @auto_docstring class OPTForQuestionAnswering(OPTPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_opt.py_docs.md)

### `OPTForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`OPTForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_opt.py_docs.md)

### `OPTLearnedPositionalEmbedding`

Occurrences: 2

Context: ...k   logger = logging.get_logger(__name__)   class OPTLearnedPositionalEmbedding(nn.Embedding):     """     This module learns pos...

[View in documentation](modeling_opt.py_docs.md)

### `OPTModel`

Occurrences: 5

Context: ...all_self_attns,         )   @auto_docstring class OPTModel(OPTPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_opt.py_docs.md)

### `OPTPreTrainedModel`

Occurrences: 7

Context: ...)          return outputs   @auto_docstring class OPTPreTrainedModel(PreTrainedModel):     config: OPTConfig     base_...

[View in documentation](modeling_opt.py_docs.md)

### `Optional`

Occurrences: 69

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_opt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_opt.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_opt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch OPT model."""  from collections.abc import Callab...

[View in documentation](modeling_opt.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...elOutputWithPast,     CausalLMOutputWithPast,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast, ) from ......

[View in documentation](modeling_opt.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...utWithPast,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_opt.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_...

[View in documentation](modeling_opt.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_opt.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...f.num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_opt.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...ings up to a fixed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):  ...

[View in documentation](modeling_opt.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_opt.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ... transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_opt.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]          sel...

[View in documentation](modeling_opt.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]          self.self_attn_layer_norm = nn.LayerNor...

[View in documentation](modeling_opt.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ..._embeds.device)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_opt.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_opt.py_docs.md)

### `answer_end_index`

Occurrences: 2

Context: ...index = outputs.start_logits.argmax()         >>> answer_end_index = outputs.end_logits.argmax()          >>> answer...

[View in documentation](modeling_opt.py_docs.md)

### `answer_offset`

Occurrences: 3

Context: ..._index = outputs.end_logits.argmax()          >>> answer_offset = len(tokenizer(question)[0])          >>> predic...

[View in documentation](modeling_opt.py_docs.md)

### `answer_start_index`

Occurrences: 2

Context: ...   ...     outputs = model(**inputs)          >>> answer_start_index = outputs.start_logits.argmax()         >>> answe...

[View in documentation](modeling_opt.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...num_attention_heads         self.dropout = config.attention_dropout         self.enable_bias = config.enable_bias    ...

[View in documentation](modeling_opt.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...position": cache_position}             )          attention_interface: Callable = eager_attention_forward          if s...

[View in documentation](modeling_opt.py_docs.md)

### `attention_mask`

Occurrences: 56

Context: ...ding_dim)      def forward(         self,         attention_mask: torch.LongTensor,         past_key_values_length...

[View in documentation](modeling_opt.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_opt.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_opt.py_docs.md)

### `attn_weights`

Occurrences: 12

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(-1, -2)) * sc...

[View in documentation](modeling_opt.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, ...

[View in documentation](modeling_opt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: OPTConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_opt.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_opt.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...       cache_position=cache_position,             batch_size=input_tensor.shape[0],         )          if (   ...

[View in documentation](modeling_opt.py_docs.md)

### `cache_position`

Occurrences: 29

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modeling_opt.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...SELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_opt.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from .conf...

[View in documentation](modeling_opt.py_docs.md)

### `causal_mask`

Occurrences: 21

Context: ... 2D, we generate a causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cac...

[View in documentation](modeling_opt.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_opt.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...under the License. """PyTorch OPT model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_opt.py_docs.md)

### `configuration_opt`

Occurrences: 1

Context: ...uple, is_torch_flex_attn_available, logging from .configuration_opt import OPTConfig   if is_torch_flex_attn_availabl...

[View in documentation](modeling_opt.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The OPT Model transformer with a sequence...

[View in documentation](modeling_opt.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_opt.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...turn_dict          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_opt.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_opt.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_opt.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_opt.py_docs.md)

### `decoder_outputs`

Occurrences: 5

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=input_ids, ...

[View in documentation](modeling_opt.py_docs.md)

### `do_layer_norm_before`

Occurrences: 7

Context: ...config=config, layer_idx=layer_idx)          self.do_layer_norm_before = config.do_layer_norm_before         self.dropou...

[View in documentation](modeling_opt.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...,)              if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_opt.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...d from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_opt.py_docs.md)

### `elementwise_affine`

Occurrences: 3

Context: ..._norm = nn.LayerNorm(             self.embed_dim, elementwise_affine=config.layer_norm_elementwise_affine         )   ...

[View in documentation](modeling_opt.py_docs.md)

### `embed_dim`

Occurrences: 20

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_opt.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...rd_embed_proj_dim, self.padding_idx)         self.embed_positions = OPTLearnedPositionalEmbedding(config.max_positi...

[View in documentation](modeling_opt.py_docs.md)

### `embed_tokens`

Occurrences: 11

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.word_emb...

[View in documentation](modeling_opt.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int):         # OPT is set up so that if padding...

[View in documentation](modeling_opt.py_docs.md)

### `enable_bias`

Occurrences: 8

Context: ...f.dropout = config.attention_dropout         self.enable_bias = config.enable_bias         self.layer_idx = lay...

[View in documentation](modeling_opt.py_docs.md)

### `end_logits`

Occurrences: 8

Context: ...s.argmax()         >>> answer_end_index = outputs.end_logits.argmax()          >>> answer_offset = len(tokeniz...

[View in documentation](modeling_opt.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_opt.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         use_c...

[View in documentation](modeling_opt.py_docs.md)

### `ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.ffn_dim, bias=config.enable_bias)         self.fc2 = nn.L...

[View in documentation](modeling_opt.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_opt.py_docs.md)

### `final_layer_norm`

Occurrences: 7

Context: ....embed_dim, bias=config.enable_bias)         self.final_layer_norm = nn.LayerNorm(self.embed_dim, elementwise_affine...

[View in documentation](modeling_opt.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_opt.py_docs.md)

### `forward`

Occurrences: 12

Context: ...embeddings + self.offset, embedding_dim)      def forward(         self,         attention_mask: torch.Long...

[View in documentation](modeling_opt.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...PTForCausalLM          >>> model = OPTForCausalLM.from_pretrained("facebook/opt-350m")         >>> tokenizer = Auto...

[View in documentation](modeling_opt.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_opt.py_docs.md)

### `get_decoder`

Occurrences: 1

Context: ...r):         self.model.decoder = decoder      def get_decoder(self):         return self.model.decoder      @ca...

[View in documentation](modeling_opt.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.decoder.embed_tokens  ...

[View in documentation](modeling_opt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   class OPTLearnedPositionalEmbedding(n...

[View in documentation](modeling_opt.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_opt.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ... mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0         u...

[View in documentation](modeling_opt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...n range(config.num_hidden_layers)])          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_opt.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...creating this class."             )          self.head_dim = self.embed_dim // self.num_heads         self.i...

[View in documentation](modeling_opt.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...f.config = config         self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_hea...

[View in documentation](modeling_opt.py_docs.md)

### `hidden_states`

Occurrences: 65

Context: ...ble_bias)      def forward(         self,         hidden_states: torch.Tensor,         past_key_values: Optional[...

[View in documentation](modeling_opt.py_docs.md)

### `hidden_states_shape`

Occurrences: 2

Context: ...hidden_states)          # Fully Connected         hidden_states_shape = hidden_states.shape         hidden_states = hid...

[View in documentation](modeling_opt.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ....device)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_opt.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_opt.py_docs.md)

### `input_ids`

Occurrences: 30

Context: ...turn_tuple     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_opt.py_docs.md)

### `input_ids_shape`

Occurrences: 1

Context: ...onal[torch.LongTensor] = None,     ):         """`input_ids_shape` is expected to be [bsz x seqlen]."""          if...

[View in documentation](modeling_opt.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_opt.py_docs.md)

### `inputs_embeds`

Occurrences: 33

Context: ...(                 attention_mask,                 inputs_embeds=input_tensor,                 past_key_values_len...

[View in documentation](modeling_opt.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...m = self.embed_dim // self.num_heads         self.is_causal = True          if (self.head_dim * self.num_head...

[View in documentation](modeling_opt.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_opt.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...sformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from .configuration_opt import OPTConfig...

[View in documentation](modeling_opt.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_opt.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ... self.scaling = self.head_dim**-0.5          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_opt.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...um_heads, self.head_dim).transpose(1, 2)          key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modeling_opt.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_opt.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  Contains pre-computed hidden-s...

[View in documentation](modeling_opt.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_opt.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_opt.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ...         self,         config: OPTConfig,         layer_idx: Optional[int] = None,         **kwargs,     ):  ...

[View in documentation](modeling_opt.py_docs.md)

### `layer_norm_elementwise_affine`

Occurrences: 3

Context: ...        self.embed_dim, elementwise_affine=config.layer_norm_elementwise_affine         )         self.fc1 = nn.Linear(self.embed...

[View in documentation](modeling_opt.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...erdrop:                     continue              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_opt.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.decoder.embed_tokens.weight"}    ...

[View in documentation](modeling_opt.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_opt.py_docs.md)

### `loss_fct`

Occurrences: 10

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_opt.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_opt.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   class O...

[View in documentation](modeling_opt.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...ering         >>> import torch          >>> torch.manual_seed(4)  # doctest: +IGNORE_RESULT         >>> tokeniz...

[View in documentation](modeling_opt.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_opt.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_opt.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_opt.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...ken_id         self.max_target_positions = config.max_position_embeddings         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_opt.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_target_positions = config.max_position_embeddings         self.voc...

[View in documentation](modeling_opt.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_opt.py_docs.md)

### `model`

Occurrences: 26

Context: ...d # limitations under the License. """PyTorch OPT model."""  from collections.abc import Callable from ty...

[View in documentation](modeling_opt.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_fl...

[View in documentation](modeling_opt.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_opt.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...nit()      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_opt.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_opt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalL...

[View in documentation](modeling_opt.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...ffset)   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_opt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...,     SequenceClassifierOutputWithPast, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_opt.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_opt.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...Selected in the range `[0,                 config.n_positions - 1]`. for padding use -1.                  [What...

[View in documentation](modeling_opt.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...text, return_tensors="pt")         >>> with torch.no_grad():         ...     outputs = model(**inputs)     ...

[View in documentation](modeling_opt.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_opt.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.dropout = config.attention_dropout  ...

[View in documentation](modeling_opt.py_docs.md)

### `num_embeddings`

Occurrences: 3

Context: ...xed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):         # OPT is set u...

[View in documentation](modeling_opt.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.dropout...

[View in documentation](modeling_opt.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.num_hidden_layers* layers. Each layer is a [`OPTDecoderLayer`]     ...

[View in documentation](modeling_opt.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.model = OPTModel...

[View in documentation](modeling_opt.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...lf.embed_dim, bias=self.enable_bias)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_opt.py_docs.md)

### `output_attentions`

Occurrences: 41

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_opt.py_docs.md)

### `output_hidden_states`

Occurrences: 29

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_opt.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...onfig.layerdrop         self.padding_idx = config.pad_token_id         self.max_target_positions = config.max_po...

[View in documentation](modeling_opt.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ...ing_dim: int):         # OPT is set up so that if padding_idx is specified then offset the embedding ids by 2  ...

[View in documentation](modeling_opt.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_opt.py_docs.md)

### `past_key_values`

Occurrences: 47

Context: ...elf,         hidden_states: torch.Tensor,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_opt.py_docs.md)

### `past_key_values_length`

Occurrences: 4

Context: ...        attention_mask: torch.LongTensor,         past_key_values_length: int = 0,         position_ids: Optional[torch.Lo...

[View in documentation](modeling_opt.py_docs.md)

### `past_seen_tokens`

Occurrences: 10

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_opt.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_opt.py_docs.md)

### `pos_embeds`

Occurrences: 2

Context: ...ids = position_ids[:, past_seen_tokens:]          pos_embeds = self.embed_positions(attention_mask, past_seen_...

[View in documentation](modeling_opt.py_docs.md)

### `position_ids`

Occurrences: 37

Context: ...         past_key_values_length: int = 0,         position_ids: Optional[torch.LongTensor] = None,     ):       ...

[View in documentation](modeling_opt.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      # Copied from transformers.models.gptj.mod...

[View in documentation](modeling_opt.py_docs.md)

### `predict_answer_tokens`

Occurrences: 2

Context: ...offset = len(tokenizer(question)[0])          >>> predict_answer_tokens = inputs.input_ids[         ...     0, answer_off...

[View in documentation](modeling_opt.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_opt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_opt.py_docs.md)

### `project_in`

Occurrences: 4

Context: ..._proj_dim != config.hidden_size:             self.project_in = nn.Linear(config.word_embed_proj_dim, config.hi...

[View in documentation](modeling_opt.py_docs.md)

### `project_out`

Occurrences: 4

Context: ..._proj_dim != config.hidden_size:             self.project_out = nn.Linear(config.hidden_size, config.word_embed...

[View in documentation](modeling_opt.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...lf.embed_dim, bias=self.enable_bias)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_opt.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...       self.model = OPTModel(config)         self.qa_outputs = nn.Linear(config.word_embed_proj_dim, 2)       ...

[View in documentation](modeling_opt.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_opt.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...caling (1.0) in the attention call below.         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_opt.py_docs.md)

### `return_dict`

Occurrences: 29

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         position_ids: Opt...

[View in documentation](modeling_opt.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_opt.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_opt.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...self.embed_dim = config.hidden_size          self.self_attn = OPTAttention(config=config, layer_idx=layer_idx...

[View in documentation](modeling_opt.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 3

Context: ... ACT2FN[config.activation_function]          self.self_attn_layer_norm = nn.LayerNorm(             self.embed_dim, eleme...

[View in documentation](modeling_opt.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_opt.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modeling_opt.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...)          if attention_mask is None:             seq_length = past_seen_tokens + inputs_embeds.shape[1]      ...

[View in documentation](modeling_opt.py_docs.md)

### `sequence_length`

Occurrences: 18

Context: ...    cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):                 Indices depicting...

[View in documentation](modeling_opt.py_docs.md)

### `set_decoder`

Occurrences: 1

Context: ... self.model.decoder.embed_tokens = value      def set_decoder(self, decoder):         self.model.decoder = deco...

[View in documentation](modeling_opt.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...        return self.decoder.embed_tokens      def set_input_embeddings(self, value):         self.decoder.embed_tokens =...

[View in documentation](modeling_opt.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_opt.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_opt.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_opt.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_opt.py_docs.md)

### `start_logits`

Occurrences: 9

Context: ...inputs)          >>> answer_start_index = outputs.start_logits.argmax()         >>> answer_end_index = outputs.e...

[View in documentation](modeling_opt.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_opt.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_opt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ig: OPTConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["OPTDecoderLayer"...

[View in documentation](modeling_opt.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_opt.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...put shape: Batch x Time x Channel"""         bsz, tgt_len, _ = hidden_states.size()          # Scaling is s...

[View in documentation](modeling_opt.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_opt.py_docs.md)

### `torch`

Occurrences: 94

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_opt.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_opt.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_opt.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_opt.py_docs.md)

### `transformer_outputs`

Occurrences: 11

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.model(             input_ids,             ...

[View in documentation](modeling_opt.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...rward(position_ids + self.offset)   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_for...

[View in documentation](modeling_opt.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_opt.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_opt.py_docs.md)

### `transformers.models.siglip.modeling_siglip.eager_attention_forward`

Occurrences: 1

Context: ...rward(position_ids + self.offset)   # Copied from transformers.models.siglip.modeling_siglip.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_opt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_opt.py_docs.md)

### `use_cache`

Occurrences: 32

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = False,         position_ids: Op...

[View in documentation](modeling_opt.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_opt.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_opt.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...lf.embed_dim, bias=self.enable_bias)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_opt.py_docs.md)

### `value_states`

Occurrences: 7

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)         key_states =...

[View in documentation](modeling_opt.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...ons = config.max_position_embeddings         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_opt.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_opt.py_docs.md)

### `word_embed_proj_dim`

Occurrences: 8

Context: ...d_tokens = nn.Embedding(config.vocab_size, config.word_embed_proj_dim, self.padding_idx)         self.embed_positions =...

[View in documentation](modeling_opt.py_docs.md)

