# Keywords: watermarking.py

**File**: `src/transformers/generation/watermarking.py`
**Keywords extracted**: 147

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 4

Context: ...:      ```python     >>> from transformers import AutoTokenizer, AutoModelForCausalLM, WatermarkDetector, Waterma...

[View in documentation](watermarking.py_docs.md)

### `BCELoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCELoss  from .. import initialization as init from ..mod...

[View in documentation](watermarking.py_docs.md)

### `BayesianDetectorConfig`

Occurrences: 3

Context: ...,             )         return prediction   class BayesianDetectorConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](watermarking.py_docs.md)

### `BayesianDetectorModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`BayesianDetectorModel`]. It is used to     instantiate a Bayesian Detec...

[View in documentation](watermarking.py_docs.md)

### `BayesianDetectorWatermarkedLikelihood`

Occurrences: 2

Context: ...ities: Optional[torch.FloatTensor] = None   class BayesianDetectorWatermarkedLikelihood(nn.Module):     """Watermarked likelihood model f...

[View in documentation](watermarking.py_docs.md)

### `BayesianScore`

Occurrences: 1

Context: ...ermarked|g_values). Please see the section on     BayesianScore in the paper for further details.     Paper URL: ...

[View in documentation](watermarking.py_docs.md)

### `BayesianWatermarkDetectorModelOutput`

Occurrences: 3

Context: ...g_config = watermarking_config   @dataclass class BayesianWatermarkDetectorModelOutput(ModelOutput):     """     Base class for outputs ...

[View in documentation](watermarking.py_docs.md)

### `DeepMind`

Occurrences: 1

Context: ...pyright 2024 The HuggingFace Inc. team and Google DeepMind. # # Licensed under the Apache License, Version 2...

