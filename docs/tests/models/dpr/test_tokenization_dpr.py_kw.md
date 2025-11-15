# Keywords: test_tokenization_dpr.py

**File**: `tests/models/dpr/test_tokenization_dpr.py`
**Keywords extracted**: 36

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ... from transformers.tokenization_utils_base import BatchEncoding  from ..bert import test_tokenization_bert   @req...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `BertTokenizationTest`

Occurrences: 3

Context: ...extEncoderTokenizationTest(test_tokenization_bert.BertTokenizationTest):     tokenizer_class = DPRContextEncoderTokenize...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `DPRContextEncoderTokenizationTest`

Occurrences: 1

Context: ...est_tokenization_bert   @require_tokenizers class DPRContextEncoderTokenizationTest(test_tokenization_bert.BertTokenizationTest):    ...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `DPRQuestionEncoderTokenizationTest`

Occurrences: 1

Context: ...coder-single-nq-base"   @require_tokenizers class DPRQuestionEncoderTokenizationTest(test_tokenization_bert.BertTokenizationTest):    ...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `DPRReaderTokenizationTest`

Occurrences: 1

Context: ...coder-single-nq-base"   @require_tokenizers class DPRReaderTokenizationTest(test_tokenization_bert.BertTokenizationTest):    ...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `add_special_tokens`

Occurrences: 6

Context: ...   text_1 = tokenizer.encode("question sequence", add_special_tokens=False)         text_2 = tokenizer.encode("title s...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...input_ids", encoded_input)         self.assertIn("attention_mask", encoded_input)         self.assertListEqual(enc...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `ctx_encoder`

Occurrences: 3

Context: ...zer = True     from_pretrained_id = "facebook/dpr-ctx_encoder-single-nq-base"   @require_tokenizers class DPRQu...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `decode_best_spans`

Occurrences: 1

Context: ...d_index] = 10         predicted_spans = tokenizer.decode_best_spans(reader_input, reader_output)         self.assertE...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `doc_id`

Occurrences: 1

Context: ...ndex)         self.assertEqual(predicted_spans[0].doc_id, 0)      @slow     def test_call(self):         t...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `encoded_input`

Occurrences: 4

Context: ... text_1 + [102] + text_2 + [102] + text_3         encoded_input = tokenizer(questions=["question sequence"], titl...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `end_index`

Occurrences: 4

Context: ...d_logits, relevance_logits)          start_index, end_index = 8, 9         start_logits[0][start_index] = 10 ...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `end_logits`

Occurrences: 3

Context: ... start_logits = [[0] * len(input_ids[0])]         end_logits = [[0] * len(input_ids[0])]         relevance_log...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `expected_input_ids`

Occurrences: 2

Context: ...text sequence", add_special_tokens=False)         expected_input_ids = [101] + text_1 + [102] + text_2 + [102] + text_...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...s(self):         tokenizer = self.tokenizer_class.from_pretrained("google-bert/bert-base-uncased")          text_1 ...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `from_pretrained_id`

Occurrences: 3

Context: ...rTokenizerFast     test_rust_tokenizer = True     from_pretrained_id = "facebook/dpr-ctx_encoder-single-nq-base"   @re...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...sequence " * 4, add_special_tokens=False)         input_ids = [[101] + text_1 + [102] + text_2 + [102] + text...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `predicted_spans`

Occurrences: 4

Context: ... 10         end_logits[0][end_index] = 10         predicted_spans = tokenizer.decode_best_spans(reader_input, reade...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `reader_input`

Occurrences: 2

Context: ...text_1 + [102] + text_2 + [102] + text_3]         reader_input = BatchEncoding({"input_ids": input_ids})        ...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `reader_output`

Occurrences: 2

Context: ...t_ids[0])]         relevance_logits = [0]         reader_output = DPRReaderOutput(start_logits, end_logits, relev...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `relevance_logits`

Occurrences: 2

Context: ...   end_logits = [[0] * len(input_ids[0])]         relevance_logits = [0]         reader_output = DPRReaderOutput(sta...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `require_tokenizers`

Occurrences: 4

Context: ...zerFast, ) from transformers.testing_utils import require_tokenizers, slow from transformers.tokenization_utils_base i...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `rust_tokenizer_class`

Occurrences: 3

Context: ... tokenizer_class = DPRContextEncoderTokenizer     rust_tokenizer_class = DPRContextEncoderTokenizerFast     test_rust_to...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `start_index`

Occurrences: 4

Context: ...rt_logits, end_logits, relevance_logits)          start_index, end_index = 8, 9         start_logits[0][start_i...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `start_logits`

Occurrences: 3

Context: ... BatchEncoding({"input_ids": input_ids})          start_logits = [[0] * len(input_ids[0])]         end_logits = ...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `test_call`

Occurrences: 1

Context: ...(predicted_spans[0].doc_id, 0)      @slow     def test_call(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `test_decode_best_spans`

Occurrences: 1

Context: ...pr-ctx_encoder-single-nq-base"      @slow     def test_decode_best_spans(self):         tokenizer = self.tokenizer_class.f...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `test_rust_tokenizer`

Occurrences: 3

Context: ...enizer_class = DPRContextEncoderTokenizerFast     test_rust_tokenizer = True     from_pretrained_id = "facebook/dpr-ctx...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `test_tokenization_bert`

Occurrences: 4

Context: ...ils_base import BatchEncoding  from ..bert import test_tokenization_bert   @require_tokenizers class DPRContextEncoderToke...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...,     DPRReaderTokenizerFast, ) from transformers.testing_utils import require_tokenizers, slow from transformers...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...import require_tokenizers, slow from transformers.tokenization_utils_base import BatchEncoding  from ..bert import test_tok...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `tokenizer_class`

Occurrences: 5

Context: ...test_tokenization_bert.BertTokenizationTest):     tokenizer_class = DPRContextEncoderTokenizer     rust_tokenizer_c...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ssions and # limitations under the License.  from transformers import (     DPRContextEncoderTokenizer,     DPRC...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...aderTokenizer,     DPRReaderTokenizerFast, ) from transformers.testing_utils import require_tokenizers, slow from transformers...

[View in documentation](test_tokenization_dpr.py_docs.md)

### `transformers.tokenization_utils_base`

Occurrences: 1

Context: ...esting_utils import require_tokenizers, slow from transformers.tokenization_utils_base import BatchEncoding  from ..bert import test_tok...

[View in documentation](test_tokenization_dpr.py_docs.md)

