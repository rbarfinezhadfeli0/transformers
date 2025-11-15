# Keywords: modeling_vits.py

**File**: `src/transformers/models/vits/modeling_vits.py`
**Keywords extracted**: 305

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_vits.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_vits.py_docs.md)

### `FloatTensor`

Occurrences: 39

Context: ...utput(ModelOutput):     r"""     waveform (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_vits.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_vits.py_docs.md)

### `HifiGanResidualBlock`

Occurrences: 3

Context: ...om transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock class HifiGanResidualBlock(nn.Module):     def __...

[View in documentation](modeling_vits.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2023 The Kakao Enterprise Authors and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_vits.py_docs.md)

### `IntTensor`

Occurrences: 1

Context: ..._like(inputs)         num_channels_tensor = torch.IntTensor([self.hidden_size])          if global_conditioni...

[View in documentation](modeling_vits.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_vits.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ... channels, 1))             self.norms_1.append(nn.LayerNorm(channels))             self.norms_2.append(nn.Lay...

[View in documentation](modeling_vits.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_vits.py_docs.md)

### `ModuleList`

Occurrences: 14

Context: ...s = num_layers          self.in_layers = torch.nn.ModuleList()         self.res_skip_layers = torch.nn.ModuleL...

[View in documentation](modeling_vits.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...         if labels is not None:             raise NotImplementedError("Training of VITS is not supported yet.")        ...

[View in documentation](modeling_vits.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...Output, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_vits.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch VITS model."""  import math from dataclasses impo...

[View in documentation](modeling_vits.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ... not (discriminant >= 0).all():             raise RuntimeError(f"invalid discriminant {discriminant}")          ...

[View in documentation](modeling_vits.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...or torch.max(inputs) > upper_bound:         raise ValueError("Input to a transform is not within its domain") ...

[View in documentation](modeling_vits.py_docs.md)

### `VitsAttention`

Occurrences: 3

Context: ...ask)         return inputs * padding_mask   class VitsAttention(nn.Module):     """Multi-headed attention with re...

[View in documentation](modeling_vits.py_docs.md)

### `VitsConfig`

Occurrences: 15

Context: ...ocstring, logging from .configuration_vits import VitsConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_vits.py_docs.md)

### `VitsConvFlow`

Occurrences: 3

Context: ...tes          return inputs * padding_mask   class VitsConvFlow(nn.Module):     def __init__(self, config: VitsCo...

[View in documentation](modeling_vits.py_docs.md)

### `VitsDilatedDepthSeparableConv`

Occurrences: 4

Context: ...ning, reverse=True)         return inputs   class VitsDilatedDepthSeparableConv(nn.Module):     def __init__(self, config: VitsCo...

[View in documentation](modeling_vits.py_docs.md)

### `VitsDurationPredictor`

Occurrences: 2

Context: ...], dim=1)             return log_duration   class VitsDurationPredictor(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_vits.py_docs.md)

### `VitsElementwiseAffine`

Occurrences: 4

Context: ...   else:             return outputs, None   class VitsElementwiseAffine(nn.Module):     def __init__(self, config: VitsCo...

[View in documentation](modeling_vits.py_docs.md)

### `VitsEncoder`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class VitsEncoder(nn.Module):     def __init__(self, config: VitsCo...

[View in documentation](modeling_vits.py_docs.md)

### `VitsEncoderLayer`

Occurrences: 2

Context: ...ute(0, 2, 1)         return hidden_states   class VitsEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_vits.py_docs.md)

### `VitsFeedForward`

Occurrences: 2

Context: ...length])[:, :, 1:]         return x_final   class VitsFeedForward(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_vits.py_docs.md)

### `VitsHifiGan`

Occurrences: 2

Context: ...s + residual         return hidden_states   class VitsHifiGan(nn.Module):     def __init__(self, config: VitsCo...

[View in documentation](modeling_vits.py_docs.md)

### `VitsModel`

Occurrences: 4

Context: ...el, for text-to-speech synthesis.     """ ) class VitsModel(VitsPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_vits.py_docs.md)

### `VitsModelOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class VitsModelOutput(ModelOutput):     r"""     waveform (`torch.Float...

[View in documentation](modeling_vits.py_docs.md)

### `VitsPosteriorEncoder`

Occurrences: 2

Context: ... torch.nn.utils.remove_weight_norm(layer)   class VitsPosteriorEncoder(nn.Module):     def __init__(self, config: VitsCo...

[View in documentation](modeling_vits.py_docs.md)

### `VitsPreTrainedModel`

Occurrences: 3

Context: ...uts.attentions,         )   @auto_docstring class VitsPreTrainedModel(PreTrainedModel):     config: VitsConfig     base...

[View in documentation](modeling_vits.py_docs.md)

### `VitsResidualCouplingBlock`

Occurrences: 2

Context: ..., dim=1)             return outputs, None   class VitsResidualCouplingBlock(nn.Module):     def __init__(self, config: VitsCo...

[View in documentation](modeling_vits.py_docs.md)

### `VitsResidualCouplingLayer`

Occurrences: 2

Context: ...nh(hidden_states)         return waveform   class VitsResidualCouplingLayer(nn.Module):     def __init__(self, config: VitsCo...

[View in documentation](modeling_vits.py_docs.md)

### `VitsStochasticDurationPredictor`

Occurrences: 2

Context: ...ing_mask             return outputs, None   class VitsStochasticDurationPredictor(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_vits.py_docs.md)

### `VitsTextEncoder`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class VitsTextEncoder(nn.Module):     """     Transformer encoder that ...

[View in documentation](modeling_vits.py_docs.md)

### `VitsTextEncoderOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class VitsTextEncoderOutput(ModelOutput):     r"""     prior_means (`torch.Fl...

[View in documentation](modeling_vits.py_docs.md)

### `VitsTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import VitsTokenizer, VitsModel, set_seed         >>> import torch    ...

[View in documentation](modeling_vits.py_docs.md)

### `VitsWaveNet`

Occurrences: 3

Context: ...tor)         return outputs, -log_abs_det   class VitsWaveNet(torch.nn.Module):     def __init__(self, config: ...

[View in documentation](modeling_vits.py_docs.md)

### `__init__`

Occurrences: 34

Context: ...det   class VitsWaveNet(torch.nn.Module):     def __init__(self, config: VitsConfig, num_layers: int):      ...

[View in documentation](modeling_vits.py_docs.md)

### `_absolute_position_to_relative_position`

Occurrences: 2

Context: ...l_v, src_len)             relative_weights = self._absolute_position_to_relative_position(attn_probs)             rel_pos_bias = torch.matm...

[View in documentation](modeling_vits.py_docs.md)

### `_get_relative_embeddings`

Occurrences: 3

Context: ... None:             key_relative_embeddings = self._get_relative_embeddings(self.emb_rel_k, src_len)             relative_log...

[View in documentation](modeling_vits.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_vits.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...ed_module from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_vits.py_docs.md)

### `_rational_quadratic_spline`

Occurrences: 2

Context: ...terval_mask], log_abs_det[inside_interval_mask] = _rational_quadratic_spline(         inputs=inputs[inside_interval_mask],    ...

[View in documentation](modeling_vits.py_docs.md)

### `_relative_position_to_absolute_position`

Occurrences: 2

Context: ...ranspose(-2, -1))             rel_pos_bias = self._relative_position_to_absolute_position(relative_logits)             attn_weights += rel_...

