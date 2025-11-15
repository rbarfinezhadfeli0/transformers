# Keywords: feature_extraction_markuplm.py

**File**: `src/transformers/models/markuplm/feature_extraction_markuplm.py`
**Keywords extracted**: 43

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...ort html  from ...feature_extraction_utils import BatchFeature, FeatureExtractionMixin from ...utils import is_b...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `BeautifulSoup`

Occurrences: 2

Context: ...4_available():     import bs4     from bs4 import BeautifulSoup   logger = logging.get_logger(__name__)   class M...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 2

Context: ... ...feature_extraction_utils import BatchFeature, FeatureExtractionMixin from ...utils import is_bs4_available, logging, r...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `HTML`

Occurrences: 5

Context: ...get a list of nodes and corresponding xpaths from HTML     strings.      This feature extractor inherits...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `MarkupLMFeatureExtractor`

Occurrences: 4

Context: ...p   logger = logging.get_logger(__name__)   class MarkupLMFeatureExtractor(FeatureExtractionMixin):     r"""     Constructs ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `NavigableString`

Occurrences: 1

Context: ...s:             if isinstance(element, bs4.element.NavigableString):                 if type(element.parent) is not ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `PreTrainedFeatureExtractor`

Occurrences: 1

Context: ...tractor inherits from [`~feature_extraction_utils.PreTrainedFeatureExtractor`] which contains most     of the main methods. Us...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...rings) != len(string2xtag_seq):             raise ValueError("Number of doc strings and xtags does not corresp...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...path += f"[{subs}]"         return xpath      def __call__(self, html_strings) -> BatchFeature:         """ ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...mation regarding those methods.      """      def __init__(self, **kwargs):         requires_backends(self, ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `all_doc_strings`

Occurrences: 8

Context: ...eautifulSoup(html_string, "html.parser")          all_doc_strings = []         string2xtag_seq = []         string2...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `construct_xpath`

Occurrences: 2

Context: ...rings, string2xtag_seq, string2xsubs_seq      def construct_xpath(self, xpath_tags, xpath_subscripts):         xpat...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `dict_keys`

Occurrences: 2

Context: ...         >>> print(encoding.keys())         >>> # dict_keys(['nodes', 'xpaths'])          >>> # batched examp...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ...data = {"nodes": nodes, "xpaths": xpaths}         encoded_inputs = BatchFeature(data=data, tensor_type=None)      ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `feature_extraction_utils`

Occurrences: 2

Context: ...tor class for MarkupLM. """  import html  from ...feature_extraction_utils import BatchFeature, FeatureExtractionMixin from ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: .....     single_html_string = f.read()          >>> feature_extractor = MarkupLMFeatureExtractor()          >>> # singl...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `find_all`

Occurrences: 1

Context: ...pe: bs4.element.Tag             siblings = parent.find_all(child.name, recursive=False)             xpath_ta...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from bs4 import BeautifulSoup   logger = logging.get_logger(__name__)   class MarkupLMFeatureExtractor(Featur...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `get_three_from_single`

Occurrences: 2

Context: ...     return xpath_tags, xpath_subscripts      def get_three_from_single(self, html_string):         html_code = Beautiful...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `html`

Occurrences: 6

Context: ...Feature extractor class for MarkupLM. """  import html  from ...feature_extraction_utils import BatchFea...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `html_code`

Occurrences: 2

Context: ...get_three_from_single(self, html_string):         html_code = BeautifulSoup(html_string, "html.parser")      ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `html_string`

Occurrences: 4

Context: ...h_subscripts      def get_three_from_single(self, html_string):         html_code = BeautifulSoup(html_string, ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `html_strings`

Occurrences: 12

Context: ...s}]"         return xpath      def __call__(self, html_strings) -> BatchFeature:         """         Main method...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `is_batched`

Occurrences: 2

Context: ...ype {type(html_strings)}."             )          is_batched = isinstance(html_strings, (list, tuple)) and (is...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `is_bs4_available`

Occurrences: 2

Context: ...ture, FeatureExtractionMixin from ...utils import is_bs4_available, logging, requires_backends   if is_bs4_available...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `multi_html_strings`

Occurrences: 4

Context: ...hs'])          >>> # batched example          >>> multi_html_strings = []          >>> with open(page_name_2) as f:   ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...n from ...utils import is_bs4_available, logging, requires_backends   if is_bs4_available():     import bs4     from ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `single_html_string`

Occurrences: 2

Context: ... >>> with open(page_name_1) as f:         ...     single_html_string = f.read()          >>> feature_extractor = Marku...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `sub_list`

Occurrences: 2

Context: ...path_strings = []             for node, tag_list, sub_list in zip(all_doc_strings, string2xtag_seq, string2x...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `tag_list`

Occurrences: 2

Context: ...         xpath_strings = []             for node, tag_list, sub_list in zip(all_doc_strings, string2xtag_seq...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...         encoded_inputs = BatchFeature(data=data, tensor_type=None)          return encoded_inputs   __all__ = ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `text_in_this_tag`

Occurrences: 3

Context: ...ag:                     continue                  text_in_this_tag = html.unescape(element).strip()                 ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from transformers import MarkupLMFeatureExtractor          >>> page...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `valid_strings`

Occurrences: 4

Context: ...  # Input type checking for clearer error         valid_strings = False          # Check that strings has a valid...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `which`

Occurrences: 2

Context: ...ure_extraction_utils.PreTrainedFeatureExtractor`] which contains most     of the main methods. Users shou...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `xpath_soup`

Occurrences: 2

Context: ...s4"])         super().__init__(**kwargs)      def xpath_soup(self, element):         xpath_tags = []         x...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `xpath_string`

Occurrences: 2

Context: ...ring2xtag_seq, string2xsubs_seq):                 xpath_string = self.construct_xpath(tag_list, sub_list)       ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `xpath_strings`

Occurrences: 3

Context: ...        nodes.append(all_doc_strings)             xpath_strings = []             for node, tag_list, sub_list in ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `xpath_subscripts`

Occurrences: 8

Context: ...p(self, element):         xpath_tags = []         xpath_subscripts = []         child = element if element.name else...

[View in documentation](feature_extraction_markuplm.py_docs.md)

### `xpath_tags`

Occurrences: 8

Context: ...args)      def xpath_soup(self, element):         xpath_tags = []         xpath_subscripts = []         child ...

[View in documentation](feature_extraction_markuplm.py_docs.md)