[View in documentation](watermarking.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...t is watermarked.      Args:         loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](watermarking.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team and Google DeepMind. # # Licensed under...

[View in documentation](watermarking.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...re)      def _get_ngram_score(self, prefix: torch.LongTensor, target: int):         greenlist_ids = self.proce...

[View in documentation](watermarking.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ..._utils import PreTrainedModel from ..utils import ModelOutput, logging from .configuration_utils import PreTrai...

[View in documentation](watermarking.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...lOutput, logging from .configuration_utils import PreTrainedConfig, WatermarkingConfig from .logits_process import S...

[View in documentation](watermarking.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...itialization as init from ..modeling_utils import PreTrainedModel from ..utils import ModelOutput, logging from .co...

[View in documentation](watermarking.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...pruning heads     etc.)      This model is also a PyTorch [torch.nn.Module](https://pytorch.org/docs/stable...

[View in documentation](watermarking.py_docs.md)

### `SynthIDTextWatermarkDetector`

Occurrences: 3

Context: ...t(loss=loss, posterior_probabilities=out)   class SynthIDTextWatermarkDetector:     r"""     SynthID text watermark detector cla...

[View in documentation](watermarking.py_docs.md)

### `SynthIDTextWatermarkLogitsProcessor`

Occurrences: 5

Context: ...g, WatermarkingConfig from .logits_process import SynthIDTextWatermarkLogitsProcessor, WatermarkLogitsProcessor   logger = logging.get_...

[View in documentation](watermarking.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...lf.processor.context_width < 1:             raise ValueError(                 f"Must have at least `1` token t...

[View in documentation](watermarking.py_docs.md)

### `WatermarkDetector`

Occurrences: 3

Context: ...  confidence: Optional[np.ndarray] = None   class WatermarkDetector:     r"""     Detector for detection of watermark...

[View in documentation](watermarking.py_docs.md)

### `WatermarkDetectorOutput`

Occurrences: 6

Context: ...= logging.get_logger(__name__)   @dataclass class WatermarkDetectorOutput:     """     Outputs of a watermark detector.    ...

[View in documentation](watermarking.py_docs.md)

### `WatermarkLogitsProcessor`

Occurrences: 2

Context: ...ocess import SynthIDTextWatermarkLogitsProcessor, WatermarkLogitsProcessor   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](watermarking.py_docs.md)

### `WatermarkingConfig`

Occurrences: 6

Context: ...rom .configuration_utils import PreTrainedConfig, WatermarkingConfig from .logits_process import SynthIDTextWatermarkL...

[View in documentation](watermarking.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...n(z) * (1 - np.exp(-2 * z**2 / np.pi))))      def __call__(         self,         input_ids: torch.LongTenso...

[View in documentation](watermarking.py_docs.md)

### `__init__`

Occurrences: 8

Context: ...  array([False,  False])     ```     """      def __init__(         self,         model_config: PreTrainedCo...

[View in documentation](watermarking.py_docs.md)

### `_compute_latents`

Occurrences: 2

Context: ...watermarking_depth, watermarking_depth))      def _compute_latents(self, g_values: torch.Tensor) -> tuple[torch.Tens...

[View in documentation](watermarking.py_docs.md)

### `_compute_posterior`

Occurrences: 2

Context: ...rmal_(module.weight, mean=0.0, std=0.02)      def _compute_posterior(         self,         likelihoods_watermarked: t...

[View in documentation](watermarking.py_docs.md)

### `_compute_pval`

Occurrences: 2

Context: ...      z = numer / denom         return z      def _compute_pval(self, x, loc=0, scale=1):         z = (x - loc) /...

[View in documentation](watermarking.py_docs.md)

### `_compute_z_score`

Occurrences: 2

Context: ...ns_scored_batch, green_token_count_batch      def _compute_z_score(self, green_token_count: np.ndarray, total_num_to...

[View in documentation](watermarking.py_docs.md)

### `_get_ngram_score`

Occurrences: 2

Context: ...e_cached = lru_cache(maxsize=max_cache_size)(self._get_ngram_score)      def _get_ngram_score(self, prefix: torch.Lo...

[View in documentation](watermarking.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...([self.base_rate]))      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](watermarking.py_docs.md)

### `_score_ngrams_in_passage`

Occurrences: 2

Context: ...)         return target in greenlist_ids      def _score_ngrams_in_passage(self, input_ids: torch.LongTensor):         batch...

[View in documentation](watermarking.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ....     """      config: BayesianDetectorConfig     base_model_prefix = "model"      def __init__(self, config):       ...

[View in documentation](watermarking.py_docs.md)

### `base_rate`

Occurrences: 7

Context: ...         The number of tournament layers.         base_rate (`float1`, *optional*, defaults to 0.5):         ...

[View in documentation](watermarking.py_docs.md)

### `batch_idx`

Occurrences: 6

Context: ...en_count_batch = np.zeros(batch_size)         for batch_idx in range(ngram_tensors.shape[0]):             fre...

[View in documentation](watermarking.py_docs.md)

### `batch_size`

Occurrences: 23

Context: ...:         num_tokens_scored (np.ndarray of shape (batch_size)):             Array containing the number of tok...

[View in documentation](watermarking.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...fig = watermarking_config.to_dict()          self.bos_token_id = (             model_config.bos_token_id if not ...

[View in documentation](watermarking.py_docs.md)

### `class`

Occurrences: 12

Context: ...ogger = logging.get_logger(__name__)   @dataclass class WatermarkDetectorOutput:     """     Outputs of a...

[View in documentation](watermarking.py_docs.md)

### `collections`

Occurrences: 2

Context: ...ions and # limitations under the License.  import collections from dataclasses import dataclass from functools ...

[View in documentation](watermarking.py_docs.md)

### `combined_mask`

Occurrences: 2

Context: ...atch_size, output_len - (ngram_len - 1)]          combined_mask = context_repetition_mask * eos_token_mask       ...

[View in documentation](watermarking.py_docs.md)

### `compute_context_repetition_mask`

Occurrences: 1

Context: ...  context_repetition_mask = self.logits_processor.compute_context_repetition_mask(             input_ids=tokenized_outputs,        ...

[View in documentation](watermarking.py_docs.md)

### `compute_eos_token_mask`

Occurrences: 1

Context: ...n]         eos_token_mask = self.logits_processor.compute_eos_token_mask(             input_ids=tokenized_outputs,        ...

[View in documentation](watermarking.py_docs.md)

### `compute_g_values`

Occurrences: 1

Context: ...en_mask          g_values = self.logits_processor.compute_g_values(             input_ids=tokenized_outputs,        ...

[View in documentation](watermarking.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...el from ..utils import ModelOutput, logging from .configuration_utils import PreTrainedConfig, WatermarkingConfig from ...

[View in documentation](watermarking.py_docs.md)

### `context_repetition_mask`

Occurrences: 2

Context: ...    # context repetition mask is computed         context_repetition_mask = self.logits_processor.compute_context_repetitio...

[View in documentation](watermarking.py_docs.md)

### `context_width`

Occurrences: 3

Context: ..._scheme == "selfhash")         n = self.processor.context_width + 1 - selfhash         indices = torch.arange(n)....

[View in documentation](watermarking.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ense.  import collections from dataclasses import dataclass from functools import lru_cache from typing impor...

[View in documentation](watermarking.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...tions under the License.  import collections from dataclasses import dataclass from functools import lru_cache ...

[View in documentation](watermarking.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...model_config.is_encoder_decoder else model_config.decoder_start_token_id         )         self.greenlist_ratio = watermar...

[View in documentation](watermarking.py_docs.md)

### `detection_out`

Occurrences: 2

Context: ...tector(out_watermarked, return_dict=True)     >>> detection_out = detector(out, return_dict=True)     >>> detecti...

[View in documentation](watermarking.py_docs.md)

### `detection_out_watermarked`

Occurrences: 2

Context: ... watermarking_config=watermarking_config)     >>> detection_out_watermarked = detector(out_watermarked, return_dict=True)    ...

[View in documentation](watermarking.py_docs.md)

### `detector_model`

Occurrences: 4

Context: ...ain/synthid_text for training a detector.     >>> detector_model = BayesianDetectorModel.from_pretrained("joaogant...

[View in documentation](watermarking.py_docs.md)

### `detector_module`

Occurrences: 5

Context: ...e case of this detector.      Parameters:         detector_module ([`BayesianDetectorModel`]):             Bayesian...

[View in documentation](watermarking.py_docs.md)

### `detector_training`

Occurrences: 1

Context: ... module check script     in examples/synthid_text/detector_training.py for example in training/saving/loading this   ...

[View in documentation](watermarking.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...*inputs, watermarking_config=watermarking_config, do_sample=False, max_length=20)     >>> out = model.generat...

[View in documentation](watermarking.py_docs.md)

### `documentation`

Occurrences: 3

Context: ...e used to control the model outputs. Read the     documentation from [`PreTrainedConfig`] for more information.  ...

[View in documentation](watermarking.py_docs.md)

### `dummy_synthid_detector`

Occurrences: 1

Context: ... BayesianDetectorModel.from_pretrained("joaogante/dummy_synthid_detector")     >>> logits_processor = SynthIDTextWatermark...

[View in documentation](watermarking.py_docs.md)

### `eos_mask`

Occurrences: 1

Context: ...mputed, skip first ngram_len - 1 tokens         # eos_mask will be of shape [batch_size, output_len]        ...

[View in documentation](watermarking.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...etrained(model_id)     >>> tok.pad_token_id = tok.eos_token_id     >>> tok.padding_side = "left"      >>> inputs...

[View in documentation](watermarking.py_docs.md)

### `eos_token_mask`

Occurrences: 2

Context: ...will be of shape [batch_size, output_len]         eos_token_mask = self.logits_processor.compute_eos_token_mask(  ...

[View in documentation](watermarking.py_docs.md)

### `expected_count`

Occurrences: 4

Context: ...al_num_tokens: np.ndarray) -> np.ndarray:         expected_count = self.greenlist_ratio         numer = green_toke...

[View in documentation](watermarking.py_docs.md)

### `forward`

Occurrences: 2

Context: ... p_one_unique_token, p_two_unique_tokens      def forward(self, g_values: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](watermarking.py_docs.md)

### `frequencies_table`

Occurrences: 5

Context: ...idx in range(ngram_tensors.shape[0]):             frequencies_table = collections.Counter(ngram_tensors[batch_idx])  ...

[View in documentation](watermarking.py_docs.md)

### `from`

Occurrences: 17

Context: ...imitations under the License.  import collections from dataclasses import dataclass from functools impor...

[View in documentation](watermarking.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...munity/gpt2"     >>> model = AutoModelForCausalLM.from_pretrained(model_id)     >>> tok = AutoTokenizer.from_pretra...

[View in documentation](watermarking.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ollections from dataclasses import dataclass from functools import lru_cache from typing import Any, Optional...

[View in documentation](watermarking.py_docs.md)

### `g_tl`

Occurrences: 2

Context: ...ns = self._compute_latents(g_values)          # P(g_tl | watermarked) is equal to         # 0.5 * [ (g_t...

[View in documentation](watermarking.py_docs.md)

### `g_values`

Occurrences: 23

Context: ...values.      This takes in g-values and returns p(g_values|watermarked).     """      def __init__(self, wat...

[View in documentation](watermarking.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ssor, WatermarkLogitsProcessor   logger = logging.get_logger(__name__)   @dataclass class WatermarkDetectorOut...

[View in documentation](watermarking.py_docs.md)

### `green_fraction`

Occurrences: 3

Context: ...een tokens for each element in the batch.         green_fraction (np.ndarray of shape (batch_size)):             A...

[View in documentation](watermarking.py_docs.md)

### `green_token_count`

Occurrences: 6

Context: ...token_count_batch      def _compute_z_score(self, green_token_count: np.ndarray, total_num_tokens: np.ndarray) -> np....

[View in documentation](watermarking.py_docs.md)

### `green_token_count_batch`

Occurrences: 4

Context: ...okens_scored_batch = np.zeros(batch_size)         green_token_count_batch = np.zeros(batch_size)         for batch_idx in r...

[View in documentation](watermarking.py_docs.md)

### `greenlist_ids`

Occurrences: 2

Context: ..., prefix: torch.LongTensor, target: int):         greenlist_ids = self.processor._get_greenlist_ids(prefix)      ...

[View in documentation](watermarking.py_docs.md)

### `greenlist_ratio`

Occurrences: 3

Context: ...fig.decoder_start_token_id         )         self.greenlist_ratio = watermarking_config["greenlist_ratio"]         ...

[View in documentation](watermarking.py_docs.md)

### `ignore_repeated_ngrams`

Occurrences: 5

Context: ... and arguments used when generating text.         ignore_repeated_ngrams (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](watermarking.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...t nn from torch.nn import BCELoss  from .. import initialization as init from ..modeling_utils import PreTrainedMo...

[View in documentation](watermarking.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ... return_tensors="pt")     >>> input_len = inputs["input_ids"].shape[-1]      >>> # first generate text with w...

[View in documentation](watermarking.py_docs.md)

### `input_len`

Occurrences: 1

Context: ...are"], padding=True, return_tensors="pt")     >>> input_len = inputs["input_ids"].shape[-1]      >>> # first ...

[View in documentation](watermarking.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...    model_config.bos_token_id if not model_config.is_encoder_decoder else model_config.decoder_start_token_id         ...

[View in documentation](watermarking.py_docs.md)

### `is_watermarked`

Occurrences: 1

Context: ...s is a test input"], return_tensors="pt")     >>> is_watermarked = detector(test_input.input_ids)     ```     """ ...

[View in documentation](watermarking.py_docs.md)

### `likelihood_model_watermarked`

Occurrences: 3

Context: ...   self.base_rate = config.base_rate         self.likelihood_model_watermarked = BayesianDetectorWatermarkedLikelihood(         ...

[View in documentation](watermarking.py_docs.md)

### `likelihoods_unwatermarked`

Occurrences: 6

Context: ...   likelihoods_watermarked: torch.Tensor,         likelihoods_unwatermarked: torch.Tensor,         mask: torch.Tensor,       ...

[View in documentation](watermarking.py_docs.md)

### `likelihoods_watermarked`

Occurrences: 6

Context: ...    def _compute_posterior(         self,         likelihoods_watermarked: torch.Tensor,         likelihoods_unwatermarked:...

[View in documentation](watermarking.py_docs.md)

### `log_likelihoods_unwatermarked`

Occurrences: 2

Context: ...atermarked, min=1e-30, max=float("inf")))         log_likelihoods_unwatermarked = torch.log(torch.clamp(likelihoods_unwatermarked...

[View in documentation](watermarking.py_docs.md)

### `log_likelihoods_watermarked`

Occurrences: 2

Context: ...orch.clamp(prior, min=1e-5, max=1 - 1e-5)         log_likelihoods_watermarked = torch.log(torch.clamp(likelihoods_watermarked, ...

[View in documentation](watermarking.py_docs.md)

### `log_odds`

Occurrences: 2

Context: ...atermarked, min=1e-30, max=float("inf")))         log_odds = log_likelihoods_watermarked - log_likelihoods_u...

[View in documentation](watermarking.py_docs.md)

### `logits_process`

Occurrences: 1

Context: ...import PreTrainedConfig, WatermarkingConfig from .logits_process import SynthIDTextWatermarkLogitsProcessor, Water...

[View in documentation](watermarking.py_docs.md)

### `logits_processor`

Occurrences: 10

Context: ...rojects/tree/main/synthid_text for usage.         logits_processor (`SynthIDTextWatermarkLogitsProcessor`):         ...

[View in documentation](watermarking.py_docs.md)

### `loss_batch_weight`

Occurrences: 2

Context: ...   labels: Optional[torch.Tensor] = None,         loss_batch_weight=1,         return_dict=False,     ) -> BayesianWa...

[View in documentation](watermarking.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = BCELoss()             loss_unwweight = torch.su...

[View in documentation](watermarking.py_docs.md)

### `loss_unwweight`

Occurrences: 2

Context: ...one:             loss_fct = BCELoss()             loss_unwweight = torch.sum(self.likelihood_model_watermarked.del...

[View in documentation](watermarking.py_docs.md)

### `loss_weight`

Occurrences: 2

Context: ...ikelihood_model_watermarked.delta**2)             loss_weight = loss_unwweight * loss_batch_weight             ...

[View in documentation](watermarking.py_docs.md)

### `lru_cache`

Occurrences: 2

Context: ...ataclasses import dataclass from functools import lru_cache from typing import Any, Optional, Union  import n...

[View in documentation](watermarking.py_docs.md)

### `max_cache_size`

Occurrences: 3

Context: ...ount every unique ngram only once or not.         max_cache_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](watermarking.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...king_config=watermarking_config, do_sample=False, max_length=20)     >>> out = model.generate(**inputs, do_sam...

[View in documentation](watermarking.py_docs.md)

### `min_prefix_len`

Occurrences: 1

Context: ...oken to score after the first "                 f"min_prefix_len={self.processor.context_width} tokens required by...

[View in documentation](watermarking.py_docs.md)

### `model_config`

Occurrences: 7

Context: ...6.04634) for more information.      Args:         model_config (`PreTrainedConfig`):             The model confi...

[View in documentation](watermarking.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...M, WatermarkDetector, WatermarkingConfig      >>> model_id = "openai-community/gpt2"     >>> model = AutoMod...

[View in documentation](watermarking.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...ore information about this detector.         self.model_name = None         self.watermarking_config = None   ...

[View in documentation](watermarking.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...oss  from .. import initialization as init from ..modeling_utils import PreTrainedModel from ..utils import ModelO...

[View in documentation](watermarking.py_docs.md)

### `ngram_example`

Occurrences: 5

Context: ...   ngram_to_watermark_lookup = {}             for ngram_example in frequencies_table:                 prefix = ng...

[View in documentation](watermarking.py_docs.md)

### `ngram_len`

Occurrences: 4

Context: ...nsor):         # eos mask is computed, skip first ngram_len - 1 tokens         # eos_mask will be of shape [b...

[View in documentation](watermarking.py_docs.md)

### `ngram_tensors`

Occurrences: 3

Context: ...h.arange(seq_length - n + 1).unsqueeze(1)         ngram_tensors = input_ids[:, indices]          num_tokens_score...

[View in documentation](watermarking.py_docs.md)

### `ngram_to_watermark_lookup`

Occurrences: 4

Context: ...ons.Counter(ngram_tensors[batch_idx])             ngram_to_watermark_lookup = {}             for ngram_example in frequencies...

[View in documentation](watermarking.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...meter(torch.tensor([self.base_rate]))      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](watermarking.py_docs.md)

### `num_green_tokens`

Occurrences: 3

Context: ...ens scored for each element in the batch.         num_green_tokens (np.ndarray of shape (batch_size)):             A...

[View in documentation](watermarking.py_docs.md)

### `num_tokens_scored`

Occurrences: 7

Context: ...tputs of a watermark detector.      Args:         num_tokens_scored (np.ndarray of shape (batch_size)):             A...

[View in documentation](watermarking.py_docs.md)

### `num_tokens_scored_batch`

Occurrences: 4

Context: ...   ngram_tensors = input_ids[:, indices]          num_tokens_scored_batch = np.zeros(batch_size)         green_token_count_...

[View in documentation](watermarking.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...e from typing import Any, Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](watermarking.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...)         likelihoods_unwatermarked = 0.5 * torch.ones_like(g_values)         out = self._compute_posterior( ...

[View in documentation](watermarking.py_docs.md)

### `out_watermarked`

Occurrences: 2

Context: ...nfig(bias=2.5, seeding_scheme="selfhash")     >>> out_watermarked = model.generate(**inputs, watermarking_config=wa...

[View in documentation](watermarking.py_docs.md)

### `output_len`

Occurrences: 3

Context: ...         # eos_mask will be of shape [batch_size, output_len]         eos_token_mask = self.logits_processor.c...

[View in documentation](watermarking.py_docs.md)

### `p_one_unique_token`

Occurrences: 8

Context: ...        PRF values.          Returns:             p_one_unique_token and p_two_unique_tokens, both of shape           ...

[View in documentation](watermarking.py_docs.md)

### `p_two_unique_token`

Occurrences: 1

Context: ...h item i.             p_one_unique_token[i,t,l] + p_two_unique_token[i,t,l] = 1.         """         # Tile g-values t...

[View in documentation](watermarking.py_docs.md)

### `p_two_unique_tokens`

Occurrences: 7

Context: ...      Returns:             p_one_unique_token and p_two_unique_tokens, both of shape             [batch_size, seq_len, ...

[View in documentation](watermarking.py_docs.md)

### `p_value`

Occurrences: 6

Context: ...n token count for machine-generated text.         p_value (np.ndarray of shape (batch_size)):             A...

[View in documentation](watermarking.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...toTokenizer.from_pretrained(model_id)     >>> tok.pad_token_id = tok.eos_token_id     >>> tok.padding_side = "le...

[View in documentation](watermarking.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...> tok.pad_token_id = tok.eos_token_id     >>> tok.padding_side = "left"      >>> inputs = tok(["This is the begi...

[View in documentation](watermarking.py_docs.md)

### `posterior_probabilities`

Occurrences: 3

Context: ...ded):             Language modeling loss.         posterior_probabilities (`torch.FloatTensor` of shape `(1,)`):           ...

[View in documentation](watermarking.py_docs.md)

### `relative_surprisal`

Occurrences: 3

Context: ...or and likelihood.         # [batch_size]         relative_surprisal = relative_surprisal_prior + relative_surprisal_l...

[View in documentation](watermarking.py_docs.md)

### `relative_surprisal_likelihood`

Occurrences: 2

Context: ...s) across all token positions and layers.         relative_surprisal_likelihood = torch.einsum("i...->i", log_odds * mask)       ...

[View in documentation](watermarking.py_docs.md)

### `relative_surprisal_prior`

Occurrences: 2

Context: ...   # Compute the relative surprisal prior         relative_surprisal_prior = torch.log(prior) - torch.log(1 - prior)        ...

[View in documentation](watermarking.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...king_depth, watermarking_depth]         x = torch.repeat_interleave(torch.unsqueeze(g_values, dim=-2), self.watermark...

[View in documentation](watermarking.py_docs.md)

### `return_dict`

Occurrences: 8

Context: ...ction_out_watermarked = detector(out_watermarked, return_dict=True)     >>> detection_out = detector(out, retur...

[View in documentation](watermarking.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... long story", "Alice and Bob are"], padding=True, return_tensors="pt")     >>> input_len = inputs["input_ids"].sha...

[View in documentation](watermarking.py_docs.md)

### `seeding_scheme`

Occurrences: 2

Context: ...atermarking_config = WatermarkingConfig(bias=2.5, seeding_scheme="selfhash")     >>> out_watermarked = model.gener...

[View in documentation](watermarking.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ...  g_values (`torch.Tensor` of shape `(batch_size, seq_len, watermarking_depth)`):                 PRF value...

[View in documentation](watermarking.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...input_ids: torch.LongTensor):         batch_size, seq_length = input_ids.shape         selfhash = int(self.pro...

[View in documentation](watermarking.py_docs.md)

### `set_detector_information`

Occurrences: 1

Context: ...None          super().__init__(**kwargs)      def set_detector_information(self, model_name, watermarking_config):         s...

[View in documentation](watermarking.py_docs.md)

### `synthid_text`

Occurrences: 3

Context: ...sian detector module check script     in examples/synthid_text/detector_training.py for example in training/savi...

[View in documentation](watermarking.py_docs.md)

### `test_input`

Occurrences: 2

Context: ...t whether a certain string is watermarked     >>> test_input = tokenizer(["This is a test input"], return_tens...

[View in documentation](watermarking.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...        watermarking_config = watermarking_config.to_dict()          self.bos_token_id = (             mode...

[View in documentation](watermarking.py_docs.md)

### `tokenized_outputs`

Occurrences: 4

Context: ...elf.tokenizer = tokenizer      def __call__(self, tokenized_outputs: torch.Tensor):         # eos mask is computed, s...

[View in documentation](watermarking.py_docs.md)

### `torch`

Occurrences: 58

Context: ...t Any, Optional, Union  import numpy as np import torch from torch import nn from torch.nn import BCELoss...

[View in documentation](watermarking.py_docs.md)

### `torch.nn`

Occurrences: 6

Context: ...umpy as np import torch from torch import nn from torch.nn import BCELoss  from .. import initialization as ...

[View in documentation](watermarking.py_docs.md)

### `total_num_tokens`

Occurrences: 3

Context: ...pute_z_score(self, green_token_count: np.ndarray, total_num_tokens: np.ndarray) -> np.ndarray:         expected_coun...

[View in documentation](watermarking.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...token.      Examples:      ```python     >>> from transformers import AutoTokenizer, AutoModelForCausalLM, Water...

[View in documentation](watermarking.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt dataclass from functools import lru_cache from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](watermarking.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...processor = WatermarkLogitsProcessor(             vocab_size=model_config.vocab_size, device=device, **waterma...

[View in documentation](watermarking.py_docs.md)

### `watermarking_config`

Occurrences: 17

Context: ... used during watermarked text generation.         watermarking_config (Union[`WatermarkingConfig`, `Dict`]):           ...

[View in documentation](watermarking.py_docs.md)

### `watermarking_depth`

Occurrences: 23

Context: ...Config`] for more information.      Args:         watermarking_depth (`int`, *optional*):             The number of to...

[View in documentation](watermarking.py_docs.md)

### `with`

Occurrences: 12

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](watermarking.py_docs.md)

### `z_score`

Occurrences: 7

Context: ...een tokens for each element in the batch.         z_score (np.ndarray of shape (batch_size)):             A...

[View in documentation](watermarking.py_docs.md)

### `z_threshold`

Occurrences: 3

Context: ...elf,         input_ids: torch.LongTensor,         z_threshold: float = 3.0,         return_dict: bool = False, ...

[View in documentation](watermarking.py_docs.md)

