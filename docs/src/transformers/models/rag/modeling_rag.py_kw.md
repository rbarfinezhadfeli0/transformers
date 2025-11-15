# Keywords: modeling_rag.py

**File**: `src/transformers/models/rag/modeling_rag.py`
**Keywords extracted**: 247

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...            from ..auto.configuration_auto import AutoConfig                  question_encoder_config, kwargs_...

[View in documentation](modeling_rag.py_docs.md)

### `AutoModel`

Occurrences: 4

Context: ...   )             from ..auto.modeling_auto import AutoModel              if "config" not in kwargs_question_e...

[View in documentation](modeling_rag.py_docs.md)

### `AutoModelForSeq2SeqLM`

Occurrences: 4

Context: ...   )             from ..auto.modeling_auto import AutoModelForSeq2SeqLM              if "config" not in kwargs_generator:...

[View in documentation](modeling_rag.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...   ```python         >>> from transformers import AutoTokenizer, RagRetriever, RagModel         >>> import torch ...

[View in documentation](modeling_rag.py_docs.md)

### `BoolTensor`

Occurrences: 6

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_rag.py_docs.md)

### `Cache`

Occurrences: 10

Context: ... from torch import nn  from ...cache_utils import Cache, EncoderDecoderCache from ...configuration_utils ...

[View in documentation](modeling_rag.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...l implementation."""  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_rag.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 2

Context: ...orch import nn  from ...cache_utils import Cache, EncoderDecoderCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modeling_rag.py_docs.md)

### `FloatTensor`

Occurrences: 79

Context: ...ginOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_rag.py_docs.md)

### `GENERATION_MODES_MAPPING`

Occurrences: 2

Context: ...ppingCriteriaList from ...generation.utils import GENERATION_MODES_MAPPING from ...modeling_outputs import ModelOutput from ...

[View in documentation](modeling_rag.py_docs.md)

### `GenerationConfig`

Occurrences: 5

Context: ...import PreTrainedConfig from ...generation import GenerationConfig, GenerationMixin, GenerationMode, LogitsProcessor...

[View in documentation](modeling_rag.py_docs.md)

### `GenerationMixin`

Occurrences: 5

Context: ...onfig from ...generation import GenerationConfig, GenerationMixin, GenerationMode, LogitsProcessorList, StoppingCri...

[View in documentation](modeling_rag.py_docs.md)

### `GenerationMode`

Occurrences: 5

Context: ...eration import GenerationConfig, GenerationMixin, GenerationMode, LogitsProcessorList, StoppingCriteriaList from ....

[View in documentation](modeling_rag.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2020, The RAG Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_rag.py_docs.md)

### `LogitsProcessorList`

Occurrences: 4

Context: ...enerationConfig, GenerationMixin, GenerationMode, LogitsProcessorList, StoppingCriteriaList from ...generation.utils im...

[View in documentation](modeling_rag.py_docs.md)

### `LongTensor`

Occurrences: 56

Context: ...  the `doc_scores`.     retrieved_doc_ids (`torch.LongTensor` of shape `(batch_size, config.n_docs)`, *optiona...

[View in documentation](modeling_rag.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...ION_MODES_MAPPING from ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_rag.py_docs.md)

### `Optional`

Occurrences: 117

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_rag.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...erDecoderCache from ...configuration_utils import PreTrainedConfig from ...generation import GenerationConfig, Gener...

[View in documentation](modeling_rag.py_docs.md)

### `PreTrainedModel`

Occurrences: 19

Context: ... import ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_rag.py_docs.md)

### `RagConfig`

Occurrences: 9

Context: ...docstring, logging from .configuration_rag import RagConfig from .retrieval_rag import RagRetriever   logger ...

[View in documentation](modeling_rag.py_docs.md)

### `RagModel`

Occurrences: 12

Context: ...   ```python         >>> from transformers import RagModel          >>> # initialize a RAG from two pretrain...

[View in documentation](modeling_rag.py_docs.md)

### `RagPreTrainedModel`

Occurrences: 5

Context: ... indexed dataset.     """ ) @auto_docstring class RagPreTrainedModel(PreTrainedModel):     config: RagConfig     base_...

[View in documentation](modeling_rag.py_docs.md)

### `RagRetriever`

Occurrences: 33

Context: ...n_rag import RagConfig from .retrieval_rag import RagRetriever   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_rag.py_docs.md)

### `RagSequenceForGeneration`

Occurrences: 5

Context: ...ginalization in the forward pass.     """ ) class RagSequenceForGeneration(RagPreTrainedModel):     def __init__(         se...

[View in documentation](modeling_rag.py_docs.md)

### `RagTokenForGeneration`

Occurrences: 5

Context: ...ginalization in the forward pass.     """ ) class RagTokenForGeneration(RagPreTrainedModel, GenerationMixin):     def __i...

[View in documentation](modeling_rag.py_docs.md)

### `RetrievAugLMMarginOutput`

Occurrences: 5

Context: ...nted marginalized models outputs.     """ ) class RetrievAugLMMarginOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_rag.py_docs.md)

### `RetrievAugLMOutput`

Occurrences: 3

