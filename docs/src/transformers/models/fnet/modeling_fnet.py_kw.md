# Keywords: modeling_fnet.py

**File**: `src/transformers/models/fnet/modeling_fnet.py`
**Keywords extracted**: 200

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...m scipy import linalg  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_fnet.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...   ```python         >>> from transformers import AutoTokenizer, FNetForPreTraining         >>> import torch     ...

[View in documentation](modeling_fnet.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...utils import ...

[View in documentation](modeling_fnet.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutp...

[View in documentation](modeling_fnet.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutput,     ModelOutput,     Multipl...

[View in documentation](modeling_fnet.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->FNet class FNetIntermediate(nn.Module)...

[View in documentation](modeling_fnet.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->FNet class FNetOutput(nn.Module):     ...

[View in documentation](modeling_fnet.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler with Bert->FNet class FNetPooler(nn.Module):     ...

[View in documentation](modeling_fnet.py_docs.md)

### `BertPreTrainingHeads`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPreTrainingHeads with Bert->FNet class FNetPreTrainingHeads(nn.Mod...

[View in documentation](modeling_fnet.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->FNet class FNetPredictionHeadTransform...

[View in documentation](modeling_fnet.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 8

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...utils import auto_docstring, is...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetBasicFourierTransform`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class FNetBasicFourierTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetBasicOutput`

Occurrences: 2

Context: ...en_states).real         return (outputs,)   class FNetBasicOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetConfig`

Occurrences: 3

Context: ...ls import logging from .configuration_fnet import FNetConfig   logger = logging.get_logger(__name__)   # Adapt...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetEmbeddings`

Occurrences: 2

Context: ...ch.fft.fft(out, axis=axis)     return out   class FNetEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetEncoder`

Occurrences: 2

Context: ...urier_output)         return layer_output   class FNetEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetForMaskedLM`

Occurrences: 2

Context: ....hidden_states,         )   @auto_docstring class FNetForMaskedLM(FNetPreTrainedModel):     _tied_weights_keys = { ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetForMultipleChoice`

Occurrences: 2

Context: ...es=outputs.hidden_states)   @auto_docstring class FNetForMultipleChoice(FNetPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetForNextSentencePrediction`

Occurrences: 4

Context: ...on (classification)` head on top.     """ ) class FNetForNextSentencePrediction(FNetPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetForPreTraining`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`FNetForPreTraining`].     """ ) class FNetForPreTrainingOutput(Model...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetForPreTrainingOutput`

Occurrences: 3

Context: ...t type of [`FNetForPreTraining`].     """ ) class FNetForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetForQuestionAnswering`

Occurrences: 2

Context: ...es=outputs.hidden_states)   @auto_docstring class FNetForQuestionAnswering(FNetPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetForSequenceClassification`

Occurrences: 2

Context: ...     output) e.g. for GLUE tasks.     """ ) class FNetForSequenceClassification(FNetPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetForTokenClassification`

Occurrences: 2

Context: ...es=outputs.hidden_states)   @auto_docstring class FNetForTokenClassification(FNetPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetFourierTransform`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class FNetFourierTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetIntermediate`

Occurrences: 2

Context: ...eling_bert.BertIntermediate with Bert->FNet class FNetIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetLMPredictionHead`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class FNetLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetLayer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class FNetLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetModel`

Occurrences: 9

Context: ...orch.FloatTensor]] = None   @auto_docstring class FNetModel(FNetPreTrainedModel):     """      The model can ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetOnlyMLMHead`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class FNetOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetOnlyNSPHead`

Occurrences: 2

Context: ...deling_bert.BertOnlyNSPHead with Bert->FNet class FNetOnlyNSPHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetOutput`

Occurrences: 2

Context: ...rt.modeling_bert.BertOutput with Bert->FNet class FNetOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetPooler`

Occurrences: 2

Context: ...rt.modeling_bert.BertPooler with Bert->FNet class FNetPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetPreTrainedModel`

Occurrences: 10

Context: ...s, seq_relationship_score   @auto_docstring class FNetPreTrainedModel(PreTrainedModel):     config: FNetConfig     base...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetPreTrainingHeads`

Occurrences: 2

