# Keywords: processing_wav2vec2_with_lm.py

**File**: `src/transformers/models/wav2vec2_with_lm/processing_wav2vec2_with_lm.py`
**Keywords extracted**: 124

---

## Keyword Index

### `AutoProcessor`

Occurrences: 2

Context: ...      >>> from transformers import AutoTokenizer, AutoProcessor, AutoModelForCTC         >>> from datasets import...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ... for a model         >>> from transformers import AutoTokenizer, AutoProcessor, AutoModelForCTC         >>> from ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `BLANK_TOKEN_PTN`

Occurrences: 2

Context: ...enizer):         from pyctcdecode.alphabet import BLANK_TOKEN_PTN, UNK_TOKEN, UNK_TOKEN_PTN          # we need to m...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `BeamSearchDecoderCTC`

Occurrences: 15

Context: ...)   if TYPE_CHECKING:     from pyctcdecode import BeamSearchDecoderCTC      from ...feature_extraction_utils import Feat...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 5

Context: ...rCTC      from ...feature_extraction_utils import FeatureExtractionMixin     from ...tokenization_utils import PreTrainedT...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `Iterable`

Occurrences: 3

Context: ...rt os import warnings from collections.abc import Iterable from contextlib import nullcontext from dataclass...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `ListOfDict`

Occurrences: 4

Context: ...kenization_utils import PreTrainedTokenizerBase   ListOfDict = list[dict[str, Union[int, str]]]   @dataclass c...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ..._utils import ProcessorMixin from ...utils import ModelOutput, logging, requires_backends   logger = logging.ge...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `PathLike`

Occurrences: 1

Context: ...      pretrained_model_name_or_path (`str` or `os.PathLike`):                 This can be either:           ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `Pool`

Occurrences: 6

Context: ...sses import dataclass from multiprocessing import Pool, get_context, get_start_method from typing import...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...`SequenceFeatureExtractor`] and                 [`PreTrainedTokenizer`]         """         requires_backends(cls, "pyc...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `PreTrainedTokenizerBase`

Occurrences: 3

Context: ...actionMixin     from ...tokenization_utils import PreTrainedTokenizerBase   ListOfDict = list[dict[str, Union[int, str]]]  ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...port numpy as np  from ...processing_utils import ProcessorMixin from ...utils import ModelOutput, logging, requir...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 2

Context: ...tractor file saved using the                   [`~SequenceFeatureExtractor.save_pretrained`] method, e.g., `./my_model_direc...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ... get_context, get_start_method from typing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...pro...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...decoder, BeamSearchDecoderCTC):             raise TypeError(f"`decoder` has to be of type {BeamSearchDecoderC...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ..."SeamlessM4TFeatureExtractor"]:             raise ValueError(                 f"`feature_extractor` has to be ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `Wav2Vec2ProcessorWithLM`

Occurrences: 8

Context: ...t]], list[ListOfDict], ListOfDict] = None   class Wav2Vec2ProcessorWithLM(ProcessorMixin):     r"""     Constructs a Wav2Ve...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...t.labels)          return missing_tokens      def __call__(self, *args, **kwargs):         """         When ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...The decoder is a required input.     """      def __init__(         self,         feature_extractor: "Featur...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `_set_language_model_attribute`

Occurrences: 2

Context: ...        if value is not None:                 cls._set_language_model_attribute(decoder, attribute, value)          # make sure t...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `allow_patterns`

Occurrences: 3

Context: ...oderCTC._ALPHABET_SERIALIZED_FILENAME             allow_patterns = [language_model_filenames, alphabet_filename]  ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `alphabet_filename`

Occurrences: 2

Context: ...UAGE_MODEL_SERIALIZED_DIRECTORY, "*")             alphabet_filename = BeamSearchDecoderCTC._ALPHABET_SERIALIZED_FILEN...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `as_target_processor`

Occurrences: 2

Context: ...in the context         [`~Wav2Vec2ProcessorWithLM.as_target_processor`] this method forwards all its arguments to      ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ..._ids"]             return input_features      def batch_decode(         self,         logits: np.ndarray,       ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `batch_texts`

Occurrences: 4

Context: ...     )          # extract text and scores         batch_texts, logit_scores, lm_scores, word_offsets = [], [], ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `beam_prune_logp`

Occurrences: 15

Context: ...        beam_width: Optional[int] = None,         beam_prune_logp: Optional[float] = None,         token_min_logp: ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `beam_width`

Occurrences: 14

Context: ...     num_processes: Optional[int] = None,         beam_width: Optional[int] = None,         beam_prune_logp: O...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `best_beam_logp`

Occurrences: 1

