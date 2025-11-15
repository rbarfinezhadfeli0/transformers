# Keywords: tokenization_pop2piano.py

**File**: `src/transformers/models/pop2piano/tokenization_pop2piano.py`
**Keywords extracted**: 125

---

## Keyword Index

### `AddedToken`

Occurrences: 9

Context: ...rt BatchFeature from ...tokenization_utils import AddedToken, BatchEncoding, PaddingStrategy, PreTrainedTokeni...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `BatchEncoding`

Occurrences: 13

Context: ...ure from ...tokenization_utils import AddedToken, BatchEncoding, PaddingStrategy, PreTrainedTokenizer, Truncation...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...py as np  from ...feature_extraction_utils import BatchFeature from ...tokenization_utils import AddedToken, Bat...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...-8 # Copyright 2023 The Pop2Piano Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...ano."""  import json import os from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...enization_utils import AddedToken, BatchEncoding, PaddingStrategy, PreTrainedTokenizer, TruncationStrategy from ......

[View in documentation](tokenization_pop2piano.py_docs.md)

### `Pop2PianoTokenizer`

Occurrences: 6

Context: ...requires(backends=("pretty_midi", "torch")) class Pop2PianoTokenizer(PreTrainedTokenizer):     """     Constructs a Po...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...mport AddedToken, BatchEncoding, PaddingStrategy, PreTrainedTokenizer, TruncationStrategy from ...utils import TensorTy...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...okenizer, TruncationStrategy from ...utils import TensorType, is_pretty_midi_available, logging, requires_back...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `TruncationStrategy`

Occurrences: 8

Context: ...chEncoding, PaddingStrategy, PreTrainedTokenizer, TruncationStrategy from ...utils import TensorType, is_pretty_midi_a...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...        )             else:                 raise ValueError("Token type not understood!")          for pitch,...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...atches please use         `batch_encode_plus` or `__call__` method.          Args:             notes (`numpy...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   vocab_files_names = VOCAB_FILES_NAMES      def __init__(         self,         vocab,         default_vel...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `_convert_id_to_token`

Occurrences: 2

Context: ...lf.encoder, **self.added_tokens_encoder)      def _convert_id_to_token(self, token_id: int) -> list:         """        ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `_convert_token_to_id`

Occurrences: 4

Context: ...[0])          return [token_type, value]      def _convert_token_to_id(self, token, token_type="TOKEN_TIME") -> int:    ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `added_tokens_encoder`

Occurrences: 1

Context: ...izer."""         return dict(self.encoder, **self.added_tokens_encoder)      def _convert_id_to_token(self, token_id: in...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ....     """      model_input_names = ["token_ids", "attention_mask"]     vocab_files_names = VOCAB_FILES_NAMES      ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `attention_mask_beatsteps`

Occurrences: 7

Context: ...                `"extrapolated_beatstep"`. Also `"attention_mask_beatsteps"` and                 `"attention_mask_extrapolat...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `attention_mask_extrapolated_beatstep`

Occurrences: 7

Context: ..."attention_mask_beatsteps"` and                 `"attention_mask_extrapolated_beatstep"`                  should be present if they were...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `attention_masks`

Occurrences: 2

Context: ...notes`.         """          # check if they have attention_masks(attention_mask, attention_mask_beatsteps, attenti...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `attention_masks_present`

Occurrences: 5

Context: ...ention_mask_extrapolated_beatstep) or not         attention_masks_present = bool(             hasattr(feature_extractor_out...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `bars_per_batch`

Occurrences: 8

Context: ...np.ndarray,         beat_offset_idx: int,         bars_per_batch: int,         cutoff_time_idx: int,     ):       ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...ose,         )          return token_ids      def batch_decode(         self,         token_ids,         feature...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `batch_encode_plus`

Occurrences: 4

Context: ..., to process multiple batches please use         `batch_encode_plus` or `__call__` method.          Args:            ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `batch_idx`

Occurrences: 3

Context: ...ken_ids are separated by zero arrays)             batch_idx = np.where(feature_extractor_output["attention_ma...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...gs:             notes (`numpy.ndarray` of shape `[batch_size, sequence_length, 4]` or `list` of `pretty_midi.N...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `beat_offset_idx`

Occurrences: 11

Context: ...        self,         tokens: np.ndarray,         beat_offset_idx: int,         bars_per_batch: int,         cutoff...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `bos_token`

Occurrences: 8

Context: ...attention mechanisms or loss computation.         bos_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `current_idx`

Occurrences: 17

Context: ...  def token_time_to_note(number, cutoff_time_idx, current_idx):     current_idx += number     if cutoff_time_id...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `current_velocity`

Occurrences: 9

