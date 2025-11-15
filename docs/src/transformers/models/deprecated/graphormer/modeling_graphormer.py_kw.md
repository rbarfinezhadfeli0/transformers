# Keywords: modeling_graphormer.py

**File**: `src/transformers/models/deprecated/graphormer/modeling_graphormer.py`
**Keywords extracted**: 192

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...nitialization as init from ....activations import ACT2FN from ....modeling_outputs import (     BaseModelO...

[View in documentation](modeling_graphormer.py_docs.md)

### `AssertionError`

Occurrences: 13

Context: ...ight.size(1) % block_size != 0:             raise AssertionError("Input features must be a multiple of block sizes...

[View in documentation](modeling_graphormer.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from .... import init...

[View in documentation](modeling_graphormer.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...ort ACT2FN from ....modeling_outputs import (     BaseModelOutputWithNoAttention,     SequenceClassifierOutput, ) from ....modelin...

[View in documentation](modeling_graphormer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ....nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from .... import initialization as init...

[View in documentation](modeling_graphormer.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...torch.LongTensor,         perturb: Optional[torch.FloatTensor] = None,         masked_tokens: None = None,     ...

[View in documentation](modeling_graphormer.py_docs.md)

### `GraphormerConfig`

Occurrences: 10

Context: ...ort logging from .configuration_graphormer import GraphormerConfig   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modeling_graphormer.py_docs.md)

### `GraphormerDecoderHead`

Occurrences: 2

Context: ...           return inner_states, graph_rep   class GraphormerDecoderHead(nn.Module):     def __init__(self, embedding_dim:...

[View in documentation](modeling_graphormer.py_docs.md)

### `GraphormerForGraphClassification`

Occurrences: 4

Context: ...del for a downstream classification task, use     GraphormerForGraphClassification instead. For any other downstream task, feel free...

[View in documentation](modeling_graphormer.py_docs.md)

### `GraphormerGraphAttnBias`

Occurrences: 2

Context: ...dim=1)          return graph_node_feature   class GraphormerGraphAttnBias(nn.Module):     """     Compute attention bias fo...

[View in documentation](modeling_graphormer.py_docs.md)

### `GraphormerGraphEncoder`

Occurrences: 4

Context: ..._nodes)          return input_nodes, attn   class GraphormerGraphEncoder(nn.Module):     def __init__(self, config: Grapho...

[View in documentation](modeling_graphormer.py_docs.md)

### `GraphormerGraphEncoderLayer`

Occurrences: 2

Context: ...torch.Tensor:         return attn_weights   class GraphormerGraphEncoderLayer(nn.Module):     def __init__(self, config: Grapho...

[View in documentation](modeling_graphormer.py_docs.md)

### `GraphormerGraphNodeFeature`

Occurrences: 2

Context: ...obs[i] > self.p):                 yield m   class GraphormerGraphNodeFeature(nn.Module):     """     Compute node features for...

[View in documentation](modeling_graphormer.py_docs.md)

### `GraphormerModel`

Occurrences: 3

Context: ...module.apply(self.init_graphormer_params)   class GraphormerModel(GraphormerPreTrainedModel):     """The Graphormer...

[View in documentation](modeling_graphormer.py_docs.md)

### `GraphormerMultiheadAttention`

Occurrences: 6

Context: ...  # reset          return graph_attn_bias   class GraphormerMultiheadAttention(nn.Module):     """Multi-headed attention.      S...

[View in documentation](modeling_graphormer.py_docs.md)

### `GraphormerPreTrainedModel`

Occurrences: 4

Context: ...t_learned_bias         return input_nodes   class GraphormerPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_graphormer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 Microsoft, clefourrier The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_graphormer.py_docs.md)

### `Iterable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Iterable, Iterator from typing import Optional, Union  imp...

[View in documentation](modeling_graphormer.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...e68d661b7226d/fairseq/modules/layer_drop.py     A LayerDrop implementation based on [`torch.nn.ModuleList`]. ...

[View in documentation](modeling_graphormer.py_docs.md)

### `LayerDropList`

Occurrences: 1

Context: ...l layers.      Usage:      ```python     layers = LayerDropList(p=0.5, modules=[layer1, layer2, layer3])     for ...

[View in documentation](modeling_graphormer.py_docs.md)

### `LayerDropModuleList`

Occurrences: 3

Context: ...hook(_forward_pre_hook)     return module   class LayerDropModuleList(nn.ModuleList):     """     From:     https://git...

[View in documentation](modeling_graphormer.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...tion layer         self.self_attn_layer_norm = nn.LayerNorm(self.embedding_dim)          self.fc1 = self.buil...

[View in documentation](modeling_graphormer.py_docs.md)

### `LongTensor`

Occurrences: 29

Context: ...forward(         self,         input_nodes: torch.LongTensor,         in_degree: torch.LongTensor,         out...

[View in documentation](modeling_graphormer.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...     return module   class LayerDropModuleList(nn.ModuleList):     """     From:     https://github.com/facebo...

[View in documentation](modeling_graphormer.py_docs.md)

### `NotImplementedError`

Occurrences: 4

Context: ....Linear, nn.Embedding, nn.Conv2d)):         raise NotImplementedError("Module unsupported for quant_noise.")      # tes...

[View in documentation](modeling_graphormer.py_docs.md)

### `Optional`

Occurrences: 19

Context: ....abc import Iterable, Iterator from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modeling_graphormer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...lassifierOutput, ) from ....modeling_utils import PreTrainedModel from ....utils import logging from .configuration...

[View in documentation](modeling_graphormer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Graphormer model."""  import math from collection...

[View in documentation](modeling_graphormer.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ... import (     BaseModelOutputWithNoAttention,     SequenceClassifierOutput, ) from ....modeling_utils import PreTrainedModel...

[View in documentation](modeling_graphormer.py_docs.md)

### `TorchScript`

Occurrences: 1

Context: ...h.bool)  # x.bool() is not currently supported in TorchScript             s = 1 / (1 - p)             mod.weigh...

[View in documentation](modeling_graphormer.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...): an iterable of modules to add     """      def __init__(self, p: float, modules: Optional[Iterable[nn.Mod...

[View in documentation](modeling_graphormer.py_docs.md)

### `__iter__`

Occurrences: 2

Context: ...r().__init__(modules)         self.p = p      def __iter__(self) -> Iterator[nn.Module]:         dropout_pro...

[View in documentation](modeling_graphormer.py_docs.md)

### `_forward_pre_hook`

Occurrences: 2

Context: ... size must be a multiple of block size")      def _forward_pre_hook(mod, input):         # no noise for evaluation   ...

[View in documentation](modeling_graphormer.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...mean=0.0, std=0.02)      @torch.no_grad()     def _init_weights(         self,         module: Union[            ...

[View in documentation](modeling_graphormer.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...vation_dropout_module = torch.nn.Dropout(p=config.activation_dropout, inplace=False)          # Initialize blocks     ...

[View in documentation](modeling_graphormer.py_docs.md)

### `activation_dropout_module`

Occurrences: 2

Context: ...ut(p=config.dropout, inplace=False)          self.activation_dropout_module = torch.nn.Dropout(p=config.activation_dropout, i...

[View in documentation](modeling_graphormer.py_docs.md)

### `activation_fn`

Occurrences: 6

Context: ...=False)          # Initialize blocks         self.activation_fn = ACT2FN[config.activation_fn]         self.self_...

[View in documentation](modeling_graphormer.py_docs.md)

### `apply_graphormer_init`

Occurrences: 3

Context: ...embedding_dim = config.embedding_dim         self.apply_graphormer_init = config.apply_graphormer_init         self.trace...

[View in documentation](modeling_graphormer.py_docs.md)

### `apply_sparse_mask`

Occurrences: 2

Context: ...q, k.transpose(1, 2))         attn_weights = self.apply_sparse_mask(attn_weights, tgt_len, src_len, bsz)          if ...

[View in documentation](modeling_graphormer.py_docs.md)

### `atom_encoder`

Occurrences: 2

Context: ...  self.num_atoms = config.num_atoms          self.atom_encoder = nn.Embedding(config.num_atoms + 1, config.hidde...

[View in documentation](modeling_graphormer.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...ention_dropout_module = torch.nn.Dropout(p=config.attention_dropout, inplace=False)          self.head_dim = config.e...

[View in documentation](modeling_graphormer.py_docs.md)

### `attention_dropout_module`

Occurrences: 2

Context: ...m_heads = config.num_attention_heads         self.attention_dropout_module = torch.nn.Dropout(p=config.attention_dropout, in...

[View in documentation](modeling_graphormer.py_docs.md)

### `attn_bias`

Occurrences: 15

Context: ...f,         input_nodes: torch.LongTensor,         attn_bias: torch.Tensor,         spatial_pos: torch.LongTen...

[View in documentation](modeling_graphormer.py_docs.md)

### `attn_edge_type`

Occurrences: 8

Context: ...r,         input_edges: torch.LongTensor,         attn_edge_type: torch.LongTensor,     ) -> torch.Tensor:        ...

[View in documentation](modeling_graphormer.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ... None,         need_weights: bool = True,         attn_mask: Optional[torch.Tensor] = None,         before_so...

[View in documentation](modeling_graphormer.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ... attn_weights_float.type_as(attn_weights)         attn_probs = self.attention_dropout_module(attn_weights)    ...

[View in documentation](modeling_graphormer.py_docs.md)

### `attn_weights`

Occurrences: 24

Context: ...h expected dimensions."                 )         attn_weights = torch.bmm(q, k.transpose(1, 2))         attn_we...

[View in documentation](modeling_graphormer.py_docs.md)

### `attn_weights_float`

Occurrences: 3

Context: ...tmax:             return attn_weights, v          attn_weights_float = torch.nn.functional.softmax(attn_weights, dim=-...

[View in documentation](modeling_graphormer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...models.     """      config: GraphormerConfig     base_model_prefix = "graphormer"     main_input_name_nodes = "input...

[View in documentation](modeling_graphormer.py_docs.md)

### `before_softmax`

Occurrences: 3

Context: ...attn_mask: Optional[torch.Tensor] = None,         before_softmax: bool = False,         need_head_weights: bool = ...

[View in documentation](modeling_graphormer.py_docs.md)

### `block_size`

Occurrences: 10

Context: ...g"   def quant_noise(module: nn.Module, p: float, block_size: int):     """     From:     https://github.com/f...

[View in documentation](modeling_graphormer.py_docs.md)

### `build_fc`

Occurrences: 3

Context: ...Norm(self.embedding_dim)          self.fc1 = self.build_fc(             self.embedding_dim,             conf...

[View in documentation](modeling_graphormer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ..."""PyTorch Graphormer model."""  import math from collections.abc import Iterable, Iterator from typing import Opti...

[View in documentation](modeling_graphormer.py_docs.md)

### `configuration_graphormer`

Occurrences: 1

Context: ...eTrainedModel from ....utils import logging from .configuration_graphormer import GraphormerConfig   logger = logging.get_lo...

[View in documentation](modeling_graphormer.py_docs.md)

### `data_x`

Occurrences: 3

Context: .... This is needed for multi-head attention         data_x = input_nodes         n_graph, n_node = data_x.si...

[View in documentation](modeling_graphormer.py_docs.md)

### `dropout_module`

Occurrences: 5

Context: ...re_layernorm = config.pre_layernorm          self.dropout_module = torch.nn.Dropout(p=config.dropout, inplace=Fals...

[View in documentation](modeling_graphormer.py_docs.md)

### `dropout_probs`

Occurrences: 2

Context: ...ef __iter__(self) -> Iterator[nn.Module]:         dropout_probs = torch.empty(len(self)).uniform_()         for i...

[View in documentation](modeling_graphormer.py_docs.md)

### `edge_dis_encoder`

Occurrences: 2

Context: ...f self.edge_type == "multi_hop":             self.edge_dis_encoder = nn.Embedding(                 config.num_edge_d...

[View in documentation](modeling_graphormer.py_docs.md)

### `edge_encoder`

Occurrences: 3

Context: ...l features         # + shortest path         self.edge_encoder = nn.Embedding(config.num_edges + 1, config.num_a...

[View in documentation](modeling_graphormer.py_docs.md)

### `edge_input_flat`

Occurrences: 4

Context: ...      max_dist = input_edges.size(-2)             edge_input_flat = input_edges.permute(3, 0, 1, 2, 4).reshape(max_...

[View in documentation](modeling_graphormer.py_docs.md)

### `edge_type`

Occurrences: 4

Context: ...num_attention_heads, padding_idx=0)          self.edge_type = config.edge_type         if self.edge_type == "...

[View in documentation](modeling_graphormer.py_docs.md)

### `emb_layer_norm`

Occurrences: 4

Context: ...config.encoder_normalize_before:             self.emb_layer_norm = nn.LayerNorm(self.embedding_dim)         else: ...

[View in documentation](modeling_graphormer.py_docs.md)

### `embed_scale`

Occurrences: 4

Context: ...s = GraphormerGraphAttnBias(config)          self.embed_scale = config.embed_scale          if config.q_noise >...

[View in documentation](modeling_graphormer.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...input_output_embed and hasattr(self.graph_encoder.embed_tokens, "weight"):             input_nodes = torch.nn.fu...

[View in documentation](modeling_graphormer.py_docs.md)

### `embedding_dim`

Occurrences: 43

Context: ...rConfig):         super().__init__()         self.embedding_dim = config.embedding_dim         self.kdim = config...

[View in documentation](modeling_graphormer.py_docs.md)

### `encoder_normalize_before`

Occurrences: 1

Context: ...       self.quant_noise = None          if config.encoder_normalize_before:             self.emb_layer_norm = nn.LayerNorm(s...

[View in documentation](modeling_graphormer.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...ot None else self.config.use_return_dict          encoder_outputs = self.encoder(             input_nodes,         ...

[View in documentation](modeling_graphormer.py_docs.md)

### `ffn_embedding_dim`

Occurrences: 2

Context: ...           self.embedding_dim,             config.ffn_embedding_dim,             q_noise=config.q_noise,             ...

[View in documentation](modeling_graphormer.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...th the position wise feed-forward NN         self.final_layer_norm = nn.LayerNorm(self.embedding_dim)      def build...

[View in documentation](modeling_graphormer.py_docs.md)

### `forward`

Occurrences: 10

Context: ...en = nn.Embedding(1, config.hidden_size)      def forward(         self,         input_nodes: torch.LongTen...

[View in documentation](modeling_graphormer.py_docs.md)

### `freeze_embeddings`

Occurrences: 1

Context: ...params after building the model         if config.freeze_embeddings:             raise NotImplementedError("Freezing ...

[View in documentation](modeling_graphormer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...hormer import GraphormerConfig   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "graphormer-base...

[View in documentation](modeling_graphormer.py_docs.md)

### `graph_attn_bias`

Occurrences: 16

Context: ... n_graph, n_node = input_nodes.size()[:2]         graph_attn_bias = attn_bias.clone()         graph_attn_bias = gra...

[View in documentation](modeling_graphormer.py_docs.md)

### `graph_encoder`

Occurrences: 4

Context: ...  self.max_nodes = config.max_nodes          self.graph_encoder = GraphormerGraphEncoder(config)          self.sh...

[View in documentation](modeling_graphormer.py_docs.md)

### `graph_node_feature`

Occurrences: 4

Context: ...eight.unsqueeze(0).repeat(n_graph, 1, 1)          graph_node_feature = torch.cat([graph_token_feature, node_feature], ...

[View in documentation](modeling_graphormer.py_docs.md)

### `graph_rep`

Occurrences: 4

Context: ...        inner_states.append(input_nodes)          graph_rep = input_nodes[0, :, :]          if last_state_onl...

[View in documentation](modeling_graphormer.py_docs.md)

### `graph_token`

Occurrences: 2

Context: ...g_idx=config.pad_token_id         )          self.graph_token = nn.Embedding(1, config.hidden_size)      def fo...

[View in documentation](modeling_graphormer.py_docs.md)

### `graph_token_feature`

Occurrences: 2

Context: ...out_degree_encoder(out_degree)         )          graph_token_feature = self.graph_token.weight.unsqueeze(0).repeat(n_g...

[View in documentation](modeling_graphormer.py_docs.md)

### `graph_token_virtual_distance`

Occurrences: 2

Context: ...num_attention_heads, padding_idx=0)          self.graph_token_virtual_distance = nn.Embedding(1, config.num_attention_heads)    ...

[View in documentation](modeling_graphormer.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...g.attention_dropout, inplace=False)          self.head_dim = config.embedding_dim // config.num_attention_he...

[View in documentation](modeling_graphormer.py_docs.md)

### `head_outputs`

Occurrences: 2

Context: ...tate"], encoder_outputs["hidden_states"]          head_outputs = self.classifier(outputs)         logits = head_...

[View in documentation](modeling_graphormer.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...coder = nn.Embedding(config.num_atoms + 1, config.hidden_size, padding_idx=config.pad_token_id)         self.in...

[View in documentation](modeling_graphormer.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...putWithNoAttention(last_hidden_state=input_nodes, hidden_states=inner_states)      def max_nodes(self):         "...

[View in documentation](modeling_graphormer.py_docs.md)

### `in_channels`

Occurrences: 5

Context: ...dule.kernel_size == (1, 1):             if module.in_channels % block_size != 0:                 raise Assertio...

[View in documentation](modeling_graphormer.py_docs.md)

### `in_degree`

Occurrences: 8

Context: ...f,         input_nodes: torch.LongTensor,         in_degree: torch.LongTensor,         out_degree: torch.Long...

[View in documentation](modeling_graphormer.py_docs.md)

### `in_degree_encoder`

Occurrences: 2

Context: ...ze, padding_idx=config.pad_token_id)         self.in_degree_encoder = nn.Embedding(             config.num_in_degree,...

[View in documentation](modeling_graphormer.py_docs.md)

### `in_features`

Occurrences: 3

Context: ...              weight = mod.weight                 in_features = weight.size(1)                 out_features = w...

[View in documentation](modeling_graphormer.py_docs.md)

### `init_graphormer_params`

Occurrences: 2

Context: ...   main_input_name_edges = "input_edges"      def init_graphormer_params(self, module: Union[nn.Linear, nn.Embedding, Grap...

[View in documentation](modeling_graphormer.py_docs.md)

### `initialization`

Occurrences: 4

Context: ...Loss, CrossEntropyLoss, MSELoss  from .... import initialization as init from ....activations import ACT2FN from ....

[View in documentation](modeling_graphormer.py_docs.md)

### `inner_states`

Occurrences: 10

Context: ...nput_nodes = input_nodes.transpose(0, 1)          inner_states = []         if not last_state_only:             ...

[View in documentation](modeling_graphormer.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ...f.embedding_dim)      def build_fc(         self, input_dim: int, output_dim: int, q_noise: float, qn_block_s...

[View in documentation](modeling_graphormer.py_docs.md)

### `input_edges`

Occurrences: 19

Context: ...r,         spatial_pos: torch.LongTensor,         input_edges: torch.LongTensor,         attn_edge_type: torch....

[View in documentation](modeling_graphormer.py_docs.md)

### `input_nodes`

Occurrences: 78

Context: ...den_size)      def forward(         self,         input_nodes: torch.LongTensor,         in_degree: torch.LongT...

[View in documentation](modeling_graphormer.py_docs.md)

### `is_conv`

Occurrences: 3

Context: ...ule.weight has the right sizes wrt block_size     is_conv = module.weight.ndim == 4      # 2D matrix     if...

[View in documentation](modeling_graphormer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...elf.embedding_dim, self.num_classes)         self.is_encoder_decoder = True          # Initialize weights and apply fi...

[View in documentation](modeling_graphormer.py_docs.md)

### `is_scripting`

Occurrences: 1

Context: ..._bsz, _ = key.size()             if not torch.jit.is_scripting():                 if (key_bsz != bsz) or (value ...

[View in documentation](modeling_graphormer.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...and value to be of the same size.")          self.k_proj = quant_noise(             nn.Linear(self.kdim, c...

[View in documentation](modeling_graphormer.py_docs.md)

### `kernel_size`

Occurrences: 6

Context: ...lse:         # 1x1 convolutions         if module.kernel_size == (1, 1):             if module.in_channels % bl...

[View in documentation](modeling_graphormer.py_docs.md)

### `key_bsz`

Occurrences: 2

Context: ...         if key is not None:             src_len, key_bsz, _ = key.size()             if not torch.jit.is_s...

[View in documentation](modeling_graphormer.py_docs.md)

### `key_padding_mask`

Occurrences: 11

Context: ...       attn_bias: Optional[torch.Tensor],         key_padding_mask: Optional[torch.Tensor] = None,         need_weig...

[View in documentation](modeling_graphormer.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...ne)         return BaseModelOutputWithNoAttention(last_hidden_state=input_nodes, hidden_states=inner_states)      def...

[View in documentation](modeling_graphormer.py_docs.md)

### `last_state_only`

Occurrences: 4

Context: ...: torch.LongTensor,         perturb=None,         last_state_only: bool = False,         token_embeddings: Optional...

[View in documentation](modeling_graphormer.py_docs.md)

### `layer_drop`

Occurrences: 1

Context: ...de7f678b0cd0715cbd0ae68d661b7226d/fairseq/modules/layer_drop.py     A LayerDrop implementation based on [`torc...

[View in documentation](modeling_graphormer.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...on_fn = ACT2FN[config.activation_fn]         self.layer_norm = nn.LayerNorm(config.embedding_dim)          sel...

[View in documentation](modeling_graphormer.py_docs.md)

### `lm_head_transform_weight`

Occurrences: 2

Context: ...tattr(config, "remove_head", False)          self.lm_head_transform_weight = nn.Linear(config.embedding_dim, config.embeddin...

[View in documentation](modeling_graphormer.py_docs.md)

### `lm_output_learned_bias`

Occurrences: 4

Context: ...ber of classes for classification"""         self.lm_output_learned_bias = nn.Parameter(torch.zeros(1))         self.class...

[View in documentation](modeling_graphormer.py_docs.md)

### `load_softmax`

Occurrences: 1

Context: ...ad is set to true during fine-tuning         self.load_softmax = not getattr(config, "remove_head", False)      ...

[View in documentation](modeling_graphormer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedModel from ....utils import logging from .configuration_graphormer import GraphormerC...

[View in documentation](modeling_graphormer.py_docs.md)

### `looking`

Occurrences: 1

Context: ...ntion, where the mask prevents the attention from looking forward in time                 (default: None). ...

[View in documentation](modeling_graphormer.py_docs.md)

### `loss_fct`

Occurrences: 6

Context: ...f.num_classes == 1:  # regression                 loss_fct = MSELoss()                 loss = loss_fct(logit...

[View in documentation](modeling_graphormer.py_docs.md)

### `main_input_name_edges`

Occurrences: 1

Context: ...er"     main_input_name_nodes = "input_nodes"     main_input_name_edges = "input_edges"      def init_graphormer_params(s...

[View in documentation](modeling_graphormer.py_docs.md)

### `main_input_name_nodes`

Occurrences: 1

Context: ...erConfig     base_model_prefix = "graphormer"     main_input_name_nodes = "input_nodes"     main_input_name_edges = "inpu...

[View in documentation](modeling_graphormer.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ... (1 - p)             mod.weight.data = s * weight.masked_fill(mask, 0)      module.register_forward_pre_hook(_f...

[View in documentation](modeling_graphormer.py_docs.md)

### `masked_tokens`

Occurrences: 2

Context: ...turb: Optional[torch.FloatTensor] = None,         masked_tokens: None = None,         return_dict: Optional[bool]...

[View in documentation](modeling_graphormer.py_docs.md)

### `math`

Occurrences: 4

Context: ... License. """PyTorch Graphormer model."""  import math from collections.abc import Iterable, Iterator fr...

[View in documentation](modeling_graphormer.py_docs.md)

### `max_dist`

Occurrences: 5

Context: ..._dist, :]             # [n_graph, n_node, n_node, max_dist, n_head]              input_edges = self.edge_enc...

[View in documentation](modeling_graphormer.py_docs.md)

### `max_nodes`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.max_nodes = config.max_nodes          self.graph_encoder = ...

[View in documentation](modeling_graphormer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ... init from ....activations import ACT2FN from ....modeling_outputs import (     BaseModelOutputWithNoAttention,     ...

[View in documentation](modeling_graphormer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tention,     SequenceClassifierOutput, ) from ....modeling_utils import PreTrainedModel from ....utils import logg...

[View in documentation](modeling_graphormer.py_docs.md)

### `multi_hop`

Occurrences: 2

Context: ... = config.edge_type         if self.edge_type == "multi_hop":             self.edge_dis_encoder = nn.Embeddin...

[View in documentation](modeling_graphormer.py_docs.md)

### `multi_hop_max_dist`

Occurrences: 5

Context: ...m_heads = config.num_attention_heads         self.multi_hop_max_dist = config.multi_hop_max_dist          # We do not ...

[View in documentation](modeling_graphormer.py_docs.md)

### `n_graph`

Occurrences: 13

Context: ... torch.LongTensor,     ) -> torch.Tensor:         n_graph, n_node = input_nodes.size()[:2]          node_fe...

[View in documentation](modeling_graphormer.py_docs.md)

### `n_head`

Occurrences: 6

Context: ...   1, self.num_heads, 1, 1         )  # [n_graph, n_head, n_node+1, n_node+1]          # spatial pos      ...

[View in documentation](modeling_graphormer.py_docs.md)

### `n_hidden`

Occurrences: 1

Context: ...der(input_nodes).sum(dim=-2)  # [n_graph, n_node, n_hidden]             + self.in_degree_encoder(in_degree) ...

[View in documentation](modeling_graphormer.py_docs.md)

### `n_node`

Occurrences: 18

Context: ...ngTensor,     ) -> torch.Tensor:         n_graph, n_node = input_nodes.size()[:2]          node_feature = ...

[View in documentation](modeling_graphormer.py_docs.md)

### `need_head_weights`

Occurrences: 4

Context: ...ne,         before_softmax: bool = False,         need_head_weights: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_graphormer.py_docs.md)

### `need_weights`

Occurrences: 6

Context: ...ding_mask: Optional[torch.Tensor] = None,         need_weights: bool = True,         attn_mask: Optional[torch.T...

[View in documentation](modeling_graphormer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...proj.weight.data, mean=0.0, std=0.02)      @torch.no_grad()     def _init_weights(         self,         mo...

[View in documentation](modeling_graphormer.py_docs.md)

### `node_feature`

Occurrences: 2

Context: ...n_graph, n_node = input_nodes.size()[:2]          node_feature = (  # node feature + graph token             sel...

[View in documentation](modeling_graphormer.py_docs.md)

### `num_atoms`

Occurrences: 3

Context: ...m_heads = config.num_attention_heads         self.num_atoms = config.num_atoms          self.atom_encoder = n...

[View in documentation](modeling_graphormer.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...uper().__init__()         self.num_heads = config.num_attention_heads         self.num_atoms = config.num_atoms        ...

[View in documentation](modeling_graphormer.py_docs.md)

### `num_classes`

Occurrences: 14

Context: ...dule):     def __init__(self, embedding_dim: int, num_classes: int):         super().__init__()         """num_...

[View in documentation](modeling_graphormer.py_docs.md)

### `num_edge_dis`

Occurrences: 1

Context: ...is_encoder = nn.Embedding(                 config.num_edge_dis * config.num_attention_heads * config.num_attenti...

[View in documentation](modeling_graphormer.py_docs.md)

### `num_edges`

Occurrences: 1

Context: ...h         self.edge_encoder = nn.Embedding(config.num_edges + 1, config.num_attention_heads, padding_idx=0)  ...

[View in documentation](modeling_graphormer.py_docs.md)

### `num_heads`

Occurrences: 19

Context: ...rConfig):         super().__init__()         self.num_heads = config.num_attention_heads         self.num_ato...

[View in documentation](modeling_graphormer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...erGraphEncoderLayer(config) for _ in range(config.num_hidden_layers)])          # Apply initialization of model param...

[View in documentation](modeling_graphormer.py_docs.md)

### `num_in_degree`

Occurrences: 1

Context: ...degree_encoder = nn.Embedding(             config.num_in_degree, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_graphormer.py_docs.md)

### `num_out_degree`

Occurrences: 1

Context: ...degree_encoder = nn.Embedding(             config.num_out_degree, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_graphormer.py_docs.md)

### `num_spatial`

Occurrences: 1

Context: ...   self.spatial_pos_encoder = nn.Embedding(config.num_spatial, config.num_attention_heads, padding_idx=0)      ...

[View in documentation](modeling_graphormer.py_docs.md)

### `num_trans_layers_to_freeze`

Occurrences: 1

Context: ...emented yet.")          for layer in range(config.num_trans_layers_to_freeze):             m = self.layers[layer]             ...

[View in documentation](modeling_graphormer.py_docs.md)

### `onnx_trace`

Occurrences: 1

Context: ...    config.qn_block_size,         )          self.onnx_trace = False      def reset_parameters(self):         ...

[View in documentation](modeling_graphormer.py_docs.md)

### `out_channels`

Occurrences: 3

Context: ...    in_channels = mod.in_channels                 out_channels = mod.out_channels                  # split weigh...

[View in documentation](modeling_graphormer.py_docs.md)

### `out_degree`

Occurrences: 8

Context: ...sor,         in_degree: torch.LongTensor,         out_degree: torch.LongTensor,     ) -> torch.Tensor:        ...

[View in documentation](modeling_graphormer.py_docs.md)

### `out_degree_encoder`

Occurrences: 2

Context: ...ng_idx=config.pad_token_id         )         self.out_degree_encoder = nn.Embedding(             config.num_out_degree...

[View in documentation](modeling_graphormer.py_docs.md)

### `out_features`

Occurrences: 2

Context: ...     in_features = weight.size(1)                 out_features = weight.size(0)                  # split weight ...

[View in documentation](modeling_graphormer.py_docs.md)

### `out_proj`

Occurrences: 5

Context: ...    config.qn_block_size,         )          self.out_proj = quant_noise(             nn.Linear(config.embed...

[View in documentation](modeling_graphormer.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ...      def build_fc(         self, input_dim: int, output_dim: int, q_noise: float, qn_block_size: int     ) ->...

[View in documentation](modeling_graphormer.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...atoms + 1, config.hidden_size, padding_idx=config.pad_token_id)         self.in_degree_encoder = nn.Embedding(  ...

[View in documentation](modeling_graphormer.py_docs.md)

### `padding_idx`

Occurrences: 7

Context: ...bedding(config.num_atoms + 1, config.hidden_size, padding_idx=config.pad_token_id)         self.in_degree_encod...

[View in documentation](modeling_graphormer.py_docs.md)

### `padding_mask`

Occurrences: 6

Context: ...      n_graph, n_node = data_x.size()[:2]         padding_mask = (data_x[:, :, 0]).eq(0)         padding_mask_cl...

[View in documentation](modeling_graphormer.py_docs.md)

### `padding_mask_cls`

Occurrences: 2

Context: ...   padding_mask = (data_x[:, :, 0]).eq(0)         padding_mask_cls = torch.zeros(n_graph, 1, device=padding_mask.dev...

[View in documentation](modeling_graphormer.py_docs.md)

### `post_init`

Occurrences: 2

Context: ... nn.LayerNorm(config.embedding_dim)          self.post_init()      def reset_output_layer_parameters(self):  ...

[View in documentation](modeling_graphormer.py_docs.md)

### `pre_layernorm`

Occurrences: 7

Context: ...qn_block_size = config.qn_block_size         self.pre_layernorm = config.pre_layernorm          self.dropout_modu...

[View in documentation](modeling_graphormer.py_docs.md)

### `q_noise`

Occurrences: 14

Context: ...edding_dim, bias=config.bias),             config.q_noise,             config.qn_block_size,         )     ...

[View in documentation](modeling_graphormer.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...     config.qn_block_size,         )         self.q_proj = quant_noise(             nn.Linear(config.embed...

[View in documentation](modeling_graphormer.py_docs.md)

### `qkv_same_dim`

Occurrences: 3

Context: ...s not None else config.embedding_dim         self.qkv_same_dim = self.kdim == config.embedding_dim and self.vdim...

[View in documentation](modeling_graphormer.py_docs.md)

### `qn_block_size`

Occurrences: 13

Context: ...),             config.q_noise,             config.qn_block_size,         )         self.v_proj = quant_noise(    ...

[View in documentation](modeling_graphormer.py_docs.md)

### `quant_noise`

Occurrences: 13

Context: ...m4mv1" _CONFIG_FOR_DOC = "GraphormerConfig"   def quant_noise(module: nn.Module, p: float, block_size: int):   ...

[View in documentation](modeling_graphormer.py_docs.md)

### `register_forward_pre_hook`

Occurrences: 1

Context: ...ata = s * weight.masked_fill(mask, 0)      module.register_forward_pre_hook(_forward_pre_hook)     return module   class Laye...

[View in documentation](modeling_graphormer.py_docs.md)

### `remove_head`

Occurrences: 1

Context: ...         self.load_softmax = not getattr(config, "remove_head", False)          self.lm_head_transform_weight =...

[View in documentation](modeling_graphormer.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...   mask.bernoulli_(p)                 mask = mask.repeat_interleave(block_size, -1).view(-1, in_features)            ...

[View in documentation](modeling_graphormer.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...   for p in m.parameters():                     p.requires_grad = False      def forward(         self,         i...

[View in documentation](modeling_graphormer.py_docs.md)

### `reset_output_layer_parameters`

Occurrences: 1

Context: ...embedding_dim)          self.post_init()      def reset_output_layer_parameters(self):         self.lm_output_learned_bias = nn.P...

[View in documentation](modeling_graphormer.py_docs.md)

### `reset_parameters`

Occurrences: 2

Context: ...      )          self.onnx_trace = False      def reset_parameters(self):         if self.qkv_same_dim:             ...

[View in documentation](modeling_graphormer.py_docs.md)

### `return_dict`

Occurrences: 11

Context: ...None,         masked_tokens: None = None,         return_dict: Optional[bool] = None,         **unused,     ) -...

[View in documentation](modeling_graphormer.py_docs.md)

### `self_attention`

Occurrences: 4

Context: ... self.scaling = self.head_dim**-0.5          self.self_attention = True  # config.self_attention         if not (s...

[View in documentation](modeling_graphormer.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...on_fn = ACT2FN[config.activation_fn]         self.self_attn = GraphormerMultiheadAttention(config)          #...

[View in documentation](modeling_graphormer.py_docs.md)

### `self_attn_bias`

Occurrences: 3

Context: ... self,         input_nodes: torch.Tensor,         self_attn_bias: Optional[torch.Tensor] = None,         self_attn...

[View in documentation](modeling_graphormer.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 3

Context: ...ciated with the self attention layer         self.self_attn_layer_norm = nn.LayerNorm(self.embedding_dim)          self....

[View in documentation](modeling_graphormer.py_docs.md)

### `self_attn_mask`

Occurrences: 3

Context: ...attn_bias: Optional[torch.Tensor] = None,         self_attn_mask: Optional[torch.Tensor] = None,         self_attn...

[View in documentation](modeling_graphormer.py_docs.md)

### `self_attn_padding_mask`

Occurrences: 3

Context: ...attn_mask: Optional[torch.Tensor] = None,         self_attn_padding_mask: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_graphormer.py_docs.md)

### `share_input_output_embed`

Occurrences: 3

Context: ...er = GraphormerGraphEncoder(config)          self.share_input_output_embed = config.share_input_output_embed         self.lm...

[View in documentation](modeling_graphormer.py_docs.md)

### `spatial_pos`

Occurrences: 9

Context: ...gTensor,         attn_bias: torch.Tensor,         spatial_pos: torch.LongTensor,         input_edges: torch.Lon...

[View in documentation](modeling_graphormer.py_docs.md)

### `spatial_pos_`

Occurrences: 10

Context: ...    if self.edge_type == "multi_hop":             spatial_pos_ = spatial_pos.clone()              spatial_pos_[s...

[View in documentation](modeling_graphormer.py_docs.md)

### `spatial_pos_bias`

Occurrences: 2

Context: ...ead] -> [n_graph, n_head, n_node, n_node]         spatial_pos_bias = self.spatial_pos_encoder(spatial_pos).permute(0...

[View in documentation](modeling_graphormer.py_docs.md)

### `spatial_pos_encoder`

Occurrences: 2

Context: ...s,                 1,             )          self.spatial_pos_encoder = nn.Embedding(config.num_spatial, config.num_att...

[View in documentation](modeling_graphormer.py_docs.md)

### `src_len`

Occurrences: 13

Context: ...            keys that are pads, of shape `(batch, src_len)`, where padding elements are indicated by 1s.   ...

[View in documentation](modeling_graphormer.py_docs.md)

### `tgt_len`

Occurrences: 13

Context: ...weights:             need_weights = True          tgt_len, bsz, embedding_dim = query.size()         src_le...

[View in documentation](modeling_graphormer.py_docs.md)

### `token_embeddings`

Occurrences: 3

Context: ...e,         last_state_only: bool = False,         token_embeddings: Optional[torch.Tensor] = None,         attn_mask...

[View in documentation](modeling_graphormer.py_docs.md)

### `torch`

Occurrences: 88

Context: ...erator from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWit...

[View in documentation](modeling_graphormer.py_docs.md)

### `torch.nn`

Occurrences: 9

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, Cro...

[View in documentation](modeling_graphormer.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...dim=-1)         attn_weights = attn_weights_float.type_as(attn_weights)         attn_probs = self.attention...

[View in documentation](modeling_graphormer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...om collections.abc import Iterable, Iterator from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_graphormer.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          inner_states, graph_rep = self.graph_enc...

[View in documentation](modeling_graphormer.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...     config.qn_block_size,         )         self.v_proj = quant_noise(             nn.Linear(self.vdim, c...

[View in documentation](modeling_graphormer.py_docs.md)

### `xavier_uniform_`

Occurrences: 7

Context: ...     # the scaled initialization             init.xavier_uniform_(self.k_proj.weight, gain=1 / math.sqrt(2))       ...

[View in documentation](modeling_graphormer.py_docs.md)