Context: ..., ...]] = None   @dataclass @auto_docstring class RetrievAugLMOutput(ModelOutput):     r"""     logits (`torch.FloatTe...

[View in documentation](modeling_rag.py_docs.md)

### `StoppingCriteriaList`

Occurrences: 4

Context: ...rationMixin, GenerationMode, LogitsProcessorList, StoppingCriteriaList from ...generation.utils import GENERATION_MODES_...

[View in documentation](modeling_rag.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ionMode.BEAM_SAMPLE,         ]:             raise ValueError(                 f"RAG model is not compatible wi...

[View in documentation](modeling_rag.py_docs.md)

### `__init__`

Occurrences: 7

Context: ...guments will be passed to the underlying model's `__init__` method.             retriever ([`RagRetriever`],...

[View in documentation](modeling_rag.py_docs.md)

### `_cat_and_pad`

Occurrences: 2

Context: ...ut_sequences[top_cand_inds])          return self._cat_and_pad(hypos, pad_token_id=self.config.generator.pad_tok...

[View in documentation](modeling_rag.py_docs.md)

### `_mask_pads`

Occurrences: 4

Context: ... target[:, 0].eq(bos_token_id).all()          def _mask_pads(ll, smooth_obj):             pad_mask = target.eq...

[View in documentation](modeling_rag.py_docs.md)

### `_reorder_cache`

Occurrences: 2

Context: ...f.rag.question_encoder      @staticmethod     def _reorder_cache(past_key_values, beam_idx):         """Reorders c...

[View in documentation](modeling_rag.py_docs.md)

### `_reorder_stacked`

Occurrences: 3

Context: ...e of the extra dimension for docs"""          def _reorder_stacked(hidden_states, new_order):             n_docs = h...

[View in documentation](modeling_rag.py_docs.md)

### `_temporary_reorder_cache`

Occurrences: 1

Context: ...    # Auxiliary functions for beam search     def _temporary_reorder_cache(self, past_key_values, beam_idx):         # RAG s...

[View in documentation](modeling_rag.py_docs.md)

### `arguments`

Occurrences: 8

Context: .../`.              model_args (remaining positional arguments, *optional*):                 All remaining posit...

[View in documentation](modeling_rag.py_docs.md)

### `attention_mask`

Occurrences: 25

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         encoder_o...

[View in documentation](modeling_rag.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_rag import RagConfig...

[View in documentation](modeling_rag.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: RagConfig     base_model_prefix = "rag"     _supports_flash_attn = True     _supp...

[View in documentation](modeling_rag.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...   ... )         >>> generated_string = tokenizer.batch_decode(generated, skip_special_tokens=True)         ```"...

[View in documentation](modeling_rag.py_docs.md)

### `batch_id`

Occurrences: 2

Context: ...ts `inputs_ids` and the batch ID                 `batch_id`. It has to return a list with the allowed tokens...

[View in documentation](modeling_rag.py_docs.md)

### `batch_size`

Occurrences: 75

Context: ... loss.     logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         P...

[View in documentation](modeling_rag.py_docs.md)

### `beam_idx`

Occurrences: 5

Context: ...ticmethod     def _reorder_cache(past_key_values, beam_idx):         """Reorders cache for generation. BART-...

