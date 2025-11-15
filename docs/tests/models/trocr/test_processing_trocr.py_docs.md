# Documentation: test_processing_trocr.py

## File Metadata
- **Path**: `tests/models/trocr/test_processing_trocr.py`
- **Size**: 5,679 bytes
- **Lines**: 134
- **Extension**: `.py`
- **Type**: text

---

## Original Source

```python
import os
import shutil
import tempfile
import unittest

import pytest

from transformers.models.xlm_roberta.tokenization_xlm_roberta import VOCAB_FILES_NAMES
from transformers.testing_utils import (
    require_sentencepiece,
    require_tokenizers,
    require_vision,
)
from transformers.utils import is_vision_available

from ...test_processing_common import ProcessorTesterMixin


if is_vision_available():
    from transformers import TrOCRProcessor, ViTImageProcessor, XLMRobertaTokenizerFast


@require_sentencepiece
@require_tokenizers
@require_vision
class TrOCRProcessorTest(ProcessorTesterMixin, unittest.TestCase):
    text_input_name = "labels"
    processor_class = TrOCRProcessor

    @classmethod
    def setUpClass(cls):
        cls.tmpdirname = tempfile.mkdtemp()

        vocab_tokens = ["[UNK]", "[CLS]", "[SEP]", "[PAD]", "[MASK]", "want", "##want", "##ed", "wa", "un", "runn", "##ing", ",", "low", "lowest"]  # fmt: skip
        cls.vocab_file = os.path.join(cls.tmpdirname, VOCAB_FILES_NAMES["vocab_file"])
        with open(cls.vocab_file, "w", encoding="utf-8") as vocab_writer:
            vocab_writer.write("".join([x + "\n" for x in vocab_tokens]))

        image_processor = ViTImageProcessor.from_pretrained("hf-internal-testing/tiny-random-vit")
        tokenizer = XLMRobertaTokenizerFast.from_pretrained("FacebookAI/xlm-roberta-base")
        processor = TrOCRProcessor(image_processor=image_processor, tokenizer=tokenizer)
        processor.save_pretrained(cls.tmpdirname)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmpdirname, ignore_errors=True)

    def get_tokenizer(self, **kwargs):
        return XLMRobertaTokenizerFast.from_pretrained(self.tmpdirname, **kwargs)

    def get_image_processor(self, **kwargs):
        return ViTImageProcessor.from_pretrained(self.tmpdirname, **kwargs)

    def test_save_load_pretrained_default(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            image_processor = self.get_image_processor()
            tokenizer = self.get_tokenizer()
            processor = TrOCRProcessor(image_processor=image_processor, tokenizer=tokenizer)

            processor.save_pretrained(tmpdir)
            processor = TrOCRProcessor.from_pretrained(tmpdir)

        self.assertIsInstance(processor.tokenizer, XLMRobertaTokenizerFast)
        self.assertEqual(processor.tokenizer.get_vocab(), tokenizer.get_vocab())
        self.assertIsInstance(processor.image_processor, ViTImageProcessor)
        self.assertEqual(processor.image_processor.to_json_string(), image_processor.to_json_string())

    def test_save_load_pretrained_additional_features(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            processor = TrOCRProcessor(tokenizer=self.get_tokenizer(), image_processor=self.get_image_processor())
            processor.save_pretrained(tmpdir)
            tokenizer_add_kwargs = self.get_tokenizer(bos_token="(BOS)", eos_token="(EOS)")
            image_processor_add_kwargs = self.get_image_processor(do_normalize=False, padding_value=1.0)

            processor = TrOCRProcessor.from_pretrained(
                tmpdir, bos_token="(BOS)", eos_token="(EOS)", do_normalize=False, padding_value=1.0
            )

        self.assertIsInstance(processor.tokenizer, XLMRobertaTokenizerFast)
        self.assertEqual(processor.tokenizer.get_vocab(), tokenizer_add_kwargs.get_vocab())

        self.assertEqual(processor.image_processor.to_json_string(), image_processor_add_kwargs.to_json_string())
        self.assertIsInstance(processor.image_processor, ViTImageProcessor)

    def test_image_processor(self):
        image_processor = self.get_image_processor()
        tokenizer = self.get_tokenizer()
        processor = TrOCRProcessor(tokenizer=tokenizer, image_processor=image_processor)
        image_input = self.prepare_image_inputs()

        input_feat_extract = image_processor(image_input, return_tensors="np")
        input_processor = processor(images=image_input, return_tensors="np")

        for key in input_feat_extract:
            self.assertAlmostEqual(input_feat_extract[key].sum(), input_processor[key].sum(), delta=1e-2)

    def test_tokenizer(self):
        image_processor = self.get_image_processor()
        tokenizer = self.get_tokenizer()
        processor = TrOCRProcessor(tokenizer=tokenizer, image_processor=image_processor)
        input_str = "lower newer"

        encoded_processor = processor(text=input_str)
        encoded_tok = tokenizer(input_str)

        for key in encoded_tok:
            self.assertListEqual(encoded_tok[key], encoded_processor[key])

    def test_processor_text(self):
        image_processor = self.get_image_processor()
        tokenizer = self.get_tokenizer()
        processor = TrOCRProcessor(tokenizer=tokenizer, image_processor=image_processor)
        input_str = "lower newer"
        image_input = self.prepare_image_inputs()

        inputs = processor(text=input_str, images=image_input)

        self.assertListEqual(list(inputs.keys()), ["pixel_values", "labels"])

        # test if it raises when no input is passed
        with pytest.raises(ValueError):
            processor()

    def test_tokenizer_decode(self):
        image_processor = self.get_image_processor()
        tokenizer = self.get_tokenizer()
        processor = TrOCRProcessor(tokenizer=tokenizer, image_processor=image_processor)
        predicted_ids = [[1, 4, 5, 8, 1, 0, 8], [3, 4, 3, 1, 1, 8, 9]]

        decoded_processor = processor.batch_decode(predicted_ids)
        decoded_tok = tokenizer.batch_decode(predicted_ids)

        self.assertListEqual(decoded_tok, decoded_processor)

```

