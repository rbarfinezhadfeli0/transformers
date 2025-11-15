# Keywords: continuous_batching.py

**File**: `examples/pytorch/continuous_batching.py`
**Keywords extracted**: 102

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...__main__":     # Parse args     parser = argparse.ArgumentParser()     parser.add_argument("--num-blocks", "-n", t...

[View in documentation](continuous_batching.py_docs.md)

### `AutoModelForCausalLM`

Occurrences: 4

Context: ...e from tqdm import tqdm  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.generation impor...

[View in documentation](continuous_batching.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...m  from transformers import AutoModelForCausalLM, AutoTokenizer from transformers.generation import GenerationCon...

[View in documentation](continuous_batching.py_docs.md)

### `BatchSpanProcessor`

Occurrences: 2

Context: ...       from opentelemetry.sdk.trace.export import BatchSpanProcessor          resource = Resource.create({"service.nam...

[View in documentation](continuous_batching.py_docs.md)

### `GenerationConfig`

Occurrences: 4

Context: ...AutoTokenizer from transformers.generation import GenerationConfig from transformers.generation.continuous_batching....

[View in documentation](continuous_batching.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team # # Licensed under the Apache License, ...

[View in documentation](continuous_batching.py_docs.md)

### `MeterProvider`

Occurrences: 2

Context: ...ter         from opentelemetry.sdk.metrics import MeterProvider         from opentelemetry.sdk.metrics.export imp...

[View in documentation](continuous_batching.py_docs.md)

### `OTLPMetricExporter`

Occurrences: 2

Context: ...y.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter         from opentelemetry.exporter.otlp.proto.ht...

[View in documentation](continuous_batching.py_docs.md)

### `OTLPSpanExporter`

Occurrences: 2

Context: ...ry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter         from opentelemetry.sdk.metrics import Met...

[View in documentation](continuous_batching.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...ort json import os import time from typing import Optional  import datasets import torch from torch.profiler...

[View in documentation](continuous_batching.py_docs.md)

### `PeriodicExportingMetricReader`

Occurrences: 2

Context: ...     from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader         from opentelemetry.sdk.resources import R...

[View in documentation](continuous_batching.py_docs.md)

### `ProfilerActivity`

Occurrences: 3

Context: ... datasets import torch from torch.profiler import ProfilerActivity, profile from tqdm import tqdm  from transformers...

[View in documentation](continuous_batching.py_docs.md)

### `Resource`

Occurrences: 2

Context: ...r         from opentelemetry.sdk.resources import Resource         from opentelemetry.sdk.trace import Trace...

[View in documentation](continuous_batching.py_docs.md)

### `TracerProvider`

Occurrences: 2

Context: ...ource         from opentelemetry.sdk.trace import TracerProvider         from opentelemetry.sdk.trace.export impor...

[View in documentation](continuous_batching.py_docs.md)

### `add_argument`

Occurrences: 13

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--num-blocks", "-n", type=int, default=None)    ...

[View in documentation](continuous_batching.py_docs.md)

### `add_span_processor`

Occurrences: 1

Context: ...ovider(resource=resource)         tracer_provider.add_span_processor(BatchSpanProcessor(trace_exporter))         trace...

[View in documentation](continuous_batching.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import contextlib import json import os import ti...

[View in documentation](continuous_batching.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... = torch.tensor([input_ids]).to("cuda")         # attention_mask = torch.ones_like(input_ids)         outputs = mo...

[View in documentation](continuous_batching.py_docs.md)

### `attn_impl`

Occurrences: 4

Context: ...SPECIAL_TOKENS = False   def generate_simple(     attn_impl: str, simple_batch_inputs: list[int], generation_...

[View in documentation](continuous_batching.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...M.from_pretrained(MODEL_ID, dtype=torch.bfloat16, attn_implementation=attn_impl)     model = model.cuda().eval()     if...

[View in documentation](continuous_batching.py_docs.md)

### `batch_generate`

Occurrences: 3

Context: ...    print(f"Error setting up metrics: {e}")   def batch_generate(     model: AutoModelForCausalLM,     simple_batc...

[View in documentation](continuous_batching.py_docs.md)

### `batch_outputs`

Occurrences: 6

Context: ...ple ---")     start_time_simple = time.time()     batch_outputs = model.generate_batch(         inputs=simple_bat...

[View in documentation](continuous_batching.py_docs.md)

### `cb_outputs`

Occurrences: 2

Context: ...uest].generated_tokens[1:])             data[-1]["cb_outputs"] = output_text         except Exception as e:   ...

[View in documentation](continuous_batching.py_docs.md)

### `contextlib`

Occurrences: 2

Context: ...tations under the License. import argparse import contextlib import json import os import time from typing imp...

[View in documentation](continuous_batching.py_docs.md)

### `continuous_batching`

Occurrences: 3

Context: ...ort GenerationConfig from transformers.generation.continuous_batching.requests import logger   # MODEL_ID = "Qwen/Qwen3...

[View in documentation](continuous_batching.py_docs.md)

### `cuda_graph`

Occurrences: 2

Context: ...sion)     # Parse cuda graph argument     if args.cuda_graph is not None:         use_cuda_graph = {          ...

[View in documentation](continuous_batching.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...s import time from typing import Optional  import datasets import torch from torch.profiler import ProfilerA...

[View in documentation](continuous_batching.py_docs.md)

### `decoded_output`

Occurrences: 2

Context: ...tokens = outputs[0][input_ids.shape[1] :]         decoded_output = tokenizer.decode(generated_tokens, skip_special...

[View in documentation](continuous_batching.py_docs.md)

### `decoded_outputs`

Occurrences: 3

Context: ...model.config.sliding_window = SLIDING_WINDOW      decoded_outputs = {}     for input_ids in tqdm(simple_batch_input...

[View in documentation](continuous_batching.py_docs.md)

### `displayed_samples`

Occurrences: 7

Context: ...nerationConfig,     tokenizer: AutoTokenizer,     displayed_samples: int = 0,  # -1: no display, 0: display stats, >0...

[View in documentation](continuous_batching.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...     pad_token_id=tokenizer.pad_token_id,         do_sample=not args.compare,         temperature=0.8,       ...

[View in documentation](continuous_batching.py_docs.md)

### `end_time_simple`

Occurrences: 2

Context: ...   generation_config=generation_config,     )     end_time_simple = time.time()     if displayed_samples >= 0:     ...

[View in documentation](continuous_batching.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...2,         use_cuda_graph=use_cuda_graph,         eos_token_id=tokenizer.pad_token_id if FORCE_MAX_LENGTH else t...

[View in documentation](continuous_batching.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...tput_file is None:         os.makedirs("runs/cb", exist_ok=True)         attn = args.attn.replace("|", "_")....

[View in documentation](continuous_batching.py_docs.md)

### `expected_output`

Occurrences: 3

Context: ...     if expected_outputs is not None:             expected_output = expected_outputs.pop(key)             matches =...

[View in documentation](continuous_batching.py_docs.md)

### `expected_outputs`

Occurrences: 6

Context: ...utputs     output_file: Optional[str] = None,     expected_outputs: Optional[list[str]] = None, ) -> tuple[float, fl...

[View in documentation](continuous_batching.py_docs.md)

### `export_chrome_trace`

Occurrences: 1

Context: ...".json") else args.profile + ".json"         prof.export_chrome_trace(filename)  # Example usage: # python examples/pyt...

[View in documentation](continuous_batching.py_docs.md)

### `export_interval_millis`

Occurrences: 1

Context: ...XPORTER_OTLP_METRICS_ENDPOINT env var             export_interval_millis=1000,         )         meter_provider = MeterPro...

[View in documentation](continuous_batching.py_docs.md)

### `flash_paged`

Occurrences: 1

Context: ...# TODO: this does not work on AMD docker         "flash_paged": "flash_attention_2",  # TODO: this does not wor...

[View in documentation](continuous_batching.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...   }[attn_impl]      model = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype=torch.bfloat16, attn_implementati...

[View in documentation](continuous_batching.py_docs.md)

### `gen_time`

Occurrences: 7

Context: ...!")      # Compute stats and maybe print them     gen_time = end_time_simple - start_time_simple     tok_per...

[View in documentation](continuous_batching.py_docs.md)

### `generate_batch`

Occurrences: 1

Context: ...me_simple = time.time()     batch_outputs = model.generate_batch(         inputs=simple_batch_inputs,         gene...

[View in documentation](continuous_batching.py_docs.md)

### `generate_simple`

Occurrences: 2

Context: ...window features SKIP_SPECIAL_TOKENS = False   def generate_simple(     attn_impl: str, simple_batch_inputs: list[in...

[View in documentation](continuous_batching.py_docs.md)

### `generated_tokens`

Occurrences: 4

Context: ...eration_config, use_model_defaults=False)         generated_tokens = outputs[0][input_ids.shape[1] :]         decode...

[View in documentation](continuous_batching.py_docs.md)

### `generation_config`

Occurrences: 12

Context: ...  attn_impl: str, simple_batch_inputs: list[int], generation_config: GenerationConfig ) -> dict[str, str]:     attn_i...

[View in documentation](continuous_batching.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ... SLIDING_WINDOW      decoded_outputs = {}     for input_ids in tqdm(simple_batch_inputs, desc="Generating out...

[View in documentation](continuous_batching.py_docs.md)

### `input_text`

Occurrences: 4

Context: ...r i, request in enumerate(batch_outputs):         input_text = tokenizer.decode(batch_outputs[request].prompt_...

[View in documentation](continuous_batching.py_docs.md)

### `json`

Occurrences: 6

Context: ...License. import argparse import contextlib import json import os import time from typing import Optional...

[View in documentation](continuous_batching.py_docs.md)

### `load_dataset`

Occurrences: 1

Context: ..._ID, padding_side="left")      dataset = datasets.load_dataset("openai/gsm8k", "socratic", split="test")     dat...

[View in documentation](continuous_batching.py_docs.md)

### `log_level`

Occurrences: 1

Context: ...s()      # Set log level     logger.setLevel(args.log_level.upper())      # If turned on, we setup metrics   ...

[View in documentation](continuous_batching.py_docs.md)

### `logger`

Occurrences: 2

Context: ...rs.generation.continuous_batching.requests import logger   # MODEL_ID = "Qwen/Qwen3-4B-Instruct-2507" SLID...

[View in documentation](continuous_batching.py_docs.md)

### `matmul_precision`

Occurrences: 3

Context: ...   # Set matmul precision if not none     if args.matmul_precision != "none":         torch.set_float32_matmul_preci...

[View in documentation](continuous_batching.py_docs.md)

### `max_batch_tokens`

Occurrences: 5

Context: ...m_blocks": generation_config.num_blocks,         "max_batch_tokens": generation_config.max_batch_tokens,         "ge...

[View in documentation](continuous_batching.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...    generation_config = GenerationConfig(         max_new_tokens=512,         use_cuda_graph=use_cuda_graph,      ...

[View in documentation](continuous_batching.py_docs.md)

### `meter_provider`

Occurrences: 2

Context: ...   export_interval_millis=1000,         )         meter_provider = MeterProvider(resource=resource, metric_readers...

[View in documentation](continuous_batching.py_docs.md)

### `metric_exporter`

Occurrences: 1

Context: ...      from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter         from openteleme...

[View in documentation](continuous_batching.py_docs.md)

### `metric_readers`

Occurrences: 1

Context: ...meter_provider = MeterProvider(resource=resource, metric_readers=[metrics_exporter])         metrics.set_meter_pro...

[View in documentation](continuous_batching.py_docs.md)

### `metrics`

Occurrences: 9

Context: ...ics():     try:         from opentelemetry import metrics, trace         from opentelemetry.exporter.otlp.p...

[View in documentation](continuous_batching.py_docs.md)

### `metrics_exporter`

Occurrences: 2

Context: ....create({"service.name": "transformers"})         metrics_exporter = PeriodicExportingMetricReader(             OTLP...

[View in documentation](continuous_batching.py_docs.md)

### `num_blocks`

Occurrences: 5

Context: .... {tok_per_sec:.2f}tok/s")     stats = {         "num_blocks": generation_config.num_blocks,         "max_batc...

[View in documentation](continuous_batching.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...ids]).to("cuda")         # attention_mask = torch.ones_like(input_ids)         outputs = model.generate(input...

[View in documentation](continuous_batching.py_docs.md)

### `opentelemetry`

Occurrences: 8

Context: ...puts   def setup_metrics():     try:         from opentelemetry import metrics, trace         from opentelemetry....

[View in documentation](continuous_batching.py_docs.md)

### `opentelemetry.exporter.otlp.proto.http.metric_exporter`

Occurrences: 1

Context: ... opentelemetry import metrics, trace         from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter         from openteleme...

[View in documentation](continuous_batching.py_docs.md)

### `opentelemetry.exporter.otlp.proto.http.trace_exporter`

Occurrences: 1

Context: ...c_exporter import OTLPMetricExporter         from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter         from opentelemetr...

[View in documentation](continuous_batching.py_docs.md)

### `opentelemetry.sdk.metrics`

Occurrences: 2

Context: ...ace_exporter import OTLPSpanExporter         from opentelemetry.sdk.metrics import MeterProvider         from opentelemetry.s...

[View in documentation](continuous_batching.py_docs.md)

### `opentelemetry.sdk.metrics.export`

Occurrences: 1

Context: ...try.sdk.metrics import MeterProvider         from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader         from...

[View in documentation](continuous_batching.py_docs.md)

### `opentelemetry.sdk.resources`

Occurrences: 1

Context: ...import PeriodicExportingMetricReader         from opentelemetry.sdk.resources import Resource         from opentelemetry.sdk.tr...

[View in documentation](continuous_batching.py_docs.md)

### `opentelemetry.sdk.trace`

Occurrences: 2

Context: ...emetry.sdk.resources import Resource         from opentelemetry.sdk.trace import TracerProvider         from opentelemetry....

[View in documentation](continuous_batching.py_docs.md)

### `opentelemetry.sdk.trace.export`

Occurrences: 1

Context: ...etry.sdk.trace import TracerProvider         from opentelemetry.sdk.trace.export import BatchSpanProcessor          resource = Res...

[View in documentation](continuous_batching.py_docs.md)

### `output_file`

Occurrences: 7

Context: ...ay stats, >0: display inputs and some outputs     output_file: Optional[str] = None,     expected_outputs: Opti...

[View in documentation](continuous_batching.py_docs.md)

### `output_text`

Occurrences: 5

Context: ...Try to decode the output         try:             output_text = tokenizer.decode(                 batch_outputs...

[View in documentation](continuous_batching.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ph=use_cuda_graph,         eos_token_id=tokenizer.pad_token_id if FORCE_MAX_LENGTH else tokenizer.eos_token_id, ...

[View in documentation](continuous_batching.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...kenizer = AutoTokenizer.from_pretrained(MODEL_ID, padding_side="left")      dataset = datasets.load_dataset("ope...

[View in documentation](continuous_batching.py_docs.md)

### `paged_attention`

Occurrences: 1

Context: ...sdpa": "sdpa",         "eager": "eager",         "paged_attention": "eager",  # TODO: this does not work on AMD doc...

[View in documentation](continuous_batching.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ofile", type=str, default=None)     args = parser.parse_args()      # Set log level     logger.setLevel(args.l...

[View in documentation](continuous_batching.py_docs.md)

### `prompt_ids`

Occurrences: 2

Context: ...ut_text = tokenizer.decode(batch_outputs[request].prompt_ids, skip_special_tokens=SKIP_SPECIAL_TOKENS)        ...

[View in documentation](continuous_batching.py_docs.md)

### `record_shapes`

Occurrences: 1

Context: ...es=[ProfilerActivity.CPU, ProfilerActivity.CUDA], record_shapes=True)     else:         cm = contextlib.nullconte...

[View in documentation](continuous_batching.py_docs.md)

### `sdpa_paged`

Occurrences: 2

Context: ...on examples/pytorch/continuous_batching.py --attn sdpa_paged -mp none --samples 3 --compare # python examples/...

[View in documentation](continuous_batching.py_docs.md)

### `set_meter_provider`

Occurrences: 1

Context: ...etric_readers=[metrics_exporter])         metrics.set_meter_provider(meter_provider)         trace_exporter = OTLPSpan...

[View in documentation](continuous_batching.py_docs.md)

### `set_tracer_provider`

Occurrences: 1

Context: ...BatchSpanProcessor(trace_exporter))         trace.set_tracer_provider(tracer_provider)     except Exception as e:      ...

[View in documentation](continuous_batching.py_docs.md)

### `setup_metrics`

Occurrences: 2

Context: ...= decoded_output     return decoded_outputs   def setup_metrics():     try:         from opentelemetry import met...

[View in documentation](continuous_batching.py_docs.md)

### `simple_batch_inputs`

Occurrences: 8

Context: ... False   def generate_simple(     attn_impl: str, simple_batch_inputs: list[int], generation_config: GenerationConfig )...

[View in documentation](continuous_batching.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...coded_output = tokenizer.decode(generated_tokens, skip_special_tokens=SKIP_SPECIAL_TOKENS)         decoded_outputs[key]...

[View in documentation](continuous_batching.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ...model.cuda().eval()     if getattr(model.config, "sliding_window", None) is not None:         model.config.sliding...

[View in documentation](continuous_batching.py_docs.md)

### `start_time_simple`

Occurrences: 2

Context: ...rint("--- Running CB Generation Example ---")     start_time_simple = time.time()     batch_outputs = model.generate_...

[View in documentation](continuous_batching.py_docs.md)

### `store_true`

Occurrences: 3

Context: ...one)     parser.add_argument("--compile", action="store_true", help="Compile the model using torch.compile")  ...

[View in documentation](continuous_batching.py_docs.md)

### `time`

Occurrences: 5

Context: ...se import contextlib import json import os import time from typing import Optional  import datasets impo...

[View in documentation](continuous_batching.py_docs.md)

### `tok_per_sec`

Occurrences: 6

Context: ...en_time = end_time_simple - start_time_simple     tok_per_sec = token_count / gen_time     if displayed_samples...

[View in documentation](continuous_batching.py_docs.md)

### `token_count`

Occurrences: 6

Context: ...ith batch generation.")      # Decode outputs     token_count = 0     data = []     for i, request in enumerate...

[View in documentation](continuous_batching.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...ot args.compare,         temperature=0.8,         top_p=0.9,         num_blocks=args.num_blocks,         ...

[View in documentation](continuous_batching.py_docs.md)

### `torch`

Occurrences: 9

Context: ...om typing import Optional  import datasets import torch from torch.profiler import ProfilerActivity, prof...

[View in documentation](continuous_batching.py_docs.md)

### `torch.profiler`

Occurrences: 1

Context: ...mport Optional  import datasets import torch from torch.profiler import ProfilerActivity, profile from tqdm import...

[View in documentation](continuous_batching.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...ch.profiler import ProfilerActivity, profile from tqdm import tqdm  from transformers import AutoModelFo...

[View in documentation](continuous_batching.py_docs.md)

### `trace_exporter`

Occurrences: 3

Context: ...      from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter         from opentelemetr...

[View in documentation](continuous_batching.py_docs.md)

### `tracer_provider`

Occurrences: 3

Context: ...TEL_EXPORTER_OTLP_TRACES_ENDPOINT env var         tracer_provider = TracerProvider(resource=resource)         trace...

[View in documentation](continuous_batching.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ilerActivity, profile from tqdm import tqdm  from transformers import AutoModelForCausalLM, AutoTokenizer from t...

[View in documentation](continuous_batching.py_docs.md)

### `transformers.generation`

Occurrences: 2

Context: ...s import AutoModelForCausalLM, AutoTokenizer from transformers.generation import GenerationConfig from transformers.generat...

[View in documentation](continuous_batching.py_docs.md)

### `transformers.generation.continuous_batching.requests`

Occurrences: 1

Context: ...nsformers.generation import GenerationConfig from transformers.generation.continuous_batching.requests import logger   # MODEL_ID = "Qwen/Qwen3-4B-Instr...

[View in documentation](continuous_batching.py_docs.md)

### `typing`

Occurrences: 1

Context: ...contextlib import json import os import time from typing import Optional  import datasets import torch fro...

[View in documentation](continuous_batching.py_docs.md)

### `use_cuda_graph`

Occurrences: 4

Context: ...ument     if args.cuda_graph is not None:         use_cuda_graph = {             "none": None,             "yes": ...

[View in documentation](continuous_batching.py_docs.md)

### `use_model_defaults`

Occurrences: 1

Context: ...e(input_ids, generation_config=generation_config, use_model_defaults=False)         generated_tokens = outputs[0][inpu...

[View in documentation](continuous_batching.py_docs.md)

### `without_cb`

Occurrences: 1

Context: ...or a better distance metric             data[-1]["without_cb"] = expected_output             data[-1]["matches...

[View in documentation](continuous_batching.py_docs.md)

