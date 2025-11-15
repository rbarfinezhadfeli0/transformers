# Keywords: modeling_audio_spectrogram_transformer.py

**File**: `src/transformers/models/audio_spectrogram_transformer/modeling_audio_spectrogram_transformer.py`
**Keywords extracted**: 148

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...nceClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTAttention`

Occurrences: 2

Context: ...vit.modeling_vit.ViTAttention with ViT->AST class ASTAttention(nn.Module):     def __init__(self, config: ASTCon...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTConfig`

Occurrences: 14

Context: ...onfiguration_audio_spectrogram_transformer import ASTConfig   logger = logging.get_logger(__name__)   class A...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTEmbeddings`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class ASTEmbeddings(nn.Module):     """     Construct the CLS token, ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTEncoder`

Occurrences: 2

Context: ...s.vit.modeling_vit.ViTEncoder with ViT->AST class ASTEncoder(nn.Module):     def __init__(self, config: ASTCon...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTForAudioClassification`

Occurrences: 2

Context: ...ike AudioSet, Speech Commands v2.     """ ) class ASTForAudioClassification(ASTPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTIntermediate`

Occurrences: 2

Context: ....modeling_vit.ViTIntermediate with ViT->AST class ASTIntermediate(nn.Module):     def __init__(self, config: ASTCon...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTLayer`

Occurrences: 4

Context: ...    """     The residual connection is defined in ASTLayer instead of here (as is the case with other models...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTMLPHead`

Occurrences: 2

Context: ...ence_output, pooler_output=pooled_output)   class ASTMLPHead(nn.Module):     def __init__(self, config: ASTCon...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTModel`

Occurrences: 3

Context: ...odule.distillation_token)   @auto_docstring class ASTModel(ASTPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTOutput`

Occurrences: 2

Context: ...ls.vit.modeling_vit.ViTOutput with ViT->AST class ASTOutput(nn.Module):     def __init__(self, config: ASTCon...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTPatchEmbeddings`

Occurrences: 3

Context: ...fig.hidden_size))         self.patch_embeddings = ASTPatchEmbeddings(config)          frequency_out_dimension, time_ou...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTPreTrainedModel`

Occurrences: 4

Context: ...dden_state=hidden_states)   @auto_docstring class ASTPreTrainedModel(PreTrainedModel):     config: ASTConfig     base_...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTSelfAttention`

Occurrences: 3

Context: ...modeling_vit.ViTSelfAttention with ViT->AST class ASTSelfAttention(nn.Module):     def __init__(self, config: ASTCon...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ASTSelfOutput`

Occurrences: 2

Context: ...it.modeling_vit.ViTSelfOutput with ViT->AST class ASTSelfOutput(nn.Module):     """     The residual connection i...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `AudioSet`

Occurrences: 1

Context: ... of the pooled     output) e.g. for datasets like AudioSet, Speech Commands v2.     """ ) class ASTForAudioC...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...To prepare the array into `input_features`, the [`AutoFeatureExtractor`] should be used for extracting the             m...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, SequenceClassifierOu...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 4

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, SequenceClassifierOutput from ...modeling_utils ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...rmer (AST) model."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...ooling:         r"""         input_values (`torch.FloatTensor` of shape `(batch_size, max_length, num_mel_bins)...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 MIT and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...Output(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...eatureExtractor.__call__`]         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([ASTLayer(config) for _ in range(config.num_hidde...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Audio Spectrogram Transformer (AST) model."""  fr...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...port BaseModelOutput, BaseModelOutputWithPooling, SequenceClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size {config.hidden...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `__init__`

Occurrences: 24

Context: ..., position and patch embeddings.     """      def __init__(self, config: ASTConfig) -> None:         super()...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...elfAttention,     }      @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...states).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...rm = self.layernorm_before(hidden_states)         attention_output = self.attention(hidden_states_norm)          # f...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `attention_probs`

Occurrences: 2

Context: ...fig._attn_implementation]          context_layer, attention_probs = attention_interface(             self,         ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...tion_head_size         self.dropout_prob = config.attention_probs_dropout_prob         self.scaling = self.attention_head_size**...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `attn_output`

Occurrences: 4

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `audio_spectrogram_transformer`

Occurrences: 3

Context: ...):     config: ASTConfig     base_model_prefix = "audio_spectrogram_transformer"     input_modalities = "audio"     main_input_na...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: ASTConfig     base_model_prefix = "audio_spectrogram_transformer"     input_modal...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...ut_values: torch.Tensor) -> torch.Tensor:         batch_size = input_values.shape[0]         embeddings = self...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_audio_spe...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_audio_spectrogram_transformer...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 2