[View in documentation](modeling_rag.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...cs is not None else self.config.n_docs          # bos_token_id is None for T5         bos_token_id = self.config...

[View in documentation](modeling_rag.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...Union  import torch from torch import nn  from ...cache_utils import Cache, EncoderDecoderCache from ...configu...

[View in documentation](modeling_rag.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...he License. """RAG model implementation."""  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_rag.py_docs.md)

### `config_class`

Occurrences: 2

Context: ... else:             assert isinstance(config, self.config_class), f"config: {config} has to be of type {self.conf...

[View in documentation](modeling_rag.py_docs.md)

### `configuration_auto`

Occurrences: 2

Context: ...rgs_question_encoder:                 from ..auto.configuration_auto import AutoConfig                  question_encod...

[View in documentation](modeling_rag.py_docs.md)

### `configuration_rag`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_rag import RagConfig from .retrieval_rag import RagRe...

[View in documentation](modeling_rag.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e_utils import Cache, EncoderDecoderCache from ...configuration_utils import PreTrainedConfig from ...generation import...

[View in documentation](modeling_rag.py_docs.md)

### `context_attention_mask`

Occurrences: 66

Context: ... question encoder input_ids by the retriever.     context_attention_mask (`torch.LongTensor` of shape `(batch_size * confi...

[View in documentation](modeling_rag.py_docs.md)

### `context_encoder_training`

Occurrences: 4

Context: ...tor          self.ctx_encoder = None         self.context_encoder_training = False      @auto_docstring     def forward(    ...

[View in documentation](modeling_rag.py_docs.md)

### `context_input_ids`

Occurrences: 85

Context: ...mbedded documents retrieved by the retriever.     context_input_ids (`torch.LongTensor` of shape `(batch_size * confi...

[View in documentation](modeling_rag.py_docs.md)

### `cross_attention_cache`

Occurrences: 2

Context: ...].values,                         past_key_values.cross_attention_cache.layers[idx].keys,                         past_ke...

[View in documentation](modeling_rag.py_docs.md)

### `cross_attention_k`

Occurrences: 2

Context: ...              self_attention_k, self_attention_v, cross_attention_k, cross_attention_v = (                     _reord...

[View in documentation](modeling_rag.py_docs.md)

### `cross_attention_v`

Occurrences: 2

Context: ...attention_k, self_attention_v, cross_attention_k, cross_attention_v = (                     _reorder_stacked(x, beam_...

[View in documentation](modeling_rag.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...           generator_cross_attentions=gen_outputs.cross_attentions,         )   @auto_docstring(     custom_intro=""...

[View in documentation](modeling_rag.py_docs.md)

### `ctx_encoder`

Occurrences: 9

Context: ...         self.generator = generator          self.ctx_encoder = None         self.context_encoder_training = Fa...

[View in documentation](modeling_rag.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for retriever augmented margin...

[View in documentation](modeling_rag.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_rag.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...on."""  from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_rag.py_docs.md)

### `decoder_attention_mask`

Occurrences: 15

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         past_...

[View in documentation](modeling_rag.py_docs.md)

### `decoder_attentions`

Occurrences: 1

Context: ...             generator_dec_attentions=gen_outputs.decoder_attentions,             generator_cross_attentions=gen_outpu...

[View in documentation](modeling_rag.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ...          generator_dec_hidden_states=gen_outputs.decoder_hidden_states,             generator_dec_attentions=gen_outputs...

[View in documentation](modeling_rag.py_docs.md)

### `decoder_input_ids`

Occurrences: 32

Context: ...[tuple[tuple[torch.FloatTensor]]] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modeling_rag.py_docs.md)

### `decoder_start_token_id`

Occurrences: 2

Context: ...nfig.num_beams, 1),             generation_config.decoder_start_token_id,             dtype=torch.long,             device...

[View in documentation](modeling_rag.py_docs.md)

### `decoding_method`

Occurrences: 2

Context: ... to access the unbound class-level method         decoding_method = getattr(type(self), GENERATION_MODES_MAPPING[ge...

[View in documentation](modeling_rag.py_docs.md)

### `different`

Occurrences: 1

Context: ...hether or not to deduplicate the generations from different context documents for a given input. Has         ...

[View in documentation](modeling_rag.py_docs.md)

### `do_deduplication`

Occurrences: 8

Context: ...ores: Optional[torch.FloatTensor] = None,         do_deduplication: Optional[bool] = None,  # defaults to True      ...

[View in documentation](modeling_rag.py_docs.md)

### `do_marginalize`

Occurrences: 9

Context: ...       **kwargs,     ):         # Overwritten -- `do_marginalize` is explicitly set in the output          if past...

[View in documentation](modeling_rag.py_docs.md)

### `doc_ids`

Occurrences: 2

Context: ...ask"],                         retriever_outputs["doc_ids"],                     )                      con...

[View in documentation](modeling_rag.py_docs.md)

### `doc_logprobs`

Occurrences: 4

Context: ...tch_size x n_docs x tgt_len x #vocab_size         doc_logprobs = nn.functional.log_softmax(doc_scores, dim=1).un...

[View in documentation](modeling_rag.py_docs.md)

### `doc_scores`

Occurrences: 76

Context: ... documents for         each vocabulary token.     doc_scores (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_rag.py_docs.md)

### `docs_dict`

Occurrences: 10

Context: ...put_ids)[0]         >>> # 2. Retrieve         >>> docs_dict = retriever(input_ids.numpy(), question_hidden_st...

[View in documentation](modeling_rag.py_docs.md)

### `documents`

Occurrences: 37

Context: ...head. The score is possibly marginalized over all documents for         each vocabulary token.     doc_scores...

[View in documentation](modeling_rag.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...             generator_enc_attentions=gen_outputs.encoder_attentions,             generator_dec_hidden_states=gen_outp...

[View in documentation](modeling_rag.py_docs.md)

### `encoder_hidden_states`

Occurrences: 1

Context: ...          generator_enc_hidden_states=gen_outputs.encoder_hidden_states,             generator_enc_attentions=gen_outputs...

[View in documentation](modeling_rag.py_docs.md)

### `encoder_input_ids`

Occurrences: 1

Context: ..._ids_seq_length=input_ids_seq_length,             encoder_input_ids=context_input_ids,             prefix_allowed_tok...

[View in documentation](modeling_rag.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...      generator_enc_last_hidden_state=gen_outputs.encoder_last_hidden_state,             generator_enc_hidden_states=gen_outp...

[View in documentation](modeling_rag.py_docs.md)

### `encoder_outputs`

Occurrences: 24

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_rag.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...ll batches             finished early due to the `eos_token_id`.         """          n_docs = n_docs if n_docs ...

[View in documentation](modeling_rag.py_docs.md)

### `eps_i`

Occurrences: 4

Context: ...         smooth_loss = smooth_loss.sum()          eps_i = epsilon / rag_logprobs.size(-1)         loss = ...

[View in documentation](modeling_rag.py_docs.md)

### `exclude_bos_score`

Occurrences: 12

Context: ... output_retrieved: Optional[bool] = None,         exclude_bos_score: Optional[bool] = None,         reduce_loss: Opti...

[View in documentation](modeling_rag.py_docs.md)

### `extend_enc_output`

Occurrences: 3

Context: ...encoder_outputs["last_hidden_state"]          def extend_enc_output(tensor, num_beams=None):             # split into...

[View in documentation](modeling_rag.py_docs.md)

### `first_token_scores`

Occurrences: 2

Context: ...)          # RAG-sequence marginalization         first_token_scores = seq_logprobs[:, :, :1, :]         second_token_...

[View in documentation](modeling_rag.py_docs.md)

### `forward`

Occurrences: 24

Context: ...der_training = False      @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_rag.py_docs.md)

### `from`

Occurrences: 51

Context: ...der the License. """RAG model implementation."""  from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_rag.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...toModel              question_encoder = AutoModel.from_config(config.question_encoder)          if generator is...

[View in documentation](modeling_rag.py_docs.md)

### `from_pretrained`

Occurrences: 16

Context: ...oad fine-tuned model         >>> model = RagModel.from_pretrained("./rag")         ```"""          kwargs_question_...

[View in documentation](modeling_rag.py_docs.md)

### `from_pretrained_question_encoder_generator`

Occurrences: 2

Context: ...  _supports_sdpa = True      @classmethod     def from_pretrained_question_encoder_generator(         cls,         question_encoder_pretrained...

[View in documentation](modeling_rag.py_docs.md)

### `from_question_encoder_generator_configs`

Occurrences: 4

Context: ...if config is None:             config = RagConfig.from_question_encoder_generator_configs(                 question_encoder.config, generat...

[View in documentation](modeling_rag.py_docs.md)

### `gen_outputs`

Occurrences: 9

Context: ...on_mask.repeat_interleave(n_docs, dim=0)          gen_outputs = self.generator(             input_ids=context_i...

[View in documentation](modeling_rag.py_docs.md)

### `generate`

Occurrences: 16

Context: ...gth)`, *optional*):             Default behavior: generate a tensor that ignores pad tokens in `decoder_inpu...

[View in documentation](modeling_rag.py_docs.md)

### `generate_config`

Occurrences: 1

Context: ...nal*):                 Ad hoc parametrization of `generate_config` and/or additional model-specific kwargs that wil...

[View in documentation](modeling_rag.py_docs.md)

### `generated_string`

Occurrences: 1

Context: ... doc_scores=doc_scores,         ... )         >>> generated_string = tokenizer.batch_decode(generated, skip_special_...

[View in documentation](modeling_rag.py_docs.md)

### `generation_config`

Occurrences: 27

Context: ...ne,         n_docs: Optional[int] = None,         generation_config: Optional[GenerationConfig] = None,         prefi...

[View in documentation](modeling_rag.py_docs.md)

### `generation_mode`

Occurrences: 6

Context: ...g, use_model_defaults, **kwargs         )         generation_mode = generation_config.get_generation_mode()        ...

[View in documentation](modeling_rag.py_docs.md)

### `generation_mode_kwargs`

Occurrences: 4

Context: ...n_config` and kwargs that might update it         generation_mode_kwargs = self._extract_generation_mode_kwargs(None, kwar...

[View in documentation](modeling_rag.py_docs.md)

### `generator`

Occurrences: 84

Context: ...den-states at the output of the last layer of the generator encoder of the model.     generator_enc_hidden_st...

[View in documentation](modeling_rag.py_docs.md)

### `generator_config`

Occurrences: 2

Context: ...iguration_auto import AutoConfig                  generator_config, kwargs_generator = AutoConfig.from_pretrained(  ...

[View in documentation](modeling_rag.py_docs.md)

### `generator_cross_attentions`

Occurrences: 9

Context: ...         average in the self-attention heads.     generator_cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_rag.py_docs.md)

### `generator_dec_attentions`

Occurrences: 9

Context: ...ach layer plus the initial embedding outputs.     generator_dec_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_rag.py_docs.md)

### `generator_dec_hidden_states`

Occurrences: 9

Context: ...         average in the self-attention heads.     generator_dec_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_rag.py_docs.md)

### `generator_enc_attentions`

Occurrences: 12

Context: ...ach layer plus the initial embedding outputs.     generator_enc_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_rag.py_docs.md)

### `generator_enc_hidden_states`

Occurrences: 12

Context: ... layer of the generator encoder of the model.     generator_enc_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_rag.py_docs.md)

### `generator_enc_last_hidden_state`

Occurrences: 15

Context: ...         average in the self-attention heads.     generator_enc_last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_rag.py_docs.md)

### `generator_input_ids`

Occurrences: 3

Context: ...first, generate beams from documents:             generator_input_ids = context_input_ids[index * n_docs : (index + 1) ...

[View in documentation](modeling_rag.py_docs.md)

### `generator_model`

Occurrences: 1

Context: ..._name_or_path is not None, (                 "If `generator_model` is not defined as an argument, a `generator_pret...

[View in documentation](modeling_rag.py_docs.md)

### `generator_pretrained_model_name_or_path`

Occurrences: 6

Context: ...model_name_or_path: Optional[str] = None,         generator_pretrained_model_name_or_path: Optional[str] = None,         retriever: Optiona...

[View in documentation](modeling_rag.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...] // n_docs          encoder = self.rag.generator.get_encoder()         encoder_outputs = encoder(input_ids=con...

[View in documentation](modeling_rag.py_docs.md)

### `get_generation_mode`

Occurrences: 1

Context: ...    )         generation_mode = generation_config.get_generation_mode()         if generation_mode not in [            ...

[View in documentation](modeling_rag.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...beam_idx)         return past_key_values      def get_input_embeddings(self):         return self.rag.generator.get_inpu...

[View in documentation](modeling_rag.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rieval_rag import RagRetriever   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_rag.py_docs.md)

### `get_nll`

Occurrences: 4

Context: ...   if labels is not None:             loss = self.get_nll(                 outputs.logits,                 ...

[View in documentation](modeling_rag.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...elf.rag.generator.get_input_embeddings()      def get_output_embeddings(self):         return self.rag.generator.get_outp...

[View in documentation](modeling_rag.py_docs.md)

### `has_to_retrieve`

Occurrences: 4

Context: ...       # whether retriever has to be used         has_to_retrieve = (             self.retriever is not None       ...

[View in documentation](modeling_rag.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...loatTensor` of shape `(batch_size, config.n_docs, hidden_size)`, *optional*, returned when *output_retrieved=Tr...

[View in documentation](modeling_rag.py_docs.md)

### `hidden_states`

Occurrences: 10

Context: ...question_enc_hidden_states = question_enc_outputs.hidden_states             question_enc_attentions = question_en...

[View in documentation](modeling_rag.py_docs.md)

### `index_name`

Occurrences: 3

Context: ...ained(         ...     "facebook/rag-token-base", index_name="exact", use_dummy_dataset=True         ... )    ...

[View in documentation](modeling_rag.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...pe[1:])             hidden_states = hidden_states.index_select(0, new_order)             result = hidden_states....

[View in documentation](modeling_rag.py_docs.md)

### `individual_attention_mask`

Occurrences: 4

Context: ...(num_candidates*n_docs, max_len)                  individual_attention_mask = context_attention_mask[index * n_docs : (index ...

[View in documentation](modeling_rag.py_docs.md)

### `individual_doc_scores`

Occurrences: 4

Context: ...n_mask.repeat(num_candidates, 1)                  individual_doc_scores = doc_scores[index : (index + 1), :]  # doc_score...

[View in documentation](modeling_rag.py_docs.md)

### `individual_input_ids`

Occurrences: 2

Context: ....)` function."                 )                  individual_input_ids = generator_input_ids.repeat(                    ...

[View in documentation](modeling_rag.py_docs.md)

### `input_ids`

Occurrences: 85

Context: ... the retrieved documents and the question encoder input_ids by the retriever.     context_attention_mask (`to...

[View in documentation](modeling_rag.py_docs.md)

### `input_ids_seq_length`

Occurrences: 3

Context: ...next(self.parameters()).device,         )         input_ids_seq_length = input_ids.shape[-1]         last_hidden_state =...

[View in documentation](modeling_rag.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...aint is applied. This function takes 2 arguments `inputs_ids` and the batch ID                 `batch_id`. It ...

[View in documentation](modeling_rag.py_docs.md)

### `is_generator`

Occurrences: 1

Context: ...level is made         # by the value of the flag `is_generator` that we need to set correctly.         question_...

[View in documentation](modeling_rag.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains precomputed hidden-states (ke...

[View in documentation](modeling_rag.py_docs.md)

### `kwargs`

Occurrences: 30

Context: ...triever: Optional[RagRetriever] = None,         **kwargs,     ) -> PreTrainedModel:         r"""         I...

[View in documentation](modeling_rag.py_docs.md)

### `kwargs_generator`

Occurrences: 8

Context: ...tartswith("question_encoder_")         }          kwargs_generator = {             argument[len("generator_") :]: va...

[View in documentation](modeling_rag.py_docs.md)

### `kwargs_has_attention_mask`

Occurrences: 2

Context: ...neration_config, generation_mode_kwargs)          kwargs_has_attention_mask = model_kwargs.get("attention_mask", None) is not...

[View in documentation](modeling_rag.py_docs.md)

### `kwargs_question_encoder`

Occurrences: 8

Context: ....from_pretrained("./rag")         ```"""          kwargs_question_encoder = {             argument[len("question_encoder_")...

[View in documentation](modeling_rag.py_docs.md)

### `label_smoothing`

Occurrences: 2

Context: ...=reduce_loss,                 epsilon=self.config.label_smoothing,                 exclude_bos_score=exclude_bos_sc...

[View in documentation](modeling_rag.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...nput_ids_seq_length = input_ids.shape[-1]         last_hidden_state = encoder_outputs["last_hidden_state"]          d...

[View in documentation](modeling_rag.py_docs.md)

### `log_prob_sum`

Occurrences: 2

Context: ...bs = torch.log_softmax(doc_scores, dim=1)         log_prob_sum = seq_logprobs + doc_logprobs.unsqueeze(-1).unsqu...

[View in documentation](modeling_rag.py_docs.md)

### `log_softmax`

Occurrences: 5

Context: ...n , #vocabs)         seq_logprobs = nn.functional.log_softmax(seq_logits, dim=-1).view(             seq_logits....

[View in documentation](modeling_rag.py_docs.md)

### `logits_processor`

Occurrences: 5

Context: ...[[int, torch.Tensor], list[int]]] = None,         logits_processor: Optional[LogitsProcessorList] = LogitsProcessorL...

[View in documentation](modeling_rag.py_docs.md)

### `marginalize`

Occurrences: 3

Context: ...rn type(past_key_values)(reordered_past)      def marginalize(self, seq_logits, doc_scores, n_docs=None):      ...

[View in documentation](modeling_rag.py_docs.md)

### `masked_fill_`

Occurrences: 4

Context: ...            if pad_mask.any():                 ll.masked_fill_(pad_mask, 0.0)                 smooth_obj.masked_...

[View in documentation](modeling_rag.py_docs.md)

### `max_cache_length`

Occurrences: 1

Context: ...       batch_size=input_ids.shape[0],             max_cache_length=generation_config.max_length - 1,         )      ...

[View in documentation](modeling_rag.py_docs.md)

### `max_combined_length`

Occurrences: 14

Context: ...or` of shape `(batch_size * config.n_docs, config.max_combined_length)`, *optional*, returned when *output_retrieved=Tr...

[View in documentation](modeling_rag.py_docs.md)

### `max_len`

Occurrences: 2

Context: ...ndex * n_docs : (index + 1) * n_docs]  # (n_docs, max_len)              output_sequences = self.generator.g...

[View in documentation](modeling_rag.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...d dimension (sequence length) is either equal to `max_length` or shorter if all batches             finished e...

[View in documentation](modeling_rag.py_docs.md)

### `max_output_len`

Occurrences: 1

Context: ...eduplication:                 # do_deduplication, max_output_len                 output_sequences = torch.stack(li...

[View in documentation](modeling_rag.py_docs.md)

### `model_args`

Occurrences: 1

Context: ...ed`], e.g., `./my_model_directory/`.              model_args (remaining positional arguments, *optional*):    ...

[View in documentation](modeling_rag.py_docs.md)

### `model_kwargs`

Occurrences: 15

Context: ...1         n_docs: Optional[int] = None,         **model_kwargs,     ) -> torch.LongTensor:         """         I...

[View in documentation](modeling_rag.py_docs.md)

### `modeling_auto`

Occurrences: 4

Context: ...be defined"             )             from ..auto.modeling_auto import AutoModel              if "config" not in ...

[View in documentation](modeling_rag.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ion.utils import GENERATION_MODES_MAPPING from ...modeling_outputs import ModelOutput from ...modeling_utils import ...

[View in documentation](modeling_rag.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...om ...modeling_outputs import ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_rag.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...   [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.              generator_pretrained_model_name_o...

[View in documentation](modeling_rag.py_docs.md)

### `n_beam`

Occurrences: 2

Context: ...        **model_kwargs,             )  # n_docs * n_beam, tgt_len             if do_deduplication:        ...

[View in documentation](modeling_rag.py_docs.md)

### `n_docs`

Occurrences: 129

Context: ...`torch.FloatTensor` of shape `(batch_size, config.n_docs)`):         Score between each retrieved document...

[View in documentation](modeling_rag.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...embeddings()      def set_output_embeddings(self, new_embeddings):         return self.rag.generator.set_output_em...

[View in documentation](modeling_rag.py_docs.md)

### `new_input_ids`

Occurrences: 2

Context: ...        if input_ids is not None:                 new_input_ids = input_ids[index : index + 1].repeat(num_candida...

[View in documentation](modeling_rag.py_docs.md)

### `new_order`

Occurrences: 3

Context: ...s"""          def _reorder_stacked(hidden_states, new_order):             n_docs = hidden_states.shape[0] // ...

[View in documentation](modeling_rag.py_docs.md)

### `new_tuple`

Occurrences: 3

Context: ...              )                 )                 new_tuple = (self_attention_k, self_attention_v, cross_atte...

[View in documentation](modeling_rag.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...rt_token_id         shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[:, 1:]...

[View in documentation](modeling_rag.py_docs.md)

### `nll_loss`

Occurrences: 8

Context: ...    smooth_obj = smooth_obj.logsumexp(1)          nll_loss = -ll         smooth_loss = -smooth_obj          ...

[View in documentation](modeling_rag.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...     return self.rag.question_encoder      @torch.no_grad()     def generate(         self,         input_i...

[View in documentation](modeling_rag.py_docs.md)

### `num_beams`

Occurrences: 22

Context: ...s: Optional[int] = None,  # defaults to 1         num_beams: Optional[int] = None,  # defaults to 1         n...

[View in documentation](modeling_rag.py_docs.md)

### `num_candidates`

Occurrences: 7

Context: ...or k in output_sequences}.values()))              num_candidates = output_sequences.shape[                 0      ...

[View in documentation](modeling_rag.py_docs.md)

### `num_doc_return_sequences`

Occurrences: 2

Context: ...ot None else self.config.do_deduplication         num_doc_return_sequences = (             num_return_sequences if num_retur...

[View in documentation](modeling_rag.py_docs.md)

### `num_docs`

Occurrences: 2

Context: ...         # split into `batch_size`, `num_beams`, `num_docs`             tensor = tensor[None, None, :].resha...

[View in documentation](modeling_rag.py_docs.md)

### `num_heads`

Occurrences: 8

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.     ...

[View in documentation](modeling_rag.py_docs.md)

### `num_return_sequences`

Occurrences: 9

Context: ...ptional[bool] = None,  # defaults to True         num_return_sequences: Optional[int] = None,  # defaults to 1         n...

[View in documentation](modeling_rag.py_docs.md)

### `output_attentions`

Occurrences: 30

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_rag.py_docs.md)

### `output_hidden_states`

Occurrences: 23

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_rag.py_docs.md)

### `output_retrieved`

Occurrences: 33

Context: ...n_docs, hidden_size)`, *optional*, returned when *output_retrieved=True*):         Embedded documents retrieved by t...

[View in documentation](modeling_rag.py_docs.md)

### `output_sequences`

Occurrences: 7

Context: ... + 1) * n_docs]  # (n_docs, max_len)              output_sequences = self.generator.generate(                 genera...

[View in documentation](modeling_rag.py_docs.md)

### `pad_mask`

Occurrences: 8

Context: ...      def _mask_pads(ll, smooth_obj):             pad_mask = target.eq(self.config.generator.pad_token_id)  ...

[View in documentation](modeling_rag.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...d_inds])          return self._cat_and_pad(hypos, pad_token_id=self.config.generator.pad_token_id)      def get_...

[View in documentation](modeling_rag.py_docs.md)

### `past_key_values`

Occurrences: 39

Context: ...        `question_encoder_last_hidden_state`.     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_rag.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...tion_mask, return_dict=True                     ).pooler_output                     retrieved_doc_embeds = retrie...

[View in documentation](modeling_rag.py_docs.md)

### `prefill_outputs`

Occurrences: 1

Context: ...   # Prefill pass         generation_mode_kwargs["prefill_outputs"] = self._prefill(input_ids, generation_config, m...

[View in documentation](modeling_rag.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 4

Context: ...onfig: Optional[GenerationConfig] = None,         prefix_allowed_tokens_fn: Optional[Callable[[int, torch.Tensor], list[int]...

[View in documentation](modeling_rag.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...      self.rag.ctx_encoder = ctx_encoder      def prepare_inputs_for_generation(         self,         decoder_input_ids,        ...

[View in documentation](modeling_rag.py_docs.md)

### `prepared_logits_processor`

Occurrences: 2

Context: ...         model_kwargs["n_docs"] = n_docs          prepared_logits_processor = self._get_logits_processor(             generat...

[View in documentation](modeling_rag.py_docs.md)

### `prepared_stopping_criteria`

Occurrences: 2

Context: ...      device=input_ids.device,         )          prepared_stopping_criteria = self._get_stopping_criteria(             genera...

[View in documentation](modeling_rag.py_docs.md)

### `pretrained`

Occurrences: 4

Context: ... from one or two base classes of the library from pretrained         model checkpoints.          The model is ...

[View in documentation](modeling_rag.py_docs.md)

### `question_enc_attentions`

Occurrences: 12

Context: ...ach layer plus the initial embedding outputs.     question_enc_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_rag.py_docs.md)

### `question_enc_hidden_states`

Occurrences: 12

Context: ...n encoder pooled output of the         model.     question_enc_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_rag.py_docs.md)

### `question_enc_outputs`

Occurrences: 4

Context: ...:             if has_to_retrieve:                 question_enc_outputs = self.question_encoder(                     inpu...

[View in documentation](modeling_rag.py_docs.md)

### `question_encoder`

Occurrences: 42

Context: ...tentions=True`).                  - To update the question_encoder configuration, use the prefix *question_encoder_*...

[View in documentation](modeling_rag.py_docs.md)

### `question_encoder_`

Occurrences: 4

Context: ...e question_encoder configuration, use the prefix *question_encoder_* for each                   configuration paramet...

[View in documentation](modeling_rag.py_docs.md)

### `question_encoder_config`

Occurrences: 2

Context: ...iguration_auto import AutoConfig                  question_encoder_config, kwargs_question_encoder = AutoConfig.from_pretra...

[View in documentation](modeling_rag.py_docs.md)

### `question_encoder_last_hidden_state`

Occurrences: 29

Context: ...eddings (see `retrieved_doc_embeds`) and         `question_encoder_last_hidden_state`.     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_rag.py_docs.md)

### `question_encoder_pretrained_model_name_or_path`

Occurrences: 6

Context: ..._question_encoder_generator(         cls,         question_encoder_pretrained_model_name_or_path: Optional[str] = None,         generator_pretrain...

[View in documentation](modeling_rag.py_docs.md)

### `question_hidden_states`

Occurrences: 12

Context: ...dataset=True)         >>> # 1. Encode         >>> question_hidden_states = model.question_encoder(input_ids)[0]         >>...

[View in documentation](modeling_rag.py_docs.md)

### `rag_logprobs`

Occurrences: 10

Context: ...    remainder = seq_logprobs[:, :, 2:, :]         rag_logprobs = torch.cat([first_token_scores, second_token_sco...

[View in documentation](modeling_rag.py_docs.md)

### `reduce_loss`

Occurrences: 20

Context: ...exclude_bos_score: Optional[bool] = None,         reduce_loss: Optional[bool] = None,         labels: Optional[...

[View in documentation](modeling_rag.py_docs.md)

### `reordered_past`

Occurrences: 3

Context: ...tes.shape[2:])             return result          reordered_past = ()         for idx in range(len(past_key_values...

[View in documentation](modeling_rag.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...            decoder_input_ids = decoder_input_ids.repeat_interleave(n_docs, dim=0)          if decoder_attention_mask...

[View in documentation](modeling_rag.py_docs.md)

### `retrieval_rag`

Occurrences: 1

Context: ...ng from .configuration_rag import RagConfig from .retrieval_rag import RagRetriever   logger = logging.get_logger...

[View in documentation](modeling_rag.py_docs.md)

### `retrieved_doc_attention_mask`

Occurrences: 4

Context: ... retrieved_doc_input_ids,                         retrieved_doc_attention_mask,                         retrieved_doc_ids,      ...

[View in documentation](modeling_rag.py_docs.md)

### `retrieved_doc_embeds`

Occurrences: 43

Context: ... between each retrieved document embeddings (see `retrieved_doc_embeds`) and         `question_encoder_last_hidden_state...

[View in documentation](modeling_rag.py_docs.md)

### `retrieved_doc_ids`

Occurrences: 17

Context: ...n_state` to compute         the `doc_scores`.     retrieved_doc_ids (`torch.LongTensor` of shape `(batch_size, config...

[View in documentation](modeling_rag.py_docs.md)

### `retrieved_doc_input_ids`

Occurrences: 4

Context: ...    retrieved_doc_embeds,                         retrieved_doc_input_ids,                         retrieved_doc_attention_...

[View in documentation](modeling_rag.py_docs.md)

### `retriever`

Occurrences: 97

Context: ...ocstring(     custom_intro="""     Base class for retriever augmented marginalized models outputs.     """ ) ...

[View in documentation](modeling_rag.py_docs.md)

### `retriever_outputs`

Occurrences: 11

Context: ...idden states of question encoder                  retriever_outputs = self.retriever(                     input_ids, ...

[View in documentation](modeling_rag.py_docs.md)

### `return_dict`

Occurrences: 4

Context: ...        input_ids, attention_mask=attention_mask, return_dict=True                 )                 question_e...

[View in documentation](modeling_rag.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...uts = tokenizer("How many people live in Paris?", return_tensors="pt")         >>> outputs = model(input_ids=input...

[View in documentation](modeling_rag.py_docs.md)

### `return_unused_kwargs`

Occurrences: 2

Context: ...   **kwargs_question_encoder,                     return_unused_kwargs=True,                 )                 kwargs_qu...

[View in documentation](modeling_rag.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...ed using                       [`~PreTrainedModel.save_pretrained`], e.g., `./my_model_directory/`.              ge...

[View in documentation](modeling_rag.py_docs.md)

### `second_token_scores`

Occurrences: 2

Context: ..._token_scores = seq_logprobs[:, :, :1, :]         second_token_scores = seq_logprobs[:, :, 1:2, :]         remainder = ...

[View in documentation](modeling_rag.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...or x in (                         past_key_values.self_attention_cache.layers[idx].keys,                         past_ke...

[View in documentation](modeling_rag.py_docs.md)

### `self_attention_k`

Occurrences: 4

Context: ...key_values, EncoderDecoderCache):                 self_attention_k, self_attention_v, cross_attention_k, cross_atten...

[View in documentation](modeling_rag.py_docs.md)

### `self_attention_v`

Occurrences: 4

Context: ...rDecoderCache):                 self_attention_k, self_attention_v, cross_attention_k, cross_attention_v = (        ...

[View in documentation](modeling_rag.py_docs.md)

### `seq_logits`

Occurrences: 11

Context: ...tor.pad_token_id)      def get_nll(         self, seq_logits, doc_scores, target, reduce_loss=False, epsilon=0...

[View in documentation](modeling_rag.py_docs.md)

### `seq_logprobs`

Occurrences: 6

Context: ...s dim = (batch*n_docs, tgt_len , #vocabs)         seq_logprobs = nn.functional.log_softmax(seq_logits, dim=-1).v...

[View in documentation](modeling_rag.py_docs.md)

### `sequence_length`

Occurrences: 41

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_rag.py_docs.md)

### `set_context_encoder_for_training`

Occurrences: 2

Context: ...:         self.rag.retriever = retriever      def set_context_encoder_for_training(self, ctx_encoder: PreTrainedModel):         self...

[View in documentation](modeling_rag.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...lf.rag.generator.get_output_embeddings()      def set_output_embeddings(self, new_embeddings):         return self.rag.ge...

[View in documentation](modeling_rag.py_docs.md)

### `set_retriever`

Occurrences: 8

Context: ...nal[RagRetriever] = None,  # or maybe just use a `set_retriever(...)` method         **kwargs,     ):         r""...

[View in documentation](modeling_rag.py_docs.md)

### `shift_tokens_right`

Occurrences: 1

Context: ...or.set_output_embeddings(new_embeddings)      def shift_tokens_right(self, input_ids, start_token_id=None):         ""...

[View in documentation](modeling_rag.py_docs.md)

### `shifted_input_ids`

Occurrences: 4

Context: ...n_id = self.config.decoder_start_token_id         shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modeling_rag.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...erated_string = tokenizer.batch_decode(generated, skip_special_tokens=True)         ```"""         n_docs = n_docs if n...

[View in documentation](modeling_rag.py_docs.md)

### `smooth_loss`

Occurrences: 8

Context: ..._obj.logsumexp(1)          nll_loss = -ll         smooth_loss = -smooth_obj          if reduce_loss:           ...

[View in documentation](modeling_rag.py_docs.md)

### `smooth_obj`

Occurrences: 20

Context: ...q(bos_token_id).all()          def _mask_pads(ll, smooth_obj):             pad_mask = target.eq(self.config.ge...

[View in documentation](modeling_rag.py_docs.md)

### `start_len`

Occurrences: 1

Context: ...ration_config.num_beams, dim=0)          # define start_len & additional parameters         model_kwargs["doc...

[View in documentation](modeling_rag.py_docs.md)

### `start_token_id`

Occurrences: 5

Context: ...ngs)      def shift_tokens_right(self, input_ids, start_token_id=None):         """Shift input ids one token to th...

[View in documentation](modeling_rag.py_docs.md)

### `stopping_criteria`

Occurrences: 5

Context: ...tsProcessorList] = LogitsProcessorList(),         stopping_criteria: Optional[StoppingCriteriaList] = StoppingCriteri...

[View in documentation](modeling_rag.py_docs.md)

### `target_sequence_length`

Occurrences: 6

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Provide for generatio...

[View in documentation](modeling_rag.py_docs.md)

### `text_target`

Occurrences: 2

Context: ...urn_tensors="pt")         >>> targets = tokenizer(text_target="In Paris, there are 10 million people.", return_...

[View in documentation](modeling_rag.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...**model_kwargs,             )  # n_docs * n_beam, tgt_len             if do_deduplication:                 ...

[View in documentation](modeling_rag.py_docs.md)

### `tokenized_doc_attention_mask`

Occurrences: 1

Context: ...ids"],                         retriever_outputs["tokenized_doc_attention_mask"],                         retriever_outputs["doc...

[View in documentation](modeling_rag.py_docs.md)

### `tokenized_doc_ids`

Occurrences: 1

Context: ...eds"],                         retriever_outputs["tokenized_doc_ids"],                         retriever_outputs["tok...

[View in documentation](modeling_rag.py_docs.md)

### `top_cand_inds`

Occurrences: 2

Context: ...de_bos_score=True,                 )              top_cand_inds = (-outputs["loss"]).topk(num_doc_return_sequence...

[View in documentation](modeling_rag.py_docs.md)

### `torch`

Occurrences: 176

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ...cache_utils import ...

[View in documentation](modeling_rag.py_docs.md)

### `transformers`

Occurrences: 6

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains precomputed hidde...

[View in documentation](modeling_rag.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_rag.py_docs.md)

### `use_bos`

Occurrences: 2

Context: ..._id or self.config.generator.bos_token_id         use_bos = bos_token_id is not None and target[:, 0].eq(bo...

[View in documentation](modeling_rag.py_docs.md)

### `use_cache`

Occurrences: 22

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_rag.py_docs.md)

### `use_dummy_dataset`

Occurrences: 5

Context: ...   "facebook/rag-token-base", index_name="exact", use_dummy_dataset=True         ... )         >>> # initialize with ...

[View in documentation](modeling_rag.py_docs.md)

### `use_model_defaults`

Occurrences: 3

Context: ...ngCriteriaList] = StoppingCriteriaList(),         use_model_defaults: Optional[bool] = None,         **kwargs,     ) -...

[View in documentation](modeling_rag.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_rag.py_docs.md)