Context: ...g_bert.BertPreTrainingHeads with Bert->FNet class FNetPreTrainingHeads(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FNetPredictionHeadTransform`

Occurrences: 2

Context: ...BertPredictionHeadTransform with Bert->FNet class FNetPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fnet.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...onal*, returned when `labels` is provided, `torch.FloatTensor` of shape `(1,)`):         Total loss as the sum ...

[View in documentation](modeling_fnet.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...            " `labels` instead.",                 FutureWarning,             )             labels = kwargs.pop("n...

[View in documentation](modeling_fnet.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_fnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ng=utf-8 # Copyright 2021 Google Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_fnet.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_fnet.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_fnet.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...seModelOutputWithPooling,     MaskedLMOutput,     ModelOutput,     MultipleChoiceModelOutput,     NextSentenceP...

[View in documentation](modeling_fnet.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([FNetLayer(config) for _ in range(config.num_hidd...

[View in documentation](modeling_fnet.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...Pooling,     MaskedLMOutput,     ModelOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAns...

[View in documentation](modeling_fnet.py_docs.md)

### `NextSentencePredictorOutput`

Occurrences: 3

Context: ...  ModelOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_fnet.py_docs.md)

### `Optional`

Occurrences: 62

Context: ... from functools import partial from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_fnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_fnet.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_fnet.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch FNet model."""  import warnings from dataclasses ...

[View in documentation](modeling_fnet.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...ModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_fnet.py_docs.md)

### `SciPy`

Occurrences: 1

Context: ...            logging.warning(                     "SciPy is needed for DFT matrix calculation and is not f...

[View in documentation](modeling_fnet.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...ctorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_fnet.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor...

[View in documentation](modeling_fnet.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_fnet.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... and inputs_embeds is not None:             raise ValueError("You cannot specify both input_ids and inputs_emb...

[View in documentation](modeling_fnet.py_docs.md)

### `__init__`

Occurrences: 44

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_fnet.py_docs.md)

### `_init_fourier_transform`

Occurrences: 2

Context: ... config):         super().__init__()         self._init_fourier_transform(config)      def _init_fourier_transform(self, co...

[View in documentation](modeling_fnet.py_docs.md)

### `_two_dim_matmul`

Occurrences: 2

Context: .../google-research/blob/master/f_net/fourier.py def _two_dim_matmul(x, matrix_dim_one, matrix_dim_two):     """Applie...

[View in documentation](modeling_fnet.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...Ontanon.      """      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_fnet.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...t_hidden_states=False, return_dict=True):         all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_fnet.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import logging from .configuration_...

[View in documentation](modeling_fnet.py_docs.md)

### `auto_docstring`

Occurrences: 19

Context: ..., CrossEntropyLoss, MSELoss  from ...utils import auto_docstring, is_scipy_available   if is_scipy_available():   ...

[View in documentation](modeling_fnet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: FNetConfig     base_model_prefix = "fnet"     supports_gradient_checkpointing = Tr...

[View in documentation](modeling_fnet.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...prediction_logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         P...

[View in documentation](modeling_fnet.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_fnet.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_fnet.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_fnet.py_docs.md)

### `configuration_fnet`

Occurrences: 1

Context: ...ing_to_forward from ...utils import logging from .configuration_fnet import FNetConfig   logger = logging.get_logger(_...

[View in documentation](modeling_fnet.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...pointing = True   @dataclass @auto_docstring(     custom_intro="""     Output type of [`FNetForPreTraining`].   ...

[View in documentation](modeling_fnet.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...odel."""  import warnings from dataclasses import dataclass from functools import partial from typing import ...

[View in documentation](modeling_fnet.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: .... """PyTorch FNet model."""  import warnings from dataclasses import dataclass from functools import partial fr...

[View in documentation](modeling_fnet.py_docs.md)

### `dft_mat_hidden`

Occurrences: 2

Context: ...       self.register_buffer(                     "dft_mat_hidden", torch.tensor(linalg.dft(config.hidden_size), dt...

[View in documentation](modeling_fnet.py_docs.md)

### `dft_mat_seq`

Occurrences: 2

Context: ...       self.register_buffer(                     "dft_mat_seq", torch.tensor(linalg.dft(config.tpu_short_seq_le...

[View in documentation](modeling_fnet.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ..._shape, dtype=torch.long, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_fnet.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...   inputs_embeds=inputs_embeds,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_fnet.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_fnet.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_fnet.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_hi...

[View in documentation](modeling_fnet.py_docs.md)

### `f_net`

Occurrences: 3

Context: ...b.com/google-research/google-research/blob/master/f_net/fourier.py def _two_dim_matmul(x, matrix_dim_one,...

[View in documentation](modeling_fnet.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_fnet.py_docs.md)

### `fftn`

Occurrences: 4

Context: .../google-research/blob/master/f_net/fourier.py def fftn(x):     """     Applies n-dimensional Fast Fourie...

[View in documentation](modeling_fnet.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_fnet.py_docs.md)

### `forward`

Occurrences: 22

Context: ...=torch.long), persistent=False         )      def forward(self, input_ids=None, token_type_ids=None, positi...

[View in documentation](modeling_fnet.py_docs.md)

### `fourier_output`

Occurrences: 7

Context: ...  self_outputs = self.self(hidden_states)         fourier_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_fnet.py_docs.md)

### `fourier_transform`

Occurrences: 5

Context: ...g.use_tpu_fourier_optimizations:             self.fourier_transform = partial(torch.fft.fftn, dim=(1, 2))         eli...

[View in documentation](modeling_fnet.py_docs.md)

### `from`

Occurrences: 28

Context: ...cense. """PyTorch FNet model."""  import warnings from dataclasses import dataclass from functools impor...

[View in documentation](modeling_fnet.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("google/fnet-base")         >>> model = FNetForPr...

[View in documentation](modeling_fnet.py_docs.md)

### `functools`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from functools import partial from typing import Optional, Union...

[View in documentation](modeling_fnet.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_fnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_fnet import FNetConfig   logger = logging.get_logger(__name__)   # Adapted from https://github.com/goo...

[View in documentation](modeling_fnet.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_fnet.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(self, hidden_states, out...

[View in documentation](modeling_fnet.py_docs.md)

### `here`

Occurrences: 1

Context: ... from the nightly versions, getting the vmap from here:         # https://pytorch.org/docs/master/genera...

[View in documentation](modeling_fnet.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_fnet.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...en_size)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_fnet.py_docs.md)

### `hidden_size`

Occurrences: 24

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_fnet.py_docs.md)

### `hidden_states`

Occurrences: 66

Context: ...f.fourier_transform = fftn      def forward(self, hidden_states):         # NOTE: We do not use torch.vmap as it ...

[View in documentation](modeling_fnet.py_docs.md)

### `https`

Occurrences: 5

Context: ...r = logging.get_logger(__name__)   # Adapted from https://github.com/google-research/google-research/blob...

[View in documentation](modeling_fnet.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_fnet.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_fnet.py_docs.md)

### `input_ids`

Occurrences: 42

Context: ...persistent=False         )      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, inp...

[View in documentation](modeling_fnet.py_docs.md)

### `input_shape`

Occurrences: 10

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_fnet.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...r_norm_eps)      def forward(self, hidden_states, input_tensor):         hidden_states = self.LayerNorm(input_te...

[View in documentation](modeling_fnet.py_docs.md)

### `inputs_embeds`

Occurrences: 42

Context: ...ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_fnet.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_fnet.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...feed_forward_chunk(self, fourier_output):         intermediate_output = self.intermediate(fourier_output)         layer...

[View in documentation](modeling_fnet.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_fnet.py_docs.md)

### `is_scipy_available`

Occurrences: 3

Context: ...ss, MSELoss  from ...utils import auto_docstring, is_scipy_available   if is_scipy_available():     from scipy import ...

[View in documentation](modeling_fnet.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...if v is not None)          return BaseModelOutput(last_hidden_state=hidden_states, hidden_states=all_hidden_states)  ...

[View in documentation](modeling_fnet.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...if output_hidden_states else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_fnet.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         # NOTE: This is the project layer and wi...

[View in documentation](modeling_fnet.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...fourier_output = self_fourier_outputs[0]          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_fnet.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states)              hidden...

[View in documentation](modeling_fnet.py_docs.md)

### `linalg`

Occurrences: 3

Context: ...   if is_scipy_available():     from scipy import linalg  from ...activations import ACT2FN from ...modeli...

[View in documentation](modeling_fnet.py_docs.md)

### `logging`

Occurrences: 3

Context: ...rt apply_chunking_to_forward from ...utils import logging from .configuration_fnet import FNetConfig   logg...

[View in documentation](modeling_fnet.py_docs.md)

### `loss_fct`

Occurrences: 21

Context: ... and next_sentence_label is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_fnet.py_docs.md)

### `masked_lm_loss`

Occurrences: 7

Context: ...        loss_fct = CrossEntropyLoss()             masked_lm_loss = loss_fct(prediction_scores.view(-1, self.config...

[View in documentation](modeling_fnet.py_docs.md)

### `matrix_dim_one`

Occurrences: 7

Context: ...ob/master/f_net/fourier.py def _two_dim_matmul(x, matrix_dim_one, matrix_dim_two):     """Applies 2D matrix multip...

[View in documentation](modeling_fnet.py_docs.md)

### `matrix_dim_two`

Occurrences: 5

Context: ...fourier.py def _two_dim_matmul(x, matrix_dim_one, matrix_dim_two):     """Applies 2D matrix multiplication to 3D i...

[View in documentation](modeling_fnet.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_fnet.py_docs.md)

### `modeling_bert`

Occurrences: 6

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->FNet class FNetInterm...

[View in documentation](modeling_fnet.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...linalg  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_fnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_fnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_fnet.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_fnet.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_fnet.py_docs.md)

### `next_sentence`

Occurrences: 2

Context: ...a restaurant, is presented unsliced."         >>> next_sentence = "The sky is blue due to the shorter wavelength ...

[View in documentation](modeling_fnet.py_docs.md)

### `next_sentence_label`

Occurrences: 7

Context: ...   labels: Optional[torch.Tensor] = None,         next_sentence_label: Optional[torch.Tensor] = None,         output_hi...

[View in documentation](modeling_fnet.py_docs.md)

### `next_sentence_loss`

Occurrences: 7

Context: ....config.vocab_size), labels.view(-1))             next_sentence_loss = loss_fct(seq_relationship_score.view(-1, 2), ne...

[View in documentation](modeling_fnet.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_fnet.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...duleList([FNetLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_fnet.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.fnet = FNetModel...

[View in documentation](modeling_fnet.py_docs.md)

### `output_hidden_states`

Occurrences: 32

Context: ...ing = False      def forward(self, hidden_states, output_hidden_states=False, return_dict=True):         all_hidden_stat...

[View in documentation](modeling_fnet.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_fnet.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_fnet.py_docs.md)

### `partial`

Occurrences: 3

Context: ...ataclasses import dataclass from functools import partial from typing import Optional, Union  import torch ...

[View in documentation](modeling_fnet.py_docs.md)

### `pooled_output`

Occurrences: 20

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_fnet.py_docs.md)

### `pooler_output`

Occurrences: 4

Context: ...    sequence_output = encoder_outputs[0]          pooler_output = self.pooler(sequence_output) if self.pooler is ...

[View in documentation](modeling_fnet.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_fnet.py_docs.md)

### `position_ids`

Occurrences: 38

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_fnet.py_docs.md)

### `post_init`

Occurrences: 8

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_fnet.py_docs.md)

### `prediction_logits`

Occurrences: 5

Context: ...nce prediction         (classification) loss.     prediction_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_fnet.py_docs.md)

### `prediction_scores`

Occurrences: 12

Context: ...      def forward(self, sequence_output):         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_fnet.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_fnet.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_fnet.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...       self.fnet = FNetModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_fnet.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_fnet.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_fnet.py_docs.md)

### `return_dict`

Occurrences: 58

Context: ...(self, hidden_states, output_hidden_states=False, return_dict=True):         all_hidden_states = () if output_h...

[View in documentation](modeling_fnet.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_fnet.py_docs.md)

### `scipy`

Occurrences: 1

Context: ...ipy_available   if is_scipy_available():     from scipy import linalg  from ...activations import ACT2FN ...

[View in documentation](modeling_fnet.py_docs.md)

### `self_fourier_outputs`

Occurrences: 2

Context: ...g)      def forward(self, hidden_states):         self_fourier_outputs = self.fourier(hidden_states)         fourier_out...

[View in documentation](modeling_fnet.py_docs.md)

### `self_outputs`

Occurrences: 2

Context: ...g)      def forward(self, hidden_states):         self_outputs = self.self(hidden_states)         fourier_output...

[View in documentation](modeling_fnet.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1  # The dimension which has the sequence lengt...

[View in documentation](modeling_fnet.py_docs.md)

### `seq_length`

Occurrences: 13

Context: ... matrix multiplication to 3D input arrays."""     seq_length = x.shape[1]     matrix_dim_one = matrix_dim_one[...

[View in documentation](modeling_fnet.py_docs.md)

### `seq_relationship`

Occurrences: 4

Context: ... config):         super().__init__()         self.seq_relationship = nn.Linear(config.hidden_size, 2)      def forwa...

[View in documentation](modeling_fnet.py_docs.md)

### `seq_relationship_logits`

Occurrences: 5

Context: ...es for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor` of shape `(batch_size, 2)`):...