Context: ...threshold to prune beams with log-probs less than best_beam_logp + beam_prune_logp. The value should              ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...n", streaming=True)         >>> dataset = dataset.cast_column("audio", datasets.Audio(sampling_rate=16_000))   ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `class`

Occurrences: 5

Context: ...mitations under the License. """ Speech processor class for Wav2Vec2 """  import os import warnings from ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... for Wav2Vec2 """  import os import warnings from collections.abc import Iterable from contextlib import nullcontex...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `common_voice`

Occurrences: 1

Context: ...-lm")          >>> # load first sample of English common_voice         >>> dataset = load_dataset("mozilla-found...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...arnings from collections.abc import Iterable from contextlib import nullcontext from dataclasses import datacl...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...extlib import nullcontext from dataclasses import dataclass from multiprocessing import Pool, get_context, ge...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... Iterable from contextlib import nullcontext from dataclasses import dataclass from multiprocessing import Pool...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `dataset_iter`

Occurrences: 2

Context: ...datasets.Audio(sampling_rate=16_000))         >>> dataset_iter = iter(dataset)         >>> sample = next(dataset...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `datasets`

Occurrences: 4

Context: ..., AutoProcessor, AutoModelForCTC         >>> from datasets import load_dataset         >>> import datasets  ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `decode`

Occurrences: 4

Context: ...n_best: int = 1,     ):         """         Batch decode output logits to audio transcription with languag...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `decode_beams`

Occurrences: 1