---

## High-Level Overview

This file is `test_processing_trocr.py` located at `tests/models/trocr`.

It imports 9 module(s).

Defines 1 class(es): TrOCRProcessorTest

---

## Detailed Walkthrough

### Class: `TrOCRProcessorTest`

No documentation

### Function: `setUpClass(cls)`

No documentation

### Function: `tearDownClass(cls)`

No documentation

### Function: `get_tokenizer(self, **kwargs)`

No documentation

### Function: `get_image_processor(self, **kwargs)`

No documentation

### Function: `test_save_load_pretrained_default(self)`

No documentation

### Function: `test_save_load_pretrained_additional_features(self)`

No documentation

### Function: `test_image_processor(self)`

No documentation

### Function: `test_tokenizer(self)`

No documentation

### Function: `test_processor_text(self)`

No documentation

### Function: `test_tokenizer_decode(self)`

No documentation


---

## Usage Examples

No explicit usage examples found in `test_processing_trocr.py`.


Please refer to test files or documentation for usage patterns.

---

## Performance & Security Notes

No specific performance or security concerns identified.

---

## Related Files

No direct file dependencies identified.

---

## Testing Information

`test_processing_trocr.py` appears to be a test file.

Contains 6 test function(s):

- `test_save_load_pretrained_default`
- `test_save_load_pretrained_additional_features`
- `test_image_processor`
- `test_tokenizer`
- `test_processor_text`
- `test_tokenizer_decode`

---

*Generated by Repo Book Generator v1.0.0*
*Source commit: 8598421b5120a6a57efe9f57fbfda9bfed29a4dc*