[View in documentation](modeling_fnet.py_docs.md)

### `seq_relationship_score`

Occurrences: 8

Context: ...2)      def forward(self, pooled_output):         seq_relationship_score = self.seq_relationship(pooled_output)         re...

[View in documentation](modeling_fnet.py_docs.md)

### `seq_relationship_scores`

Occurrences: 4

Context: ...   )          pooled_output = outputs[1]          seq_relationship_scores = self.cls(pooled_output)          next_sentence_...

[View in documentation](modeling_fnet.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_fnet.py_docs.md)

### `sequence_output`

Occurrences: 18

Context: ...etLMPredictionHead(config)      def forward(self, sequence_output):         prediction_scores = self.predictions(se...

[View in documentation](modeling_fnet.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_fnet.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_fnet.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_fnet.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_fnet.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_fnet.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_fnet.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ig: FNetConfig     base_model_prefix = "fnet"     supports_gradient_checkpointing = True   @dataclass @auto_docstring(     custom_i...

[View in documentation](modeling_fnet.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_fnet.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_fnet.py_docs.md)

### `token_type_ids`

Occurrences: 44

Context: ...    )          self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_fnet.py_docs.md)

### `torch`

Occurrences: 94

Context: ...artial from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_fnet.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_fnet.py_docs.md)

