# Keywords: test_processing_evolla.py

**File**: `tests/models/evolla/test_processing_evolla.py`
**Keywords extracted**: 56

---

## Keyword Index

### `AutoProcessor`

Occurrences: 3

Context: ...e import unittest  from transformers import (     AutoProcessor,     EvollaProcessor, ) from transformers.testing...

[View in documentation](test_processing_evolla.py_docs.md)

### `EvollaProcessor`

Occurrences: 6

Context: ...from transformers import (     AutoProcessor,     EvollaProcessor, ) from transformers.testing_utils import require...

[View in documentation](test_processing_evolla.py_docs.md)

### `EvollaProcessorTest`

Occurrences: 1

Context: ...t("pynwrqhgdlvtmfsaeikc#")   @require_torch class EvollaProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_evolla.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_evolla.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ..._available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_available():     import torch   EVO...

[View in documentation](test_processing_evolla.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...vollaProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = EvollaProcessor      def ...

[View in documentation](test_processing_evolla.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...re_inputs_empty()         else:             raise ValueError(                 f"protein_types should be one of...

[View in documentation](test_processing_evolla.py_docs.md)

### `aa_seq`

Occurrences: 10

Context: ...            ),         }         protein_dict = {"aa_seq": amino_acid_sequence, "foldseek": foldseek_seque...

[View in documentation](test_processing_evolla.py_docs.md)

### `amino_acid_sequence`

Occurrences: 2

Context: ... prepare_input_and_expected_output(self):         amino_acid_sequence = "AAAA"         foldseek_sequence = "dddd"      ...

[View in documentation](test_processing_evolla.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...put_ids", "protein_attention_mask", "input_ids", "attention_mask"]      def prepare_input_and_expected_output(self...

[View in documentation](test_processing_evolla.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ... 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.ba...

[View in documentation](test_processing_evolla.py_docs.md)

### `decoded_processor`

Occurrences: 2

Context: ..., 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]          decoded_processor = processor.batch_decode(predicted_ids)         d...

[View in documentation](test_processing_evolla.py_docs.md)

### `decoded_tok`

Occurrences: 2

Context: ...r = processor.batch_decode(predicted_ids)         decoded_tok = tokenizer.batch_decode(predicted_ids)          ...

[View in documentation](test_processing_evolla.py_docs.md)

### `expected_output`

Occurrences: 5

Context: ... "What is the function of this protein?"          expected_output = {             "protein_input_ids": torch.tensor...

[View in documentation](test_processing_evolla.py_docs.md)

### `foldseek_sequence`

Occurrences: 2

Context: ...lf):         amino_acid_sequence = "AAAA"         foldseek_sequence = "dddd"         question = "What is the function...

[View in documentation](test_processing_evolla.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...le.mkdtemp()          processor = EvollaProcessor.from_pretrained("westlake-repl/Evolla-10B-hf")          processor...

[View in documentation](test_processing_evolla.py_docs.md)

### `get_protein_tokenizer`

Occurrences: 4

Context: ...processor(self):         protein_tokenizer = self.get_protein_tokenizer()         tokenizer = self.get_tokenizer()       ...

[View in documentation](test_processing_evolla.py_docs.md)

### `get_tokenizer`

Occurrences: 4

Context: ....get_protein_tokenizer()         tokenizer = self.get_tokenizer()          processor = EvollaProcessor(protein_to...

[View in documentation](test_processing_evolla.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ... ["protein_input_ids", "protein_attention_mask", "input_ids", "attention_mask"]      def prepare_input_and_ex...

[View in documentation](test_processing_evolla.py_docs.md)

### `input_keys`

Occurrences: 2

Context: ...or.save_pretrained(self.tmpdirname)          self.input_keys = ["protein_input_ids", "protein_attention_mask",...

[View in documentation](test_processing_evolla.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...port require_torch from transformers.utils import is_torch_available  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_evolla.py_docs.md)

### `messages_list`

Occurrences: 7

Context: ...      inputs = processor(proteins=[protein_dict], messages_list=[message])          # check if the input is corre...

[View in documentation](test_processing_evolla.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...          # For now the processor supports only ['pixel_values', 'input_ids', 'attention_mask']         self.ass...

[View in documentation](test_processing_evolla.py_docs.md)

### `predicted_ids`

Occurrences: 3

Context: ...=protein_tokenizer, return_tensors="pt")          predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]] ...

[View in documentation](test_processing_evolla.py_docs.md)

### `prepare_input_and_expected_output`

Occurrences: 2

Context: ...on_mask", "input_ids", "attention_mask"]      def prepare_input_and_expected_output(self):         amino_acid_sequence = "AAAA"      ...

[View in documentation](test_processing_evolla.py_docs.md)

### `prepare_inputs`

Occurrences: 2

Context: ...    },         ]         return proteins      def prepare_inputs(self, protein_types="pair"):         r"""        ...

[View in documentation](test_processing_evolla.py_docs.md)

### `prepare_inputs_empty`

Occurrences: 2

Context: ...    },         ]         return proteins      def prepare_inputs_empty(self):         proteins = [             {        ...

[View in documentation](test_processing_evolla.py_docs.md)

### `prepare_inputs_long`

Occurrences: 2

Context: ...    },         ]         return proteins      def prepare_inputs_long(self):         proteins = [             {        ...

[View in documentation](test_processing_evolla.py_docs.md)

### `prepare_inputs_pair`

Occurrences: 2

Context: ...100)),         }         return proteins      def prepare_inputs_pair(self):         proteins = [             {        ...

[View in documentation](test_processing_evolla.py_docs.md)

### `prepare_inputs_short`

Occurrences: 2

Context: ...    },         ]         return proteins      def prepare_inputs_short(self):         proteins = [             {        ...

[View in documentation](test_processing_evolla.py_docs.md)

### `prepare_inputs_single`

Occurrences: 2

Context: ...:         shutil.rmtree(self.tmpdirname)      def prepare_inputs_single(self):         proteins = {             "aa_seq":...

[View in documentation](test_processing_evolla.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = EvollaProcessor      def setUp(self):         s...

[View in documentation](test_processing_evolla.py_docs.md)

### `protein_attention_mask`

Occurrences: 2

Context: ...         self.input_keys = ["protein_input_ids", "protein_attention_mask", "input_ids", "attention_mask"]      def prepare...

[View in documentation](test_processing_evolla.py_docs.md)

### `protein_dict`

Occurrences: 4

Context: ...               ]             ),         }         protein_dict = {"aa_seq": amino_acid_sequence, "foldseek": fol...

[View in documentation](test_processing_evolla.py_docs.md)

### `protein_input_ids`

Occurrences: 2

Context: ...ned(self.tmpdirname)          self.input_keys = ["protein_input_ids", "protein_attention_mask", "input_ids", "attenti...

[View in documentation](test_processing_evolla.py_docs.md)

### `protein_tokenizer`

Occurrences: 9

Context: ...ted_output      def test_processor(self):         protein_tokenizer = self.get_protein_tokenizer()         tokenizer ...

[View in documentation](test_processing_evolla.py_docs.md)

### `protein_types`

Occurrences: 9

Context: ...    return proteins      def prepare_inputs(self, protein_types="pair"):         r"""         Prepare inputs for ...

[View in documentation](test_processing_evolla.py_docs.md)

### `random`

Occurrences: 17

Context: ...ions and # limitations under the License.  import random import shutil import tempfile import unittest  fr...

[View in documentation](test_processing_evolla.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ocessor, ) from transformers.testing_utils import require_torch from transformers.utils import is_torch_available...

[View in documentation](test_processing_evolla.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...r=tokenizer, protein_tokenizer=protein_tokenizer, return_tensors="pt")          predicted_ids = [[1, 4, 5, 8, 1, 0...

[View in documentation](test_processing_evolla.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ..."westlake-repl/Evolla-10B-hf")          processor.save_pretrained(self.tmpdirname)          self.input_keys = ["pro...

[View in documentation](test_processing_evolla.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...):     processor_class = EvollaProcessor      def setUp(self):         self.tmpdirname = tempfile.mkdtemp...

[View in documentation](test_processing_evolla.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...itations under the License.  import random import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_evolla.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ....tmpdirname, **kwargs).protein_tokenizer      def tearDown(self):         shutil.rmtree(self.tmpdirname)    ...

[View in documentation](test_processing_evolla.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... the License.  import random import shutil import tempfile import unittest  from transformers import (     A...

[View in documentation](test_processing_evolla.py_docs.md)

### `test_model_input_names`

Occurrences: 1

Context: ...istEqual(decoded_tok, decoded_processor)      def test_model_input_names(self):         protein_tokenizer = self.get_prote...

[View in documentation](test_processing_evolla.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...sformers.utils import is_torch_available  from ...test_processing_common import ProcessorTesterMixin   if is_torch_availab...

[View in documentation](test_processing_evolla.py_docs.md)

### `test_processor`

Occurrences: 1

Context: ...n protein_dict, message, expected_output      def test_processor(self):         protein_tokenizer = self.get_prote...

[View in documentation](test_processing_evolla.py_docs.md)

### `test_tokenizer_decode`

Occurrences: 1

Context: ...)         return proteins, messages_list      def test_tokenizer_decode(self):         protein_tokenizer = self.get_prote...

[View in documentation](test_processing_evolla.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ocessor,     EvollaProcessor, ) from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_processing_evolla.py_docs.md)

### `torch`

Occurrences: 6

Context: ...TesterMixin   if is_torch_available():     import torch   EVOLLA_VALID_AA = list("ACDEFGHIKLMNPQRSTVWY#")...

[View in documentation](test_processing_evolla.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...port shutil import tempfile import unittest  from transformers import (     AutoProcessor,     EvollaProcessor, ...

[View in documentation](test_processing_evolla.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... (     AutoProcessor,     EvollaProcessor, ) from transformers.testing_utils import require_torch from transformers.utils impo...

[View in documentation](test_processing_evolla.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...nsformers.testing_utils import require_torch from transformers.utils import is_torch_available  from ...test_processin...

[View in documentation](test_processing_evolla.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...mport random import shutil import tempfile import unittest  from transformers import (     AutoProcessor,   ...

[View in documentation](test_processing_evolla.py_docs.md)

