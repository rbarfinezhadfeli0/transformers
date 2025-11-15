# Keywords: test_processing_bark.py

**File**: `tests/models/bark/test_processing_bark.py`
**Keywords extracted**: 49

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...est  import numpy as np  from transformers import AutoTokenizer, BarkProcessor from transformers.testing_utils im...

[View in documentation](test_processing_bark.py_docs.md)

### `BarkProcessor`

Occurrences: 7

Context: ...py as np  from transformers import AutoTokenizer, BarkProcessor from transformers.testing_utils import require_to...

[View in documentation](test_processing_bark.py_docs.md)

### `BarkProcessorTest`

Occurrences: 1

Context: ...import require_torch, slow   @require_torch class BarkProcessorTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_processing_bark.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_bark.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...  @require_torch class BarkProcessorTest(unittest.TestCase):     def setUp(self):         self.checkpoint = ...

[View in documentation](test_processing_bark.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ..._length",             max_length=256,             add_special_tokens=False,             return_attention_mask=True,   ...

[View in documentation](test_processing_bark.py_docs.md)

### `bos_token`

Occurrences: 2

Context: ...        tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")          processor = ...

[View in documentation](test_processing_bark.py_docs.md)

### `coarse_prompt`

Occurrences: 1

Context: ..."semantic_prompt": np.ones(seq_len),             "coarse_prompt": np.ones((nb_codebooks_coarse, seq_len)),       ...

[View in documentation](test_processing_bark.py_docs.md)

### `encoded_processor`

Occurrences: 2

Context: ...sor = BarkProcessor(tokenizer=tokenizer)          encoded_processor = processor(text=self.input_string)          enco...

[View in documentation](test_processing_bark.py_docs.md)

### `encoded_tok`

Occurrences: 3

Context: ...ssor = processor(text=self.input_string)          encoded_tok = tokenizer(             self.input_string,      ...

[View in documentation](test_processing_bark.py_docs.md)

### `eos_token`

Occurrences: 2

Context: ...dd_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")          processor = BarkProcessor.from_...

[View in documentation](test_processing_bark.py_docs.md)

### `fine_prompt`

Occurrences: 1

Context: ...nes((nb_codebooks_coarse, seq_len)),             "fine_prompt": np.ones((nb_codebooks_total, seq_len)),        ...

[View in documentation](test_processing_bark.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...zer(self, **kwargs):         return AutoTokenizer.from_pretrained(self.checkpoint, **kwargs)      def tearDown(self...

[View in documentation](test_processing_bark.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ...eddings_directory = "speaker_embeddings"      def get_tokenizer(self, **kwargs):         return AutoTokenizer.fro...

[View in documentation](test_processing_bark.py_docs.md)

### `get_vocab`

Occurrences: 4

Context: ...me)          self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())      @slow     def test...

[View in documentation](test_processing_bark.py_docs.md)

### `history_prompt`

Occurrences: 2

Context: ...preset)          processed_voice_preset = inputs["history_prompt"]         for key in voice_preset:             se...

[View in documentation](test_processing_bark.py_docs.md)

### `input_string`

Occurrences: 6

Context: ...  self.voice_preset = "en_speaker_1"         self.input_string = "This is a test string"         self.speaker_em...

[View in documentation](test_processing_bark.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...          self.input_string,             padding="max_length",             max_length=256,             add_spe...

[View in documentation](test_processing_bark.py_docs.md)

### `nb_codebooks_coarse`

Occurrences: 2

Context: ...ict_path,         )          seq_len = 35         nb_codebooks_coarse = 2         nb_codebooks_total = 8          voice...

[View in documentation](test_processing_bark.py_docs.md)

### `nb_codebooks_total`

Occurrences: 2

Context: ..._len = 35         nb_codebooks_coarse = 2         nb_codebooks_total = 8          voice_preset = {             "semant...

[View in documentation](test_processing_bark.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rt shutil import tempfile import unittest  import numpy as np  from transformers import AutoTokenizer, Ba...

[View in documentation](test_processing_bark.py_docs.md)

### `pretrained_processor_name_or_path`

Occurrences: 2

Context: ...ssor = BarkProcessor.from_pretrained(             pretrained_processor_name_or_path=self.checkpoint,             speaker_embeddings_d...

[View in documentation](test_processing_bark.py_docs.md)

### `processed_voice_preset`

Occurrences: 4

Context: ...input_string, voice_preset=voice_preset)          processed_voice_preset = inputs["history_prompt"]         for key in voi...

[View in documentation](test_processing_bark.py_docs.md)

### `processing_bark`

Occurrences: 2

Context: ...bfe665080fd746b2bb60/src/transformers/models/bark/processing_bark.py#L89         # https://github.com/huggingface/t...

[View in documentation](test_processing_bark.py_docs.md)

### `remove_unavailable`

Occurrences: 1

Context: ...ing.         processor._verify_speaker_embeddings(remove_unavailable=True)         processor.save_pretrained(         ...

[View in documentation](test_processing_bark.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...kProcessor from transformers.testing_utils import require_torch, slow   @require_torch class BarkProcessorTest(un...

[View in documentation](test_processing_bark.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...            add_special_tokens=False,             return_attention_mask=True,             return_token_type_ids=False,   ...

[View in documentation](test_processing_bark.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...          return_attention_mask=True,             return_token_type_ids=False,         )          for key in encoded_tok:...

[View in documentation](test_processing_bark.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...Processor(tokenizer=tokenizer)          processor.save_pretrained(self.tmpdirname)         processor = BarkProcesso...

[View in documentation](test_processing_bark.py_docs.md)

### `semantic_prompt`

Occurrences: 1

Context: ..._total = 8          voice_preset = {             "semantic_prompt": np.ones(seq_len),             "coarse_prompt": ...

[View in documentation](test_processing_bark.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ....speaker_embeddings_dict_path,         )          seq_len = 35         nb_codebooks_coarse = 2         nb_c...

[View in documentation](test_processing_bark.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...ass BarkProcessorTest(unittest.TestCase):     def setUp(self):         self.checkpoint = "suno/bark-small...

[View in documentation](test_processing_bark.py_docs.md)

### `shutil`

Occurrences: 2

Context: ... limitations under the License.  import os import shutil import tempfile import unittest  import numpy as ...

[View in documentation](test_processing_bark.py_docs.md)

### `speaker_embeddings`

Occurrences: 1

Context: ...son"         self.speaker_embeddings_directory = "speaker_embeddings"      def get_tokenizer(self, **kwargs):         ...

[View in documentation](test_processing_bark.py_docs.md)

### `speaker_embeddings_dict_path`

Occurrences: 8

Context: ...put_string = "This is a test string"         self.speaker_embeddings_dict_path = "speaker_embeddings_path.json"         self.spe...

[View in documentation](test_processing_bark.py_docs.md)

### `speaker_embeddings_directory`

Occurrences: 3

Context: ...ath = "speaker_embeddings_path.json"         self.speaker_embeddings_directory = "speaker_embeddings"      def get_tokenizer(sel...

[View in documentation](test_processing_bark.py_docs.md)

### `speaker_embeddings_path`

Occurrences: 1

Context: ...ing"         self.speaker_embeddings_dict_path = "speaker_embeddings_path.json"         self.speaker_embeddings_directory =...

[View in documentation](test_processing_bark.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...om_pretrained(self.checkpoint, **kwargs)      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_bark.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...nder the License.  import os import shutil import tempfile import unittest  import numpy as np  from transfo...

[View in documentation](test_processing_bark.py_docs.md)

### `test_save_load_pretrained_additional_features`

Occurrences: 1

Context: ...ocab(), tokenizer.get_vocab())      @slow     def test_save_load_pretrained_additional_features(self):         processor = BarkProcessor.from_pre...

[View in documentation](test_processing_bark.py_docs.md)

### `test_save_load_pretrained_default`

Occurrences: 1

Context: ...:         shutil.rmtree(self.tmpdirname)      def test_save_load_pretrained_default(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_bark.py_docs.md)

### `test_speaker_embeddings`

Occurrences: 1

Context: ...cab(), tokenizer_add_kwargs.get_vocab())      def test_speaker_embeddings(self):         processor = BarkProcessor.from_pre...

[View in documentation](test_processing_bark.py_docs.md)

### `test_tokenizer`

Occurrences: 1

Context: ..._string, voice_preset=self.voice_preset)      def test_tokenizer(self):         tokenizer = self.get_tokenizer()  ...

[View in documentation](test_processing_bark.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rt AutoTokenizer, BarkProcessor from transformers.testing_utils import require_torch, slow   @require_torch class...

[View in documentation](test_processing_bark.py_docs.md)

### `tokenizer_add_kwargs`

Occurrences: 2

Context: ....speaker_embeddings_directory,         )          tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token...

[View in documentation](test_processing_bark.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...empfile import unittest  import numpy as np  from transformers import AutoTokenizer, BarkProcessor from transfor...

[View in documentation](test_processing_bark.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...sformers import AutoTokenizer, BarkProcessor from transformers.testing_utils import require_torch, slow   @require_torch class...

[View in documentation](test_processing_bark.py_docs.md)

### `unittest`

Occurrences: 2

Context: ....  import os import shutil import tempfile import unittest  import numpy as np  from transformers import Aut...

[View in documentation](test_processing_bark.py_docs.md)

### `voice_preset`

Occurrences: 13

Context: ...self.tmpdirname = tempfile.mkdtemp()         self.voice_preset = "en_speaker_1"         self.input_string = "Thi...

[View in documentation](test_processing_bark.py_docs.md)