Context: ...TConfig):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `cls_token`

Occurrences: 3

Context: ...-> None:         super().__init__()          self.cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `cls_tokens`

Occurrences: 2

Context: ...gs = self.patch_embeddings(input_values)          cls_tokens = self.cls_token.expand(batch_size, -1, -1)      ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...dio Spectrogram Transformer (AST) model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `configuration_audio_spectrogram_transformer`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_audio_spectrogram_transformer import ASTConfig   logger = logging.get_logger(__...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `context_layer`

Occurrences: 5

Context: ...CTIONS[self.config._attn_implementation]          context_layer, attention_probs = attention_interface(          ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...       return hidden_state   @auto_docstring(     custom_intro="""     Audio Spectrogram Transformer model with ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `distillation_token`

Occurrences: 3

Context: ...rch.zeros(1, 1, config.hidden_size))         self.distillation_token = nn.Parameter(torch.zeros(1, 1, config.hidden_si...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `distillation_tokens`

Occurrences: 2

Context: ...self.cls_token.expand(batch_size, -1, -1)         distillation_tokens = self.distillation_token.expand(batch_size, -1, ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...ion_heads * self.attention_head_size         self.dropout_prob = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify input_values")          embedding_output = self.embeddings(input_values)          encoder_...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...g_output = self.embeddings(input_values)          encoder_outputs: BaseModelOutput = self.encoder(embedding_output)...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `forward`

Occurrences: 12

Context: ...quency_out_dimension, time_out_dimension      def forward(self, input_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `frequency_out_dimension`

Occurrences: 4

Context: ..._embeddings = ASTPatchEmbeddings(config)          frequency_out_dimension, time_out_dimension = self.get_shape(config)     ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `frequency_stride`

Occurrences: 4

Context: ...onfig.num_mel_bins - config.patch_size) // config.frequency_stride + 1         time_out_dimension = (config.max_leng...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> ASTPatchEmbeddings:         return self....

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...m_transformer import ASTConfig   logger = logging.get_logger(__name__)   class ASTEmbeddings(nn.Module):     "...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `get_shape`

Occurrences: 2

Context: ...requency_out_dimension, time_out_dimension = self.get_shape(config)         num_patches = frequency_out_dimen...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(self, hidden_states: tor...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...n_size))         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.config = config      def get_shape(...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...cls_token = nn.Parameter(torch.zeros(1, 1, config.hidden_size))         self.distillation_token = nn.Parameter(...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `hidden_state`

Occurrences: 6

Context: ...els > 0 else nn.Identity()      def forward(self, hidden_state):         hidden_state = self.layernorm(hidden_st...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `hidden_states`

Occurrences: 42

Context: ...This class turns `input_values` into the initial `hidden_states` (patch embeddings) of shape `(batch_size,     se...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `hidden_states_norm`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         hidden_states_norm = self.layernorm_before(hidden_states)         at...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `input_features`

Occurrences: 2

Context: ...undfile`).             To prepare the array into `input_features`, the [`AutoFeatureExtractor`] should be used for...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...odel_prefix = "audio_spectrogram_transformer"     input_modalities = "audio"     main_input_name = "input_values"   ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `input_tensor`

Occurrences: 3

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `input_values`

Occurrences: 19

Context: ...ension, time_out_dimension      def forward(self, input_values: torch.Tensor) -> torch.Tensor:         batch_siz...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...ing = self.attention_head_size**-0.5         self.is_causal = False          self.query = nn.Linear(config.hi...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...n = nn.Conv2d(             1, config.hidden_size, kernel_size=(patch_size, patch_size), stride=(frequency_strid...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ttention_heads, self.attention_head_size          key_layer = self.key(hidden_states).view(*new_shape).transp...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...le(hidden_states)          return BaseModelOutput(last_hidden_state=hidden_states)   @auto_docstring class ASTPreTrai...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... torch.Tensor) -> BaseModelOutput:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...ore = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(conf...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...norm is also applied after self-attention         layer_output = self.layernorm_after(hidden_states)         lay...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `layernorm_after`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.layernorm_after = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `layernorm_before`

Occurrences: 2

Context: ...     self.output = ASTOutput(config)         self.layernorm_before = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config, **kwargs)          r...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...m_transformer"     input_modalities = "audio"     main_input_name = "input_values"     supports_gradient_checkpoint...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...y_stride + 1         time_out_dimension = (config.max_length - config.patch_size) // config.time_stride + 1   ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tputWithPooling, SequenceClassifierOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `modeling_vit`

Occurrences: 7

Context: ...n_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->AST class ASTSelfAtten...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...aining else self.dropout_prob,         )          new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ...      batch_size = hidden_states.shape[0]         new_shape = batch_size, -1, self.num_attention_heads, self....

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..."attentions": ASTSelfAttention,     }      @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...oduleList([ASTLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...self.dense = nn.Linear(config.hidden_size, config.num_labels) if config.num_labels > 0 else nn.Identity()     ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `num_mel_bins`

Occurrences: 3

Context: ...s/#conv         frequency_out_dimension = (config.num_mel_bins - config.patch_size) // config.frequency_stride +...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...me_out_dimension = self.get_shape(config)         num_patches = frequency_out_dimension * time_out_dimension   ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `patch_embeddings`

Occurrences: 3

Context: ...rch.zeros(1, 1, config.hidden_size))         self.patch_embeddings = ASTPatchEmbeddings(config)          frequency_o...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `patch_size`

Occurrences: 6

Context: ...ncy_out_dimension = (config.num_mel_bins - config.patch_size) // config.frequency_stride + 1         time_out_...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...output = self.layernorm(sequence_output)          pooled_output = (sequence_output[:, 0] + sequence_output[:, 1])...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...putWithPooling(last_hidden_state=sequence_output, pooler_output=pooled_output)   class ASTMLPHead(nn.Module):    ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ...y_out_dimension * time_out_dimension         self.position_embeddings = nn.Parameter(torch.zeros(1, num_patches + 2, co...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> ASTPatch...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...nfig.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(config.hidden_size,...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         query_layer = self.query(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `self_attn_output`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         self_attn_output, _ = self.attention(hidden_states)         output...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = ASTAttention(config)...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...es` (patch embeddings) of shape `(batch_size,     seq_length, hidden_size)` to be consumed by a Transformer.  ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `sequence_output`

Occurrences: 6

Context: ...elOutput = self.encoder(embedding_output)         sequence_output = encoder_outputs.last_hidden_state         seque...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... "audio"     main_input_name = "input_values"     supports_gradient_checkpointing = True     _supports_sdpa = True     _supports_fl...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `time_out_dimension`

Occurrences: 4

Context: ...eddings(config)          frequency_out_dimension, time_out_dimension = self.get_shape(config)         num_patches = fr...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `time_stride`

Occurrences: 4

Context: ...(config.max_length - config.patch_size) // config.time_stride + 1          return frequency_out_dimension, time...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `torch`

Occurrences: 43

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...e(1, 2)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTAttention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTAttention with ViT->AST class ASTAttention(nn.Module):     ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTEncoder`

Occurrences: 1

Context: ...tes)          return layer_output   # Copied from transformers.models.vit.modeling_vit.ViTEncoder with ViT->AST class ASTEncoder(nn.Module):     de...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTIntermediate`

Occurrences: 1

Context: ...den_states)         return output   # Copied from transformers.models.vit.modeling_vit.ViTIntermediate with ViT->AST class ASTIntermediate(nn.Module):  ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTLayer`

Occurrences: 1

Context: ...nsor         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTLayer with ViT->AST,VIT->AST class ASTLayer(GradientChe...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.vit.modeling_vit.ViTOutput with ViT->AST class ASTOutput(nn.Module):     def...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.vit.modeling_vit.ViTSelfAttention with ViT->AST class ASTSelfAttention(nn.Module): ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `transformers.models.vit.modeling_vit.ViTSelfOutput`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.vit.modeling_vit.ViTSelfOutput with ViT->AST class ASTSelfOutput(nn.Module):    ...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `input_values` into the initial `hidden_states` (...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ..._states).view(*new_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*new_shape).tran...

[View in documentation](modeling_audio_spectrogram_transformer.py_docs.md)