Context: ...turn current_idx   def token_note_to_note(number, current_velocity, default_velocity, note_onsets_ready, current_idx...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `cutoff_time_idx`

Occurrences: 19

Context: ... "vocab.json", }   def token_time_to_note(number, cutoff_time_idx, current_idx):     current_idx += number     if c...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `default_velocity`

Occurrences: 9

Context: ... def token_note_to_note(number, current_velocity, default_velocity, note_onsets_ready, current_idx, notes):     if n...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `do_not_truncate`

Occurrences: 1

Context: ...airs) is provided.                 - `False` or `'do_not_truncate'` (default): No truncation (i.e., can output batc...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `each_note`

Occurrences: 5

Context: ...:             notes = np.array(                 [[each_note.start, each_note.end, each_note.pitch, each_note....

[View in documentation](tokenization_pop2piano.py_docs.md)

### `each_tokens_ids`

Occurrences: 7

Context: ...dex, end_idx in enumerate(batch_idx):             each_tokens_ids = token_ids[start_idx:end_idx]             # chec...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `encode_plus`

Occurrences: 5

Context: ...oder))          return (out_vocab_file,)      def encode_plus(         self,         notes: Union[np.ndarray, l...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `encoded_batch_token_ids`

Occurrences: 3

Context: ...` containing the tokens ids.         """          encoded_batch_token_ids = []         for i in range(len(notes)):         ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `end_idx`

Occurrences: 3

Context: ...ist = []         start_idx = 0         for index, end_idx in enumerate(batch_idx):             each_tokens_...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `eos_token`

Occurrences: 9

Context: ...set to be this             token instead.         eos_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ck where the whole example ended by searching for eos_token_id and getting the upper bound             each_toke...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `extrapolated_beatstep`

Occurrences: 15

Context: ...t must contain `"beatstep"` and                 `"extrapolated_beatstep"`. Also `"attention_mask_beatsteps"` and         ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `extrapolated_beatsteps`

Occurrences: 2

Context: ...beatsteps'].shape[0]} "                     f"and extrapolated_beatsteps shape - {feature_extractor_output['extrapolated_b...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `feature`

Occurrences: 3

Context: ...p.ndarray`):                 We get beatstep from feature extractor which is also used to get Midi.        ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_utils import BatchFeature from ...tokenization_utils im...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `feature_extractor_output`

Occurrences: 23

Context: ..._decode(         self,         token_ids,         feature_extractor_output: BatchFeature,         return_midi: bool = True, ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `file_utils`

Occurrences: 2

Context: ...locity`.             padding (`bool`, `str` or [`~file_utils.PaddingStrategy`], *optional*, defaults to `False...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `filename_prefix`

Occurrences: 4

Context: ...   def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> tuple[str]:         """...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...lable():     import pretty_midi  logger = logging.get_logger(__name__)   VOCAB_FILES_NAMES = {     "vocab": "v...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `get_vocab`

Occurrences: 1

Context: ...zer."""         return len(self.encoder)      def get_vocab(self):         """Returns the vocabulary of the t...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...ogging, requires_backends, to_numpy from ...utils.import_utils import requires   if is_pretty_midi_available(): ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `initial_tempo`

Occurrences: 1

Context: ...  new_pm = pretty_midi.PrettyMIDI(resolution=384, initial_tempo=120.0)         new_inst = pretty_midi.Instrument(...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...   )          # check for length mismatch between inputs_embeds, beatsteps and extrapolated_beatstep         if a...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `is_batched`

Occurrences: 2

Context: ...tch_size, sequence_length, 4]` or ndim=3.         is_batched = notes.ndim == 3 if isinstance(notes, np.ndarray...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `is_pretty_midi_available`

Occurrences: 2

Context: ...uncationStrategy from ...utils import TensorType, is_pretty_midi_available, logging, requires_backends, to_numpy from ...uti...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `json`

Occurrences: 4

Context: .... """Tokenization class for Pop2Piano."""  import json import os from typing import Optional, Union  imp...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `longest_first`

Occurrences: 1

Context: ... following values:                  - `True` or `'longest_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `max_length`

Occurrences: 25

Context: ...egy: Optional[TruncationStrategy] = None,         max_length: Optional[int] = None,         **kwargs,     ) ->...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `max_sequence_length`

Occurrences: 1

Context: ...    notes (`numpy.ndarray` of shape `[batch_size, max_sequence_length, 4]` or `list` of `pretty_midi.Note` objects):   ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `max_time_idx`

Occurrences: 2

Context: ... notes = np.round(notes).astype(np.int32)         max_time_idx = notes[:, :2].max()          times = [[] for i i...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `midi_notes`

Occurrences: 1

Context: ...token_ids generated by the         transformer to midi_notes and returns them.          Args:             toke...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `midi_tokenizer`

Occurrences: 1

Context: ...ano/blob/fac11e8dcfc73487513f4588e8d0c22a22f2fdc5/midi_tokenizer.py#L257     def relative_tokens_ids_to_notes(    ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...be used a sequence classifier token.     """      model_input_names = ["token_ids", "attention_mask"]     vocab_files...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `new_inst`

Occurrences: 3

Context: ...MIDI(resolution=384, initial_tempo=120.0)         new_inst = pretty_midi.Instrument(program=0)         new_n...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `new_note`

Occurrences: 2

Context: ...offset_idx, pitch, velocity in notes:             new_note = pretty_midi.Note(                 velocity=velo...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `new_notes`

Occurrences: 3

Context: ..._inst = pretty_midi.Instrument(program=0)         new_notes = []          for onset_idx, offset_idx, pitch, v...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `new_pm`

Occurrences: 4

Context: ...requires_backends(self, ["pretty_midi"])          new_pm = pretty_midi.PrettyMIDI(resolution=384, initial_...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `note_on`

Occurrences: 1

Context: ...rent_idx:             # Time shift after previous note_on             offset_idx = current_idx             ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `note_onset`

Occurrences: 5

Context: ..."Token type not understood!")          for pitch, note_onset in enumerate(note_onsets_ready):             # fo...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `note_onsets_ready`

Occurrences: 9

Context: ..._note(number, current_velocity, default_velocity, note_onsets_ready, current_idx, notes):     if note_onsets_ready[nu...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `note_order`

Occurrences: 2

Context: ...:             notes = np.array(notes)             note_order = notes[:, 0] * 128 + notes[:, 1]             not...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `notes_list`

Occurrences: 4

Context: ...        batch_idx = [token_ids.shape[0]]          notes_list = []         pretty_midi_objects_list = []       ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `notes_to_midi`

Occurrences: 3

Context: ... convert batch tokens         to notes then uses `notes_to_midi` method to convert them to Midi.          Args:  ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `num_bars`

Occurrences: 6

Context: ...ity to be used while creating midi Notes.         num_bars (`int`, *optional*, defaults to 2):             D...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `num_tokens_to_remove`

Occurrences: 1

Context: ...nces(                 ids=tokens,                 num_tokens_to_remove=total_len - max_length,                 truncatio...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `numpy`

Occurrences: 13

Context: ...ort os from typing import Optional, Union  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `offset_idx`

Occurrences: 6

Context: ...  # Time shift after previous note_on             offset_idx = current_idx             notes.append([onset_idx...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `offset_sec`

Occurrences: 5

Context: ...       midi = self.notes_to_midi(notes, beatstep, offset_sec=beatstep[beat_offset_idx])         return midi   ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `only_first`

Occurrences: 1

Context: ... batch of pairs) is provided.                 - `'only_first'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `only_second`

Occurrences: 1

Context: ... batch of pairs) is provided.                 - `'only_second'`: Truncate to a maximum length specified with th...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `onset_idx`

Occurrences: 5

Context: ... is not None:         # offset with onset         onset_idx = note_onsets_ready[number]         if onset_idx ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `onsets_ready`

Occurrences: 2

Context: ...ffset_idx, number, default_velocity])             onsets_ready = None if current_velocity == 0 else current_idx ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `out_vocab_file`

Occurrences: 3

Context: ...      return          # Save the encoder.         out_vocab_file = os.path.join(             save_directory, (file...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 6

Context: ...        max_length: Optional[int] = None,         pad_to_multiple_of: Optional[int] = None,         return_attention_m...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `pad_token`

Occurrences: 8

Context: ...):             The end of sequence token.         pad_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `padding_strategy`

Occurrences: 2

Context: ...# get the truncation and padding strategy         padding_strategy, truncation_strategy, max_length, kwargs = self._...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `pretty_midi`

Occurrences: 22

Context: ...uires   if is_pretty_midi_available():     import pretty_midi  logger = logging.get_logger(__name__)   VOCAB_FI...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `pretty_midi_object`

Occurrences: 3

Context: ...ep = to_numpy(extrapolated_beatstep)              pretty_midi_object = self.relative_batch_tokens_ids_to_midi(        ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `pretty_midi_objects`

Occurrences: 1

Context: ...      return BatchEncoding({"notes": notes_list, "pretty_midi_objects": pretty_midi_objects_list})          return Batc...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `pretty_midi_objects_list`

Occurrences: 3

Context: ...en_ids.shape[0]]          notes_list = []         pretty_midi_objects_list = []         start_idx = 0         for index, end...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `relative_batch_tokens_ids_to_midi`

Occurrences: 2

Context: ...          return []         return notes      def relative_batch_tokens_ids_to_midi(         self,         tokens: np.ndarray,       ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `relative_batch_tokens_ids_to_notes`

Occurrences: 3

Context: ...ken}_{token_type}", int(self.unk_token))      def relative_batch_tokens_ids_to_notes(         self,         tokens: np.ndarray,       ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `relative_tokens_ids_to_notes`

Occurrences: 2

Context: ...f_time_idx + _start_idx             _notes = self.relative_tokens_ids_to_notes(                 _tokens,                 start_i...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `remove_invalid_notes`

Occurrences: 1

Context: ...ew_pm.instruments.append(new_inst)         new_pm.remove_invalid_notes()         return new_pm      def save_vocabulary(...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `requires`

Occurrences: 2

Context: ...kends, to_numpy from ...utils.import_utils import requires   if is_pretty_midi_available():     import prett...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `requires_backends`

Occurrences: 3

Context: ...rt TensorType, is_pretty_midi_available, logging, requires_backends, to_numpy from ...utils.import_utils import requi...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `return_attention_mask`

Occurrences: 8

Context: ...pad_to_multiple_of: Optional[int] = None,         return_attention_mask: Optional[bool] = None,         return_tensors: O...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `return_midi`

Occurrences: 5

Context: ...  feature_extractor_output: BatchFeature,         return_midi: bool = True,     ):         r"""         This is...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `return_outputs`

Occurrences: 1

Context: ...the specific tokenizer's default, defined by the `return_outputs` attribute.                  [What are attention ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...rn_attention_mask: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `save_directory`

Occurrences: 6

Context: ...     return new_pm      def save_vocabulary(self, save_directory: str, filename_prefix: Optional[str] = None) -> t...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `save_vocabulary`

Occurrences: 1

Context: ...ve_invalid_notes()         return new_pm      def save_vocabulary(self, save_directory: str, filename_prefix: Optio...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `sequence_length`

Occurrences: 3

Context: ...gs:             notes (`numpy.ndarray` of shape `[sequence_length, 4]` or `list` of `pretty_midi.Note` objects):   ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `start_idx`

Occurrences: 7

Context: ...o_notes(                 _tokens,                 start_idx=_start_idx,                 cutoff_time_idx=_cuto...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `to_numpy`

Occurrences: 4

Context: ...retty_midi_available, logging, requires_backends, to_numpy from ...utils.import_utils import requires   if i...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `token_id`

Occurrences: 3

Context: ...kens_encoder)      def _convert_id_to_token(self, token_id: int) -> list:         """         Decodes the to...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `token_ids`

Occurrences: 24

Context: ...ssifier token.     """      model_input_names = ["token_ids", "attention_mask"]     vocab_files_names = VOCAB...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `token_note_to_note`

Occurrences: 2

Context: ...x, cutoff_time_idx)      return current_idx   def token_note_to_note(number, current_velocity, default_velocity, note_...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `token_time_to_note`

Occurrences: 2

Context: ...ILES_NAMES = {     "vocab": "vocab.json", }   def token_time_to_note(number, cutoff_time_idx, current_idx):     curren...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `token_type`

Occurrences: 11

Context: ...  Returns:             `List`: A list consists of token_type (`str`) and value (`int`).         """          t...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `token_type_value`

Occurrences: 5

Context: ...e (`str`) and value (`int`).         """          token_type_value = self.decoder.get(token_id, f"{self.unk_token}_T...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...tokenization_utils import AddedToken, BatchEncoding, PaddingStrategy...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `tokenization_utils_base`

Occurrences: 3

Context: ...d `velocity`.             truncation_strategy ([`~tokenization_utils_base.TruncationStrategy`], *optional*):               ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `total_len`

Occurrences: 3

Context: ...onvert_token_to_id(pitch, "TOKEN_NOTE"))          total_len = len(tokens)          # truncation         if tr...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `truncate_sequences`

Occurrences: 1

Context: ...len > max_length:             tokens, _, _ = self.truncate_sequences(                 ids=tokens,                 num_...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `truncation_strategy`

Occurrences: 14

Context: ...nion[np.ndarray, list[pretty_midi.Note]],         truncation_strategy: Optional[TruncationStrategy] = None,         max...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ass for Pop2Piano."""  import json import os from typing import Optional, Union  import numpy as np  from ...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `unk_token`

Occurrences: 10

Context: ...rmines cutoff_time_idx in for each token.         unk_token (`str` or `tokenizers.AddedToken`, *optional*, de...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `vocab_files_names`

Occurrences: 1

Context: ...input_names = ["token_ids", "attention_mask"]     vocab_files_names = VOCAB_FILES_NAMES      def __init__(         se...

[View in documentation](tokenization_pop2piano.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       **kwargs,         )      @property     def vocab_size(self):         """Returns the vocabulary size of ...

[View in documentation](tokenization_pop2piano.py_docs.md)