### `total_loss`

Occurrences: 10

Context: ...self.cls(sequence_output, pooled_output)          total_loss = None         if labels is not None and next_sen...

[View in documentation](modeling_fnet.py_docs.md)

### `tpu_short_seq_length`

Occurrences: 3

Context: ...    "dft_mat_seq", torch.tensor(linalg.dft(config.tpu_short_seq_length), dtype=torch.complex64)                 )       ...

[View in documentation](modeling_fnet.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_fnet.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...r_output,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with B...

[View in documentation](modeling_fnet.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...r_output,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->FNet class FNetIntermediate(nn.Module)...

[View in documentation](modeling_fnet.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyNSPHead`

Occurrences: 1

Context: ...         return prediction_scores   # Copied from transformers.models.bert.modeling_bert.BertOnlyNSPHead with Bert->FNet class FNetOnlyNSPHead(nn.Module):...

[View in documentation](modeling_fnet.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->FNet class FNetOutput(nn.Module):     ...

[View in documentation](modeling_fnet.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ... hidden_states=all_hidden_states)   # Copied from transformers.models.bert.modeling_bert.BertPooler with Bert->FNet class FNetPooler(nn.Module):     ...

[View in documentation](modeling_fnet.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPreTrainingHeads`

Occurrences: 1

Context: ...    return seq_relationship_score   # Copied from transformers.models.bert.modeling_bert.BertPreTrainingHeads with Bert->FNet class FNetPreTrainingHeads(nn.Mod...

[View in documentation](modeling_fnet.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...put)         return pooled_output   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->FNet class FNetPredictionHeadTransform...

[View in documentation](modeling_fnet.py_docs.md)

### `two_dim_matmul`

Occurrences: 2

Context: .../google-research/blob/master/f_net/fourier.py def two_dim_matmul(x, matrix_dim_one, matrix_dim_two):     return _t...

[View in documentation](modeling_fnet.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_fnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port dataclass from functools import partial from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_fnet.py_docs.md)

### `use_return_dict`

Occurrences: 8

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_fnet.py_docs.md)

### `use_tpu_fourier_optimizations`

Occurrences: 2

Context: ...er_transform(self, config):         if not config.use_tpu_fourier_optimizations:             self.fourier_transform = partial(tor...

[View in documentation](modeling_fnet.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_fnet.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...er the License. """PyTorch FNet model."""  import warnings from dataclasses import dataclass from functools ...

[View in documentation](modeling_fnet.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_fnet.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_fnet.py_docs.md)