Context: ... pyctcdecode         decoded_beams = self.decoder.decode_beams(             logits,             beam_width=beam_...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `decode_beams_batch`

Occurrences: 1

Context: ...with cm:             decoded_beams = self.decoder.decode_beams_batch(                 pool=pool,                 logit...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `decoded_beams`

Occurrences: 8

Context: ...       # pyctcdecode         with cm:             decoded_beams = self.decoder.decode_beams_batch(               ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `decoder`

Occurrences: 36

Context: ...feature extractor, a Wav2Vec2 CTC tokenizer and a decoder     with language model support into a single pro...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `default_context`

Occurrences: 2

Context: ...sing.html#contexts-and-start-methods)             default_context = get_start_method()              if default_cont...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `end_offset`

Occurrences: 8

Context: ....append([{"word": t[0], "start_offset": t[1][0], "end_offset": t[1][1]} for t in d[0][1]])              word_o...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `end_time`

Occurrences: 5

Context: ..._offset"] * time_offset, 2),         ...         "end_time": round(d["end_offset"] * time_offset, 2),       ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `feature_extraction_utils`

Occurrences: 2

Context: ...tcdecode import BeamSearchDecoderCTC      from ...feature_extraction_utils import FeatureExtractionMixin     from ...tokeniz...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `feature_extractor`

Occurrences: 13

Context: ...d speech recognition decoding.      Args:         feature_extractor ([`Wav2Vec2FeatureExtractor`] or [`SeamlessM4TFea...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `from`

Occurrences: 21

Context: ...class for Wav2Vec2 """  import os import warnings from collections.abc import Iterable from contextlib i...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ..._to_dir(save_directory)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path, **kwargs):   ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `get_context`

Occurrences: 2

Context: ...mport dataclass from multiprocessing import Pool, get_context, get_start_method from typing import TYPE_CHECKIN...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ut, logging, requires_backends   logger = logging.get_logger(__name__)   if TYPE_CHECKING:     from pyctcdecod...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `get_missing_alphabet_tokens`

Occurrences: 3

Context: ... in content         missing_decoder_tokens = self.get_missing_alphabet_tokens(decoder, tokenizer)         if len(missing_decode...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `get_start_method`

Occurrences: 2

Context: ...ss from multiprocessing import Pool, get_context, get_start_method from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...der         tokenizer_vocab_list = list(tokenizer.get_vocab().keys())          # replace special tokens      ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `hotword_weight`

Occurrences: 14

Context: ...hotwords: Optional[Iterable[str]] = None,         hotword_weight: Optional[float] = None,         alpha: Optional[...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `input_features`

Occurrences: 10

Context: ...        for more information.         """         input_features = kwargs.pop("input_features", None)         labe...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...  else:             inputs["labels"] = encodings["input_ids"]             return inputs      def pad(self, *a...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `input_values`

Occurrences: 3

Context: ... greedily predicted transcription ids         >>> input_values = processor(sample["audio"]["array"], return_tens...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `inputs_to_logits_ratio`

Occurrences: 1

Context: ...pling_rate         >>> time_offset = model.config.inputs_to_logits_ratio / processor.feature_extractor.sampling_rate      ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `kwargs`

Occurrences: 21

Context: ..._pretrained(cls, pretrained_model_name_or_path, **kwargs):         r"""         Instantiate a [`Wav2Vec2Pr...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...el_key], attribute, value)      @property     def language_model(self):         return self.decoder.model_containe...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `language_model_filenames`

Occurrences: 2

Context: ...nly relevant filenames are downloaded             language_model_filenames = os.path.join(BeamSearchDecoderCTC._LANGUAGE_MOD...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `lm_score`

Occurrences: 9

Context: ... the beams associated with produced text.         lm_score (list of `float`):             Fused lm_score of ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `lm_score_boundary`

Occurrences: 8

Context: ...unk_score_offset: Optional[float] = None,         lm_score_boundary: Optional[bool] = None,         output_word_offse...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `lm_scores`

Occurrences: 7

Context: ...ext and scores         batch_texts, logit_scores, lm_scores, word_offsets = [], [], [], []          for d in ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ... AutoModelForCTC         >>> from datasets import load_dataset         >>> import datasets         >>> import to...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `load_from_dir`

Occurrences: 1

Context: ...tf-8")             decoder = BeamSearchDecoderCTC.load_from_dir(pretrained_model_name_or_path, unigram_encoding) ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `load_from_hf_hub`

Occurrences: 2

Context: ...], and         [`pyctcdecode.BeamSearchDecoderCTC.load_from_hf_hub`].          Please refer to the docstrings of the...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `logit_score`

Occurrences: 8

Context: ...t from. Usually the speech transcription.         logit_score (list of `float` or `float`):             Total l...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `logit_scores`

Occurrences: 7

Context: ...   # extract text and scores         batch_texts, logit_scores, lm_scores, word_offsets = [], [], [], []        ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `logits_list`

Occurrences: 3

Context: ...rrays         # filter out logits padding         logits_list = [array[(array != -100.0).all(axis=-1)] for arra...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `method`

Occurrences: 8

Context: ...ec2 processor.          <Tip>          This class method is simply calling the feature extractor's        ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `missing_decoder_tokens`

Occurrences: 8

Context: ...et and tokenizer's vocab match in content         missing_decoder_tokens = self.get_missing_alphabet_tokens(decoder, token...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `missing_tokens`

Occurrences: 2

Context: ...extra tokens no special tokenizer tokens?         missing_tokens = set(tokenizer_vocab_list) - set(decoder._alphab...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `model`

Occurrences: 20

Context: ...oded words. In combination with sampling rate and model downsampling rate word offsets             can be...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `model_container`

Occurrences: 2

Context: ...bute: str, value: float):         setattr(decoder.model_container[decoder._model_key], attribute, value)      @prop...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `multiprocessing`

Occurrences: 7

Context: ...ullcontext from dataclasses import dataclass from multiprocessing import Pool, get_context, get_start_method from t...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...atureExtractor.save_pretrained`] method, e.g., `./my_model_directory/`.                 - a path or url to a saved fea...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `n_best`

Occurrences: 17

Context: ...       output_word_offsets: bool = False,         n_best: int = 1,     ):         """         Batch decode...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...tensors="pt").input_values         >>> with torch.no_grad():         ...     logits = model(input_values).l...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `nullcontext`

Occurrences: 3

Context: ...ctions.abc import Iterable from contextlib import nullcontext from dataclasses import dataclass from multiproce...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `num_process`

Occurrences: 1

Context: ...  logger.warning(                     "Parameter `num_process` was passed, but it will be ignored since `pool` ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `num_processes`

Occurrences: 4

Context: ...ray,         pool: Optional[Pool] = None,         num_processes: Optional[int] = None,         beam_width: Option...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...ing import TYPE_CHECKING, Optional, Union  import numpy as np  from ...processing_utils import ProcessorM...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `output_char_offsets`

Occurrences: 1

Context: ...> # retrieve word stamps (analogous commands for `output_char_offsets`)         >>> outputs = processor.decode(logits, ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `output_word_offsets`

Occurrences: 9

Context: ...lm_score_boundary: Optional[bool] = None,         output_word_offsets: bool = False,         n_best: int = 1,     ):   ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `preprocessor_config`

Occurrences: 1

Context: ...e*, e.g.,                   `./my_model_directory/preprocessor_config.json`.             **kwargs                 Addit...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 7

Context: ...y)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path, **kwargs):         r"""         Instantiate a [`...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ING, Optional, Union  import numpy as np  from ...processing_utils import ProcessorMixin from ...utils import ModelO...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `pyctcdecode`

Occurrences: 23

Context: ...get_logger(__name__)   if TYPE_CHECKING:     from pyctcdecode import BeamSearchDecoderCTC      from ...feature_...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `pyctcdecode.alphabet`

Occurrences: 1

Context: ...alphabet_tokens(decoder, tokenizer):         from pyctcdecode.alphabet import BLANK_TOKEN_PTN, UNK_TOKEN, UNK_TOKEN_PTN ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `pyctcdecode.constants`

Occurrences: 2

Context: ...oding-multiple-audios).         """          from pyctcdecode.constants import (             DEFAULT_BEAM_WIDTH,         ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...ods for more information.         """         if "raw_speech" in kwargs:             warnings.warn("Using `raw...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...rMixin from ...utils import ModelOutput, logging, requires_backends   logger = logging.get_logger(__name__)   if TYPE...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `reset_params`

Occurrences: 2

Context: ... `set` method in pyctcdecode         self.decoder.reset_params(             alpha=alpha, beta=beta, unk_score_of...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...nput_values = processor(sample["audio"]["array"], return_tensors="pt").input_values         >>> with torch.no_grad...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `sampling_rate`

Occurrences: 7

Context: ...        audio = kwargs.pop("audio", None)         sampling_rate = kwargs.pop("sampling_rate", None)         text ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `save_directory`

Occurrences: 3

Context: ....decoder = decoder      def save_pretrained(self, save_directory):         super().save_pretrained(save_directory)...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...       )          self.decoder = decoder      def save_pretrained(self, save_directory):         super().save_pretr...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `save_to_dir`

Occurrences: 1

Context: ...e_pretrained(save_directory)         self.decoder.save_to_dir(save_directory)      @classmethod     def from_pr...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `score_boundary`

Occurrences: 1

Context: ...tribute in ["alpha", "beta", "unk_score_offset", "score_boundary"]:             value = kwargs.pop(attribute, None...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `snapshot_download`

Occurrences: 1

Context: ...     kwargs.pop("_from_auto", None)             # snapshot_download has no `trust_remote_code` flag             kwarg...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `start_offset`

Occurrences: 8

Context: ...           # word_offsets.append([{"word": t[0], "start_offset": t[1][0], "end_offset": t[1][1]} for t in d[0][1...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `start_time`

Occurrences: 5

Context: ....         "word": d["word"],         ...         "start_time": round(d["start_offset"] * time_offset, 2),     ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `time_offset`

Occurrences: 4

Context: ... output_word_offsets=True)         >>> # compute `time_offset` in seconds as product of downsampling ratio and ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `token_min_logp`

Occurrences: 15

Context: ... beam_prune_logp: Optional[float] = None,         token_min_logp: Optional[float] = None,         hotwords: Option...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...n_utils import FeatureExtractionMixin     from ...tokenization_utils import PreTrainedTokenizerBase   ListOfDict = lis...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...m_pretrained`], Wav2Vec2CTCTokenizer's         [`~tokenization_utils_base.PreTrainedTokenizerBase.from_pretrained`], and   ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `tokenizer_vocab_list`

Occurrences: 6

Context: ...ing alphabet token         # from decoder         tokenizer_vocab_list = list(tokenizer.get_vocab().keys())          # r...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `torch`

Occurrences: 2

Context: ...et         >>> import datasets         >>> import torch          >>> # import model, feature extractor, t...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... retrieve time steps for a model         >>> from transformers import AutoTokenizer, AutoProcessor, AutoModelFor...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `trust_remote_code`

Occurrences: 2

Context: ...o", None)             # snapshot_download has no `trust_remote_code` flag             kwargs.pop("trust_remote_code",...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...g import Pool, get_context, get_start_method from typing import TYPE_CHECKING, Optional, Union  import num...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `unigram_encoding`

Occurrences: 3

Context: ...sfile(pretrained_model_name_or_path):             unigram_encoding = kwargs.get("unigram_encoding", "utf-8")        ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `unk_score_offset`

Occurrences: 9

Context: ...butes         for attribute in ["alpha", "beta", "unk_score_offset", "score_boundary"]:             value = kwargs.p...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...rocessor class for Wav2Vec2 """  import os import warnings from collections.abc import Iterable from context...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `word_delimiter_token`

Occurrences: 1

Context: ...ab_list[i] = ""             if token == tokenizer.word_delimiter_token:                 tokenizer_vocab_list[i] = " "   ...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

### `word_offsets`

Occurrences: 24

Context: ... the beams associated with produced text.         word_offsets (list of `list[dict[str, Union[int, str]]]` or `l...

[View in documentation](processing_wav2vec2_with_lm.py_docs.md)