[View in documentation](modeling_vits.py_docs.md)

### `_shape`

Occurrences: 4

Context: ... * 2 + 1, self.head_dim) * self.scaling)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_vits.py_docs.md)

### `_unconstrained_rational_quadratic_spline`

Occurrences: 3

Context: ...])     acts = t_act * s_act     return acts   def _unconstrained_rational_quadratic_spline(     inputs,     unnormalized_widths,     unnorma...

[View in documentation](modeling_vits.py_docs.md)

### `act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_vits.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...el_size)         self.dropout = nn.Dropout(config.activation_dropout)          if isinstance(config.hidden_act, str): ...

[View in documentation](modeling_vits.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_vits.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          # ex...

[View in documentation](modeling_vits.py_docs.md)

### `apply_weight_norm`

Occurrences: 3

Context: ...(kernel_size * dilation - dilation) // 2      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm...

[View in documentation](modeling_vits.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...num_attention_heads         self.dropout = config.attention_dropout         self.window_size = config.window_size    ...

[View in documentation](modeling_vits.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...ue_states: Optional[torch.Tensor] = None,         attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_vits.py_docs.md)

### `attn_mask`

Occurrences: 4

Context: ...f shape (batch, 1, out_length, in_length)         attn_mask = torch.unsqueeze(input_padding_mask, 2) * torch....

[View in documentation](modeling_vits.py_docs.md)

### `attn_output`

Occurrences: 15

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_vits.py_docs.md)

### `attn_probs`

Occurrences: 3

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_vits.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...pe)          src_len = key_states.size(1)         attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_vits.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_vits.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_vits import VitsConf...

[View in documentation](modeling_vits.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: VitsConfig     base_model_prefix = "vits"     main_input_name = "input_ids"     su...

[View in documentation](modeling_vits.py_docs.md)

### `batch_heads`

Occurrences: 6

Context: ...e_position_to_absolute_position(self, x):         batch_heads, length, _ = x.size()          # Concat columns o...

[View in documentation](modeling_vits.py_docs.md)

### `batch_size`

Occurrences: 26

Context: ...r"""     waveform (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):         The final audio wave...

[View in documentation](modeling_vits.py_docs.md)

### `bin_idx`

Occurrences: 10

Context: ... cumwidths     bin_locations[..., -1] += 1e-6     bin_idx = torch.sum(inputs[..., None] >= bin_locations, d...

[View in documentation](modeling_vits.py_docs.md)

### `bin_locations`

Occurrences: 3

Context: ...= cumheights[..., 1:] - cumheights[..., :-1]      bin_locations = cumheights if reverse else cumwidths     bin_lo...

[View in documentation](modeling_vits.py_docs.md)

### `clamp_min`

Occurrences: 2

Context: ...ing_mask             first_half = torch.log(torch.clamp_min(first_half, 1e-5)) * padding_mask             log...

[View in documentation](modeling_vits.py_docs.md)

### `cond_layer`

Occurrences: 5

Context: ...f config.speaker_embedding_size != 0:             cond_layer = torch.nn.Conv1d(config.speaker_embedding_size, ...

[View in documentation](modeling_vits.py_docs.md)

### `cond_offset`

Occurrences: 3

Context: ... global_conditioning is not None:                 cond_offset = i * 2 * self.hidden_size                 global...

[View in documentation](modeling_vits.py_docs.md)

### `configuration_vits`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_vits import VitsConfig   logger = logging.get_logger(_...

[View in documentation](modeling_vits.py_docs.md)

### `conv_dds`

Occurrences: 4

Context: ...f_channels, self.filter_channels, 1)         self.conv_dds = VitsDilatedDepthSeparableConv(config)         s...

[View in documentation](modeling_vits.py_docs.md)

### `conv_post`

Occurrences: 4

Context: ...dilation, config.leaky_relu_slope))          self.conv_post = nn.Conv1d(channels, 1, kernel_size=7, stride=1,...

[View in documentation](modeling_vits.py_docs.md)

### `conv_pre`

Occurrences: 10

Context: ...elf.out_channels = config.flow_size          self.conv_pre = nn.Conv1d(config.spectrogram_bins, config.hidde...

[View in documentation](modeling_vits.py_docs.md)

### `conv_proj`

Occurrences: 6

Context: ...osterior_encoder_num_wavenet_layers)         self.conv_proj = nn.Conv1d(config.hidden_size, self.out_channels...

[View in documentation](modeling_vits.py_docs.md)

### `convs_dilated`

Occurrences: 3

Context: ...f.dropout = nn.Dropout(dropout_rate)         self.convs_dilated = nn.ModuleList()         self.convs_pointwise = ...

[View in documentation](modeling_vits.py_docs.md)

### `convs_pointwise`

Occurrences: 3

Context: ...self.convs_dilated = nn.ModuleList()         self.convs_pointwise = nn.ModuleList()         self.norms_1 = nn.Modul...

[View in documentation](modeling_vits.py_docs.md)

### `cum_duration`

Occurrences: 2

Context: ...ut_length, input_length = attn_mask.shape         cum_duration = torch.cumsum(duration, -1).view(batch_size * in...

[View in documentation](modeling_vits.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Describes the outputs for the VITS model,...

[View in documentation](modeling_vits.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...TS model."""  import math from dataclasses import dataclass from typing import Any, Optional, Union  import n...

[View in documentation](modeling_vits.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ense. """PyTorch VITS model."""  import math from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_vits.py_docs.md)

### `depth_separable_channels`

Occurrences: 2

Context: ...g.hidden_size         self.half_channels = config.depth_separable_channels // 2         self.num_bins = config.duration_pred...

[View in documentation](modeling_vits.py_docs.md)

### `depth_separable_num_layers`

Occurrences: 1

Context: ...nfig.hidden_size         self.num_layers = config.depth_separable_num_layers          self.dropout = nn.Dropout(dropout_rate) ...

[View in documentation](modeling_vits.py_docs.md)

### `derivative_numerator`

Occurrences: 4

Context: ...put_cumheights + numerator / denominator          derivative_numerator = input_delta.pow(2) * (             input_deriva...

[View in documentation](modeling_vits.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...co/papers/1909.11556 for description)             dropout_probability = np.random.uniform(0, 1)              skip_the_l...

[View in documentation](modeling_vits.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...dule):     def __init__(self, config: VitsConfig, dropout_rate=0.0):         super().__init__()         kernel_s...

[View in documentation](modeling_vits.py_docs.md)

### `duration_predictor`

Occurrences: 4

Context: ..._stochastic_duration_prediction:             self.duration_predictor = VitsStochasticDurationPredictor(config)        ...

[View in documentation](modeling_vits.py_docs.md)

### `duration_predictor_dropout`

Occurrences: 3

Context: ...          config,             dropout_rate=config.duration_predictor_dropout,         )          if embed_dim != 0:           ...

[View in documentation](modeling_vits.py_docs.md)

### `duration_predictor_filter_channels`

Occurrences: 1

Context: ...ctor_kernel_size         filter_channels = config.duration_predictor_filter_channels          self.dropout = nn.Dropout(config.duratio...

[View in documentation](modeling_vits.py_docs.md)

### `duration_predictor_flow_bins`

Occurrences: 13

Context: ...Tensor` of shape `(batch_size, channels, seq_len, duration_predictor_flow_bins)`):             First `duration_predictor_flow_bi...

[View in documentation](modeling_vits.py_docs.md)

### `duration_predictor_kernel_size`

Occurrences: 2

Context: ...  super().__init__()         kernel_size = config.duration_predictor_kernel_size         channels = config.hidden_size         sel...

[View in documentation](modeling_vits.py_docs.md)

### `duration_predictor_num_flows`

Occurrences: 2

Context: ...wiseAffine(config))         for _ in range(config.duration_predictor_num_flows):             self.flows.append(VitsConvFlow(conf...

[View in documentation](modeling_vits.py_docs.md)

### `duration_predictor_tail_bound`

Occurrences: 1

Context: ...dictor_flow_bins         self.tail_bound = config.duration_predictor_tail_bound          self.conv_pre = nn.Conv1d(self.half_chan...

[View in documentation](modeling_vits.py_docs.md)

### `emb_rel_k`

Occurrences: 3

Context: ...s)          if self.window_size:             self.emb_rel_k = nn.Parameter(torch.randn(1, self.window_size * ...

[View in documentation](modeling_vits.py_docs.md)

### `emb_rel_v`

Occurrences: 3

Context: ..., self.head_dim) * self.scaling)             self.emb_rel_v = nn.Parameter(torch.randn(1, self.window_size * ...

[View in documentation](modeling_vits.py_docs.md)

### `embed_dim`

Occurrences: 17

Context: ...self, config):         super().__init__()         embed_dim = config.speaker_embedding_size         filter_ch...

[View in documentation](modeling_vits.py_docs.md)

### `embed_speaker`

Occurrences: 2

Context: ...     if config.num_speakers > 1:             self.embed_speaker = nn.Embedding(config.num_speakers, config.speake...

[View in documentation](modeling_vits.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...nit__()         self.config = config         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_vits.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...ed() or is_fsdp_managed_module(self)          for encoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_vits.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...ds) * math.sqrt(self.config.hidden_size)          encoder_outputs = self.encoder(             hidden_states=hidden_...

[View in documentation](modeling_vits.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.feed_forward = VitsFeedForward(config)         self.final_laye...

[View in documentation](modeling_vits.py_docs.md)

### `ffn_dim`

Occurrences: 2

Context: ...elf.conv_1 = nn.Conv1d(config.hidden_size, config.ffn_dim, config.ffn_kernel_size)         self.conv_2 = nn...

[View in documentation](modeling_vits.py_docs.md)

### `ffn_kernel_size`

Occurrences: 5

Context: ...Conv1d(config.hidden_size, config.ffn_dim, config.ffn_kernel_size)         self.conv_2 = nn.Conv1d(config.ffn_dim, ...

[View in documentation](modeling_vits.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...               speaker_id = torch.full(size=(1,), fill_value=speaker_id, device=self.device)             speak...

[View in documentation](modeling_vits.py_docs.md)

### `filter_channels`

Occurrences: 21

Context: ...sConfig):         super().__init__()         self.filter_channels = config.hidden_size         self.half_channels =...

[View in documentation](modeling_vits.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...ed_forward = VitsFeedForward(config)         self.final_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vits.py_docs.md)

### `first_half`

Occurrences: 17

Context: ...global_conditioning=None, reverse=False):         first_half, second_half = torch.split(inputs, [self.half_cha...

[View in documentation](modeling_vits.py_docs.md)

### `flow_size`

Occurrences: 5

Context: ...r().__init__()         self.out_channels = config.flow_size          self.conv_pre = nn.Conv1d(config.spectro...

[View in documentation](modeling_vits.py_docs.md)

### `forward`

Occurrences: 17

Context: ...f.res_skip_layers.append(res_skip_layer)      def forward(self, inputs, padding_mask, global_conditioning=N...

[View in documentation](modeling_vits.py_docs.md)

### `from`

Occurrences: 23

Context: ...e License. """PyTorch VITS model."""  import math from dataclasses import dataclass from typing import A...

[View in documentation](modeling_vits.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...port torch          >>> tokenizer = VitsTokenizer.from_pretrained("facebook/mms-tts-eng")         >>> model = VitsM...

[View in documentation](modeling_vits.py_docs.md)

### `fused_add_tanh_sigmoid_multiply`

Occurrences: 2

Context: ...orch.FloatTensor]] = None   @torch.jit.script def fused_add_tanh_sigmoid_multiply(input_a, input_b, num_channels):     in_act = inp...

[View in documentation](modeling_vits.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_encoder(self):         return self.text_encoder      @aut...

[View in documentation](modeling_vits.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_vits import VitsConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_vits.py_docs.md)

### `get_padding`

Occurrences: 3

Context: ...ion=dilation[i],                     padding=self.get_padding(kernel_size, dilation[i]),                 )     ...

[View in documentation](modeling_vits.py_docs.md)

### `global_conditioning`

Occurrences: 36

Context: ...yer)      def forward(self, inputs, padding_mask, global_conditioning=None):         outputs = torch.zeros_like(inputs)...

[View in documentation](modeling_vits.py_docs.md)

### `global_states`

Occurrences: 3

Context: ...offset = i * 2 * self.hidden_size                 global_states = global_conditioning[:, cond_offset : cond_offse...

[View in documentation](modeling_vits.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False         self.layerdrop = config.layerdrop...

[View in documentation](modeling_vits.py_docs.md)

### `half_channels`

Occurrences: 8

Context: ...sConfig):         super().__init__()         self.half_channels = config.flow_size // 2          self.conv_pre = ...

[View in documentation](modeling_vits.py_docs.md)

### `head_dim`

Occurrences: 13

Context: ...lf.window_size = config.window_size          self.head_dim = self.embed_dim // self.num_heads         self.s...

[View in documentation](modeling_vits.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...activation_dropout)          if isinstance(config.hidden_act, str):             self.act_fn = ACT2FN[config.hi...

[View in documentation](modeling_vits.py_docs.md)

### `hidden_dropout`

Occurrences: 1

Context: ...(config)         self.dropout = nn.Dropout(config.hidden_dropout)         self.layer_norm = nn.LayerNorm(config.hi...

[View in documentation](modeling_vits.py_docs.md)

### `hidden_size`

Occurrences: 35

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         The predicted mean values of the prio...

[View in documentation](modeling_vits.py_docs.md)

### `hidden_state`

Occurrences: 1

Context: ...rom the config (stored in the class) rather than `hidden_state` because `attn_output` can be         # partition...

[View in documentation](modeling_vits.py_docs.md)

### `hidden_states`

Occurrences: 138

Context: ...am: Optional[tuple[torch.FloatTensor]] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_vits.py_docs.md)

### `in_act`

Occurrences: 3

Context: ...oid_multiply(input_a, input_b, num_channels):     in_act = input_a + input_b     t_act = torch.tanh(in_act...

[View in documentation](modeling_vits.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...      in_layer = torch.nn.Conv1d(                 in_channels=config.hidden_size,                 out_channels=...

[View in documentation](modeling_vits.py_docs.md)

### `in_layer`

Occurrences: 4

Context: ...rnel_size * dilation - dilation) // 2             in_layer = torch.nn.Conv1d(                 in_channels=co...

[View in documentation](modeling_vits.py_docs.md)

### `in_layers`

Occurrences: 4

Context: ...       self.num_layers = num_layers          self.in_layers = torch.nn.ModuleList()         self.res_skip_lay...

[View in documentation](modeling_vits.py_docs.md)

### `in_length`

Occurrences: 1

Context: ... attention tensor of shape (batch, 1, out_length, in_length)         attn_mask = torch.unsqueeze(input_paddin...

[View in documentation](modeling_vits.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_vits.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...itialize the weights"""         std = self.config.initializer_range         if isinstance(module, nn.Linear):        ...

[View in documentation](modeling_vits.py_docs.md)

### `input_a`

Occurrences: 2

Context: ...ch.jit.script def fused_add_tanh_sigmoid_multiply(input_a, input_b, num_channels):     in_act = input_a + i...

[View in documentation](modeling_vits.py_docs.md)

### `input_b`

Occurrences: 2

Context: ...ript def fused_add_tanh_sigmoid_multiply(input_a, input_b, num_channels):     in_act = input_a + input_b   ...

[View in documentation](modeling_vits.py_docs.md)

### `input_bin_widths`

Occurrences: 3

Context: ...idths = cumwidths.gather(-1, bin_idx)[..., 0]     input_bin_widths = widths.gather(-1, bin_idx)[..., 0]      input_c...

[View in documentation](modeling_vits.py_docs.md)

### `input_cumheights`

Occurrences: 3

Context: ..._widths = widths.gather(-1, bin_idx)[..., 0]      input_cumheights = cumheights.gather(-1, bin_idx)[..., 0]     delt...

[View in documentation](modeling_vits.py_docs.md)

### `input_cumwidths`

Occurrences: 3

Context: ...dim=-1) - 1     bin_idx = bin_idx[..., None]      input_cumwidths = cumwidths.gather(-1, bin_idx)[..., 0]     input...

[View in documentation](modeling_vits.py_docs.md)

### `input_delta`

Occurrences: 11

Context: ...bin_idx)[..., 0]     delta = heights / widths     input_delta = delta.gather(-1, bin_idx)[..., 0]      input_de...

[View in documentation](modeling_vits.py_docs.md)

### `input_derivatives`

Occurrences: 7

Context: ...ut_delta = delta.gather(-1, bin_idx)[..., 0]      input_derivatives = derivatives.gather(-1, bin_idx)[..., 0]     inp...

[View in documentation](modeling_vits.py_docs.md)

### `input_derivatives_plus_one`

Occurrences: 4

Context: ...ves = derivatives.gather(-1, bin_idx)[..., 0]     input_derivatives_plus_one = derivatives[..., 1:].gather(-1, bin_idx)[..., 0...

[View in documentation](modeling_vits.py_docs.md)

### `input_heights`

Occurrences: 4

Context: ...vatives[..., 1:].gather(-1, bin_idx)[..., 0]      input_heights = heights.gather(-1, bin_idx)[..., 0]      interm...

[View in documentation](modeling_vits.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...l_size=1)      def forward(         self,         input_ids: torch.Tensor,         padding_mask: torch.FloatT...

[View in documentation](modeling_vits.py_docs.md)

### `input_length`

Occurrences: 3

Context: ...g_mask, -1)         batch_size, _, output_length, input_length = attn_mask.shape         cum_duration = torch.cu...

[View in documentation](modeling_vits.py_docs.md)

### `input_padding_mask`

Occurrences: 10

Context: ...       if attention_mask is not None:             input_padding_mask = attention_mask.unsqueeze(-1).to(mask_dtype)    ...

[View in documentation](modeling_vits.py_docs.md)

### `inside_interval_mask`

Occurrences: 8

Context: ...il_bound`             limits applied.     """     inside_interval_mask = (inputs >= -tail_bound) & (inputs <= tail_bound...

[View in documentation](modeling_vits.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_vits.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_vits.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...: {self.num_heads})."             )          self.k_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_vits.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...nn.Conv1d, nn.ConvTranspose1d)):             init.kaiming_normal_(module.weight)             if module.bias is not ...

[View in documentation](modeling_vits.py_docs.md)

### `kernel_size`

Occurrences: 28

Context: ..._channels=2 * config.hidden_size,                 kernel_size=config.wavenet_kernel_size,                 dilat...

[View in documentation](modeling_vits.py_docs.md)

### `key_relative_embeddings`

Occurrences: 2

Context: ...     if self.window_size is not None:             key_relative_embeddings = self._get_relative_embeddings(self.emb_rel_k, s...

[View in documentation](modeling_vits.py_docs.md)

### `key_states`

Occurrences: 5

Context: ... * self.scaling          # self_attention         key_states = self._shape(self.k_proj(hidden_states), -1, bsz...

[View in documentation](modeling_vits.py_docs.md)

### `key_value_states`

Occurrences: 2

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_vits.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...ution for the latent text variables.     """      last_hidden_state: Optional[torch.FloatTensor] = None     prior_mea...

[View in documentation](modeling_vits.py_docs.md)

### `latents_posterior`

Occurrences: 6

Context: ...    log_determinant_posterior_sum = 0             latents_posterior = random_posterior             for flow in self.p...

[View in documentation](modeling_vits.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ... = nn.Dropout(config.hidden_dropout)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_vits.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...norm_1 = nn.LayerNorm(filter_channels, eps=config.layer_norm_eps)         self.conv_2 = nn.Conv1d(filter_channels,...

[View in documentation](modeling_vits.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...d zero3 all gpus must run in sync                 layer_outputs = encoder_layer(                     hidden_state...

[View in documentation](modeling_vits.py_docs.md)

### `leaky_relu`

Occurrences: 4

Context: ..._states             hidden_states = nn.functional.leaky_relu(hidden_states, self.leaky_relu_slope)            ...

[View in documentation](modeling_vits.py_docs.md)

### `leaky_relu_slope`

Occurrences: 7

Context: ...elf, channels, kernel_size=3, dilation=(1, 3, 5), leaky_relu_slope=0.1):         super().__init__()         self.lea...

[View in documentation](modeling_vits.py_docs.md)

### `length_scale`

Occurrences: 2

Context: ... input_padding_mask, speaker_embeddings)          length_scale = 1.0 / self.speaking_rate         duration = tor...

[View in documentation](modeling_vits.py_docs.md)

### `log_abs_det`

Occurrences: 12

Context: ... `tail_bound` limits             applied.         log_abs_det (`torch.FloatTensor` of shape `(batch_size, chann...

[View in documentation](modeling_vits.py_docs.md)

### `log_determinant`

Occurrences: 10

Context: ...cat([first_half, second_half], dim=1)             log_determinant = torch.sum(log_stddev, [1, 2])             retur...

[View in documentation](modeling_vits.py_docs.md)

### `log_determinant_posterior_sum`

Occurrences: 4

Context: ...         * padding_mask             )             log_determinant_posterior_sum = 0             latents_posterior = random_poster...

[View in documentation](modeling_vits.py_docs.md)

### `log_determinant_sum`

Occurrences: 3

Context: ...min(first_half, 1e-5)) * padding_mask             log_determinant_sum = torch.sum(-first_half, [1, 2])              lat...

[View in documentation](modeling_vits.py_docs.md)

### `log_duration`

Occurrences: 5

Context: ...l_conditioning=inputs, reverse=True)              log_duration, _ = torch.split(latents, [1, 1], dim=1)         ...

[View in documentation](modeling_vits.py_docs.md)

### `log_scale`

Occurrences: 5

Context: ...meter(torch.zeros(self.channels, 1))         self.log_scale = nn.Parameter(torch.zeros(self.channels, 1))    ...

[View in documentation](modeling_vits.py_docs.md)

### `log_stddev`

Occurrences: 7

Context: ...lf.conv_proj(inputs) * padding_mask         mean, log_stddev = torch.split(stats, self.out_channels, dim=1)   ...

[View in documentation](modeling_vits.py_docs.md)

### `lower_bound`

Occurrences: 8

Context: ...utputs`.     """     upper_bound = tail_bound     lower_bound = -tail_bound      if torch.min(inputs) < lower_b...

[View in documentation](modeling_vits.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ig: VitsConfig     base_model_prefix = "vits"     main_input_name = "input_ids"     supports_gradient_checkpointing...

[View in documentation](modeling_vits.py_docs.md)

### `mask_dtype`

Occurrences: 3

Context: ...Training of VITS is not supported yet.")          mask_dtype = self.text_encoder.embed_tokens.weight.dtype    ...

[View in documentation](modeling_vits.py_docs.md)

### `math`

Occurrences: 9

Context: ...er the License. """PyTorch VITS model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_vits.py_docs.md)

### `max_output_length`

Occurrences: 1

Context: ...g mask for the output lengths of shape (batch, 1, max_output_length)         indices = torch.arange(predicted_lengths...

[View in documentation](modeling_vits.py_docs.md)

### `min_bin_height`

Occurrences: 10

Context: ...,     tail_bound=5.0,     min_bin_width=1e-3,     min_bin_height=1e-3,     min_derivative=1e-3, ):     """     Thi...

[View in documentation](modeling_vits.py_docs.md)

### `min_bin_width`

Occurrences: 10

Context: ...tives,     reverse=False,     tail_bound=5.0,     min_bin_width=1e-3,     min_bin_height=1e-3,     min_derivative...

[View in documentation](modeling_vits.py_docs.md)

### `min_derivative`

Occurrences: 8

Context: ... min_bin_width=1e-3,     min_bin_height=1e-3,     min_derivative=1e-3, ):     """     This transformation represen...

[View in documentation](modeling_vits.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_vits.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_vits.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput from ...model...

[View in documentation](modeling_vits.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tputs import BaseModelOutput, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_vits.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_vits.py_docs.md)

### `noise_scale`

Occurrences: 6

Context: ...conditioning=None, durations=None, reverse=False, noise_scale=1.0):         inputs = torch.detach(inputs)      ...

[View in documentation](modeling_vits.py_docs.md)

### `noise_scale_duration`

Occurrences: 3

Context: ...elf.noise_scale = config.noise_scale         self.noise_scale_duration = config.noise_scale_duration          # Initiali...

[View in documentation](modeling_vits.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.dropout = config.attention_dropout  ...

[View in documentation](modeling_vits.py_docs.md)

### `num_bins`

Occurrences: 14

Context: ...atTensor` of shape `(batch_size, sequence_length, num_bins)`):         The log-mel spectrogram predicted at ...

[View in documentation](modeling_vits.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...fused_add_tanh_sigmoid_multiply(input_a, input_b, num_channels):     in_act = input_a + input_b     t_act = torc...

[View in documentation](modeling_vits.py_docs.md)

### `num_channels_tensor`

Occurrences: 2

Context: ...       outputs = torch.zeros_like(inputs)         num_channels_tensor = torch.IntTensor([self.hidden_size])          if...

[View in documentation](modeling_vits.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...atTensor`: Tensor of shape shape `(batch_size, 1, num_frames)` containing the speech waveform.         """    ...

[View in documentation](modeling_vits.py_docs.md)

### `num_heads`

Occurrences: 15

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.dropout...

[View in documentation](modeling_vits.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...t([VitsEncoderLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_vits.py_docs.md)

### `num_kernels`

Occurrences: 5

Context: ...nit__()         self.config = config         self.num_kernels = len(config.resblock_kernel_sizes)         self....

[View in documentation](modeling_vits.py_docs.md)

### `num_layers`

Occurrences: 13

Context: ...dule):     def __init__(self, config: VitsConfig, num_layers: int):         super().__init__()         self.hi...

[View in documentation](modeling_vits.py_docs.md)

### `num_speakers`

Occurrences: 5

Context: ... VitsDurationPredictor(config)          if config.num_speakers > 1:             self.embed_speaker = nn.Embeddin...

[View in documentation](modeling_vits.py_docs.md)

### `num_upsamples`

Occurrences: 2

Context: ... = len(config.resblock_kernel_sizes)         self.num_upsamples = len(config.upsample_rates)         self.conv_pr...

[View in documentation](modeling_vits.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...s from typing import Any, Optional, Union  import numpy as np import torch from torch import nn  from ......

[View in documentation](modeling_vits.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...     else:             input_padding_mask = torch.ones_like(input_ids).unsqueeze(-1).to(mask_dtype)          ...

[View in documentation](modeling_vits.py_docs.md)

### `out_channels`

Occurrences: 5

Context: ...  in_channels=config.hidden_size,                 out_channels=2 * config.hidden_size,                 kernel_si...

[View in documentation](modeling_vits.py_docs.md)

### `out_length`

Occurrences: 1

Context: ...construct an attention tensor of shape (batch, 1, out_length, in_length)         attn_mask = torch.unsqueeze(i...

[View in documentation](modeling_vits.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...elf.embed_dim, bias=config.use_bias)         self.out_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_vits.py_docs.md)

### `output_attentions`

Occurrences: 21

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_vits.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_vits.py_docs.md)

### `output_length`

Occurrences: 3

Context: ...e(output_padding_mask, -1)         batch_size, _, output_length, input_length = attn_mask.shape         cum_durat...

[View in documentation](modeling_vits.py_docs.md)

### `output_padding_mask`

Occurrences: 6

Context: ...s.dtype, device=predicted_lengths.device)         output_padding_mask = indices.unsqueeze(0) < predicted_lengths.unsque...

[View in documentation](modeling_vits.py_docs.md)

### `outside_interval_mask`

Occurrences: 4

Context: ...puts >= -tail_bound) & (inputs <= tail_bound)     outside_interval_mask = ~inside_interval_mask      outputs = torch.zero...

[View in documentation](modeling_vits.py_docs.md)

### `pad_left`

Occurrences: 2

Context: ...       if config.ffn_kernel_size > 1:             pad_left = (config.ffn_kernel_size - 1) // 2             p...

[View in documentation](modeling_vits.py_docs.md)

### `pad_length`

Occurrences: 4

Context: ...dings(self, relative_embeddings, length):         pad_length = max(length - (self.window_size + 1), 0)        ...

[View in documentation](modeling_vits.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...t = (config.ffn_kernel_size - 1) // 2             pad_right = config.ffn_kernel_size // 2             self.pa...

[View in documentation](modeling_vits.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ing(config.vocab_size, config.hidden_size, config.pad_token_id)         self.encoder = VitsEncoder(config)      ...

[View in documentation](modeling_vits.py_docs.md)

### `padded_indices`

Occurrences: 2

Context: ...(batch_size, input_length, output_length)         padded_indices = valid_indices - nn.functional.pad(valid_indices...

[View in documentation](modeling_vits.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_vits.py_docs.md)

### `padding_mask`

Occurrences: 66

Context: ...nd(res_skip_layer)      def forward(self, inputs, padding_mask, global_conditioning=None):         outputs = tor...

[View in documentation](modeling_vits.py_docs.md)

### `post_conv_dds`

Occurrences: 2

Context: ...filter_channels, filter_channels, 1)         self.post_conv_dds = VitsDilatedDepthSeparableConv(             conf...

[View in documentation](modeling_vits.py_docs.md)

### `post_conv_pre`

Occurrences: 2

Context: ....flows.append(VitsConvFlow(config))          self.post_conv_pre = nn.Conv1d(1, filter_channels, 1)         self.p...

[View in documentation](modeling_vits.py_docs.md)

### `post_conv_proj`

Occurrences: 2

Context: ...e = nn.Conv1d(1, filter_channels, 1)         self.post_conv_proj = nn.Conv1d(filter_channels, filter_channels, 1) ...

[View in documentation](modeling_vits.py_docs.md)

### `post_flows`

Occurrences: 4

Context: ...ration_predictor_dropout,         )          self.post_flows = nn.ModuleList()         self.post_flows.append(...

[View in documentation](modeling_vits.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def get_encoder(self):         return self...

[View in documentation](modeling_vits.py_docs.md)

### `posterior_encoder`

Occurrences: 1

Context: ...   # This is used only for training.         self.posterior_encoder = VitsPosteriorEncoder(config)          # These p...

[View in documentation](modeling_vits.py_docs.md)

### `posterior_encoder_num_wavenet_layers`

Occurrences: 1

Context: ...f.wavenet = VitsWaveNet(config, num_layers=config.posterior_encoder_num_wavenet_layers)         self.conv_proj = nn.Conv1d(config.hidden...

[View in documentation](modeling_vits.py_docs.md)

### `predicted_lengths`

Occurrences: 6

Context: ...ion) * input_padding_mask * length_scale)         predicted_lengths = torch.clamp_min(torch.sum(duration, [1, 2]), 1)...

[View in documentation](modeling_vits.py_docs.md)

### `prior_encoder_num_flows`

Occurrences: 1

Context: ...s = nn.ModuleList()         for _ in range(config.prior_encoder_num_flows):             self.flows.append(VitsResidualCoupl...

[View in documentation](modeling_vits.py_docs.md)

### `prior_encoder_num_wavenet_layers`

Occurrences: 1

Context: ...f.wavenet = VitsWaveNet(config, num_layers=config.prior_encoder_num_wavenet_layers)         self.conv_post = nn.Conv1d(config.hidden...

[View in documentation](modeling_vits.py_docs.md)

### `prior_latents`

Occurrences: 2

Context: ...1), prior_log_variances).transpose(1, 2)          prior_latents = prior_means + torch.randn_like(prior_means) * t...

[View in documentation](modeling_vits.py_docs.md)

### `prior_log_variances`

Occurrences: 11

Context: ...r distribution for the latent text variables.     prior_log_variances (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_vits.py_docs.md)

### `prior_means`

Occurrences: 12

Context: ... VitsTextEncoderOutput(ModelOutput):     r"""     prior_means (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_vits.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...ape(self.v_proj(hidden_states), -1, bsz)          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_vits.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...elf.embed_dim, bias=config.use_bias)         self.q_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_vits.py_docs.md)

### `query_states`

Occurrences: 5

Context: ...n_states.size()          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_vits.py_docs.md)

### `randn_like`

Occurrences: 2

Context: ..._channels, dim=1)         sampled = (mean + torch.randn_like(mean) * torch.exp(log_stddev)) * padding_mask    ...

[View in documentation](modeling_vits.py_docs.md)

### `random_posterior`

Occurrences: 3

Context: ...v_proj(hidden_states) * padding_mask              random_posterior = (                 torch.randn(durations.size(0)...

[View in documentation](modeling_vits.py_docs.md)

### `rel_pos_bias`

Occurrences: 4

Context: ...elative_embeddings.transpose(-2, -1))             rel_pos_bias = self._relative_position_to_absolute_position(re...

[View in documentation](modeling_vits.py_docs.md)

### `relative`

Occurrences: 3

Context: ...on(nn.Module):     """Multi-headed attention with relative positional representation."""      def __init__(s...

[View in documentation](modeling_vits.py_docs.md)

### `relative_embeddings`

Occurrences: 4

Context: ..._reshaped      def _get_relative_embeddings(self, relative_embeddings, length):         pad_length = max(length - (self...

[View in documentation](modeling_vits.py_docs.md)

### `relative_logits`

Occurrences: 2

Context: ...e_embeddings(self.emb_rel_k, src_len)             relative_logits = torch.matmul(query_states, key_relative_embeddi...

[View in documentation](modeling_vits.py_docs.md)

### `relative_weights`

Occurrences: 2

Context: ...e_embeddings(self.emb_rel_v, src_len)             relative_weights = self._absolute_position_to_relative_position(at...

[View in documentation](modeling_vits.py_docs.md)

### `remove_weight_norm`

Occurrences: 10

Context: ...s          return outputs * padding_mask      def remove_weight_norm(self):         if self.speaker_embedding_size != ...

[View in documentation](modeling_vits.py_docs.md)

### `res_acts`

Occurrences: 2

Context: ...      if i < self.num_layers - 1:                 res_acts = res_skip_acts[:, : self.hidden_size, :]        ...

[View in documentation](modeling_vits.py_docs.md)

### `res_skip_acts`

Occurrences: 4

Context: ...           acts = self.dropout(acts)              res_skip_acts = self.res_skip_layers[i](acts)             if i ...

[View in documentation](modeling_vits.py_docs.md)

### `res_skip_channels`

Occurrences: 3

Context: ...           if i < num_layers - 1:                 res_skip_channels = 2 * config.hidden_size             else:       ...

[View in documentation](modeling_vits.py_docs.md)

### `res_skip_layer`

Occurrences: 4

Context: ...s_skip_channels = config.hidden_size              res_skip_layer = torch.nn.Conv1d(config.hidden_size, res_skip_ch...

[View in documentation](modeling_vits.py_docs.md)

### `res_skip_layers`

Occurrences: 4

Context: ...lf.in_layers = torch.nn.ModuleList()         self.res_skip_layers = torch.nn.ModuleList()         self.dropout = nn...

[View in documentation](modeling_vits.py_docs.md)

### `res_state`

Occurrences: 3

Context: ...s = self.upsampler[i](hidden_states)              res_state = self.resblocks[i * self.num_kernels](hidden_sta...

[View in documentation](modeling_vits.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 1

Context: ...ation in zip(config.resblock_kernel_sizes, config.resblock_dilation_sizes):                 self.resblocks.append(HifiGanRe...

[View in documentation](modeling_vits.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 2

Context: ...ig = config         self.num_kernels = len(config.resblock_kernel_sizes)         self.num_upsamples = len(config.upsample...

[View in documentation](modeling_vits.py_docs.md)

### `return_dict`

Occurrences: 17

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_vits.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...inputs = tokenizer(text="Hello - my dog is cute", return_tensors="pt")          >>> set_seed(555)  # make determin...

[View in documentation](modeling_vits.py_docs.md)

### `s_act`

Occurrences: 2

Context: ...act = torch.tanh(in_act[:, :num_channels, :])     s_act = torch.sigmoid(in_act[:, num_channels:, :])     ...

[View in documentation](modeling_vits.py_docs.md)

### `second_half`

Occurrences: 13

Context: ...tioning=None, reverse=False):         first_half, second_half = torch.split(inputs, [self.half_channels] * 2, d...

[View in documentation](modeling_vits.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...f.q_proj(hidden_states) * self.scaling          # self_attention         key_states = self._shape(self.k_proj(hidd...

[View in documentation](modeling_vits.py_docs.md)

### `seq_len`

Occurrences: 15

Context: ...rch.FloatTensor` of shape `(batch_size, channels, seq_len)`:             Second half of the hidden-states i...

[View in documentation](modeling_vits.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...eform (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):         The final audio waveform predicted by...

[View in documentation](modeling_vits.py_docs.md)

### `sequence_lengths`

Occurrences: 6

Context: ... final audio waveform predicted by the model.     sequence_lengths (`torch.FloatTensor` of shape `(batch_size,)`):  ...

[View in documentation](modeling_vits.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...rom transformers import VitsTokenizer, VitsModel, set_seed         >>> import torch          >>> tokenizer =...

[View in documentation](modeling_vits.py_docs.md)

### `skip_the_layer`

Occurrences: 3

Context: ...robability = np.random.uniform(0, 1)              skip_the_layer = self.training and (dropout_probability < self.l...

[View in documentation](modeling_vits.py_docs.md)

### `slice_end_position`

Occurrences: 2

Context: ...= max((self.window_size + 1) - length, 0)         slice_end_position = slice_start_position + 2 * length - 1         r...

[View in documentation](modeling_vits.py_docs.md)

### `slice_start_position`

Occurrences: 3

Context: ...s, [0, 0, pad_length, pad_length, 0, 0])          slice_start_position = max((self.window_size + 1) - length, 0)        ...

[View in documentation](modeling_vits.py_docs.md)

### `speaker_embedding_size`

Occurrences: 10

Context: ...ht_norm = nn.utils.weight_norm          if config.speaker_embedding_size != 0:             cond_layer = torch.nn.Conv1d(co...

[View in documentation](modeling_vits.py_docs.md)

### `speaker_embeddings`

Occurrences: 6

Context: ...value=speaker_id, device=self.device)             speaker_embeddings = self.embed_speaker(speaker_id).unsqueeze(-1)   ...

[View in documentation](modeling_vits.py_docs.md)

### `speaker_id`

Occurrences: 9

Context: ...tion_mask: Optional[torch.Tensor] = None,         speaker_id: Optional[int] = None,         output_attentions:...

[View in documentation](modeling_vits.py_docs.md)

### `speaking_rate`

Occurrences: 3

Context: ...ol the synthesised speech properties         self.speaking_rate = config.speaking_rate         self.noise_scale =...

[View in documentation](modeling_vits.py_docs.md)

### `spectrogram_bins`

Occurrences: 3

Context: ...ow_size          self.conv_pre = nn.Conv1d(config.spectrogram_bins, config.hidden_size, 1)         self.wavenet = Vi...

[View in documentation](modeling_vits.py_docs.md)

### `src_len`

Occurrences: 11

Context: ..._states = value_states.view(*proj_shape)          src_len = key_states.size(1)         attn_weights = torch...

[View in documentation](modeling_vits.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_vits.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ix = "vits"     main_input_name = "input_ids"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_vits.py_docs.md)

### `synced_gpus`

Occurrences: 2

Context: ...en_states = hidden_states * padding_mask          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_vits.py_docs.md)

### `t_act`

Occurrences: 2

Context: ...num_channels):     in_act = input_a + input_b     t_act = torch.tanh(in_act[:, :num_channels, :])     s_a...

[View in documentation](modeling_vits.py_docs.md)

### `tail_bound`

Occurrences: 19

Context: ... unnormalized_derivatives,     reverse=False,     tail_bound=5.0,     min_bin_width=1e-3,     min_bin_height=1...

[View in documentation](modeling_vits.py_docs.md)

### `text_encoder`

Occurrences: 4

Context: ...config)         self.config = config         self.text_encoder = VitsTextEncoder(config)         self.flow = Vit...

[View in documentation](modeling_vits.py_docs.md)

### `text_encoder_output`

Occurrences: 10

Context: ...e:             speaker_embeddings = None          text_encoder_output = self.text_encoder(             input_ids=input_...

[View in documentation](modeling_vits.py_docs.md)

### `tgt_len`

Occurrences: 14

Context: ...ion layer         # for the decoder          bsz, tgt_len, _ = hidden_states.size()          # get query pr...

[View in documentation](modeling_vits.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_vits.py_docs.md)

### `theta_one_minus_theta`

Occurrences: 7

Context: ...uts - input_cumwidths) / input_bin_widths         theta_one_minus_theta = theta * (1 - theta)          numerator = input_...

[View in documentation](modeling_vits.py_docs.md)

### `torch`

Occurrences: 150

Context: ...t Any, Optional, Union  import numpy as np import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_vits.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... return sampled, mean, log_stddev   # Copied from transformers.models.speecht5.modeling_speecht5.HifiGanResidual...

[View in documentation](modeling_vits.py_docs.md)

### `transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock`

Occurrences: 1

Context: ... return sampled, mean, log_stddev   # Copied from transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock class HifiGanResidualBlock(nn.Module):     def __...

[View in documentation](modeling_vits.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modeling_vits.py_docs.md)

### `unnormalized_derivatives`

Occurrences: 13

Context: ...nnormalized_widths,     unnormalized_heights,     unnormalized_derivatives,     reverse=False,     tail_bound=5.0,     min_b...

[View in documentation](modeling_vits.py_docs.md)

### `unnormalized_heights`

Occurrences: 9

Context: ..._spline(     inputs,     unnormalized_widths,     unnormalized_heights,     unnormalized_derivatives,     reverse=False,...

[View in documentation](modeling_vits.py_docs.md)

### `unnormalized_widths`

Occurrences: 10

Context: ...rained_rational_quadratic_spline(     inputs,     unnormalized_widths,     unnormalized_heights,     unnormalized_deriv...

[View in documentation](modeling_vits.py_docs.md)

### `upper_bound`

Occurrences: 6

Context: ...nants corresponding to the `outputs`.     """     upper_bound = tail_bound     lower_bound = -tail_bound      i...

[View in documentation](modeling_vits.py_docs.md)

### `upsample_initial_channel`

Occurrences: 5

Context: ...             config.flow_size,             config.upsample_initial_channel,             kernel_size=7,             stride=1,...

[View in documentation](modeling_vits.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 1

Context: ...e) in enumerate(zip(config.upsample_rates, config.upsample_kernel_sizes)):             self.upsampler.append(            ...

[View in documentation](modeling_vits.py_docs.md)

### `upsample_rate`

Occurrences: 3

Context: ... self.upsampler = nn.ModuleList()         for i, (upsample_rate, kernel_size) in enumerate(zip(config.upsample_ra...

[View in documentation](modeling_vits.py_docs.md)

### `upsample_rates`

Occurrences: 3

Context: ...el_sizes)         self.num_upsamples = len(config.upsample_rates)         self.conv_pre = nn.Conv1d(             c...

[View in documentation](modeling_vits.py_docs.md)

### `use_bias`

Occurrences: 4

Context: ...inear(self.embed_dim, self.embed_dim, bias=config.use_bias)         self.v_proj = nn.Linear(self.embed_dim, ...

[View in documentation](modeling_vits.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if labels is not None:             raise...

[View in documentation](modeling_vits.py_docs.md)

### `use_stochastic_duration_prediction`

Occurrences: 2

Context: ....decoder = VitsHifiGan(config)          if config.use_stochastic_duration_prediction:             self.duration_predictor = VitsStocha...

[View in documentation](modeling_vits.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...elf.embed_dim, bias=config.use_bias)         self.v_proj = nn.Linear(self.embed_dim, self.embed_dim, bias=...

[View in documentation](modeling_vits.py_docs.md)

### `valid_indices`

Occurrences: 5

Context: ...e=duration.dtype, device=duration.device)         valid_indices = indices.unsqueeze(0) < cum_duration         val...

[View in documentation](modeling_vits.py_docs.md)

### `value_relative_embeddings`

Occurrences: 2

Context: ...     if self.window_size is not None:             value_relative_embeddings = self._get_relative_embeddings(self.emb_rel_v, s...

[View in documentation](modeling_vits.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...hape(self.k_proj(hidden_states), -1, bsz)         value_states = self._shape(self.v_proj(hidden_states), -1, bsz...

[View in documentation](modeling_vits.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...g         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_size, config.pad_token_id)        ...

[View in documentation](modeling_vits.py_docs.md)

### `wavenet_dilation_rate`

Occurrences: 1

Context: ... range(num_layers):             dilation = config.wavenet_dilation_rate**i             padding = (config.wavenet_kernel_s...

[View in documentation](modeling_vits.py_docs.md)

### `wavenet_dropout`

Occurrences: 1

Context: ...leList()         self.dropout = nn.Dropout(config.wavenet_dropout)          if hasattr(nn.utils.parametrizations, "...

[View in documentation](modeling_vits.py_docs.md)

### `wavenet_kernel_size`

Occurrences: 2

Context: ...et_dilation_rate**i             padding = (config.wavenet_kernel_size * dilation - dilation) // 2             in_layer ...

[View in documentation](modeling_vits.py_docs.md)

### `weight_norm`

Occurrences: 21

Context: ...)          if hasattr(nn.utils.parametrizations, "weight_norm"):             weight_norm = nn.utils.parametriza...

[View in documentation](modeling_vits.py_docs.md)

### `window_size`

Occurrences: 10

Context: ...f.dropout = config.attention_dropout         self.window_size = config.window_size          self.head_dim = sel...

[View in documentation](modeling_vits.py_docs.md)

### `x_final`

Occurrences: 6

Context: ...eshape and slice out the padded elements.         x_final = x_flat.view([batch_heads, length + 1, 2 * lengt...

[View in documentation](modeling_vits.py_docs.md)

### `x_flat`

Occurrences: 8

Context: ...s so to add up to shape (len+1, 2*len-1).         x_flat = x.view([batch_heads, length * 2 * length])     ...

[View in documentation](modeling_vits.py_docs.md)

### `zeros_like`

Occurrences: 5

Context: ...mask = ~inside_interval_mask      outputs = torch.zeros_like(inputs)     log_abs_det = torch.zeros_like(inputs...

[View in documentation](modeling_vits.py_docs.md)

