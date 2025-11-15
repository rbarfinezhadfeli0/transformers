# Keywords: chat.py

**File**: `src/transformers/cli/chat.py`
**Keywords extracted**: 90

---

## Keyword Index

### `Annotated`

Occurrences: 9

Context: ...tions.abc import AsyncIterator from typing import Annotated, Optional  import click import typer import yaml ...

[View in documentation](chat.py_docs.md)

### `AsyncInferenceClient`

Occurrences: 2

Context: ...ort typer import yaml from huggingface_hub import AsyncInferenceClient, ChatCompletionStreamOutput  from transformers im...

[View in documentation](chat.py_docs.md)

### `AsyncIterator`

Occurrences: 2

Context: ...rt string import time from collections.abc import AsyncIterator from typing import Annotated, Optional  import cl...

[View in documentation](chat.py_docs.md)

### `Chat`

Occurrences: 7

Context: ...G_MINIMAL = """  **TRANSFORMERS CHAT INTERFACE**  Chat interface to try out a model. Besides chatting wi...

[View in documentation](chat.py_docs.md)

### `ChatCommand`

Occurrences: 1

Context: ...]{config}")         self._console.print()   class ChatCommand(typer.core.TyperCommand):     """Custom Click com...

[View in documentation](chat.py_docs.md)

### `ChatCompletionStreamOutput`

Occurrences: 2

Context: ...from huggingface_hub import AsyncInferenceClient, ChatCompletionStreamOutput  from transformers import GenerationConfig from t...

[View in documentation](chat.py_docs.md)

### `Console`

Occurrences: 2

Context: ...is_rich_available():     from rich.console import Console     from rich.live import Live     from rich.mark...

[View in documentation](chat.py_docs.md)

### `GenerationConfig`

Occurrences: 8

Context: ...tCompletionStreamOutput  from transformers import GenerationConfig from transformers.utils import is_rich_available ...

[View in documentation](chat.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](chat.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...ing this enables GNU readline capabilities except ImportError:     # some platforms may not support readline: h...

[View in documentation](chat.py_docs.md)

### `KeyboardInterrupt`

Occurrences: 1

Context: ... "content": model_output})                 except KeyboardInterrupt:                     break   def load_generation_...

[View in documentation](chat.py_docs.md)

### `Live`

Occurrences: 3

Context: ....console import Console     from rich.live import Live     from rich.markdown import Markdown  ALLOWED_K...

[View in documentation](chat.py_docs.md)

### `Markdown`

Occurrences: 5

Context: ...ch.live import Live     from rich.markdown import Markdown  ALLOWED_KEY_CHARS = set(string.ascii_letters + s...

[View in documentation](chat.py_docs.md)

### `MissingParameter`

Occurrences: 1

Context: ...uper().parse_args(ctx, args)         except click.MissingParameter as e:             if e.param and e.param.name == ...

[View in documentation](chat.py_docs.md)

### `RichInterface`

Occurrences: 3

Context: ...ded - **!exit**: closes the interface """   class RichInterface:     def __init__(self, model_id: str, user_id: s...

[View in documentation](chat.py_docs.md)

### `TyperCommand`

Occurrences: 1

Context: ...f._console.print()   class ChatCommand(typer.core.TyperCommand):     """Custom Click command to override missing...

[View in documentation](chat.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...g)     except json.JSONDecodeError:         raise ValueError(             "Failed to convert `generate_flags` ...

[View in documentation](chat.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... the interface """   class RichInterface:     def __init__(self, model_id: str, user_id: str):         self....

[View in documentation](chat.py_docs.md)

### `_inner_run`

Occurrences: 2

Context: ...      # Run chat session         asyncio.run(self._inner_run())      # ---------------------------------------...

[View in documentation](chat.py_docs.md)

### `ascii_letters`

Occurrences: 2

Context: ...n import Markdown  ALLOWED_KEY_CHARS = set(string.ascii_letters + string.whitespace) ALLOWED_VALUE_CHARS = set(  ...

[View in documentation](chat.py_docs.md)

### `asyncio`

Occurrences: 2

Context: ...sions and # limitations under the License. import asyncio import json import os import platform import re i...

[View in documentation](chat.py_docs.md)

### `base_url`

Occurrences: 8

Context: ...in method     def __init__(         self,         base_url: Annotated[str, typer.Argument(help="Base url to ...

[View in documentation](chat.py_docs.md)

### `chat_completion`

Occurrences: 1

Context: ...user_input})                      stream = client.chat_completion(                         chat,                   ...

[View in documentation](chat.py_docs.md)

### `chat_history`

Occurrences: 3

Context: ...urrent chat and settings to file by default to `./chat_history/{{MODEL_ID}}/chat_{{DATETIME}}.yaml` or `{{SAVE_N...

[View in documentation](chat.py_docs.md)

### `clear`

Occurrences: 11

Context: ... status of the model and generation settings - **!clear**: clears the current conversation and starts a n...

[View in documentation](chat.py_docs.md)

### `click`

Occurrences: 2

Context: ...or from typing import Annotated, Optional  import click import typer import yaml from huggingface_hub imp...

[View in documentation](chat.py_docs.md)

### `code_theme`

Occurrences: 1

Context: ...      markdown = Markdown("".join(lines).strip(), code_theme="github-dark")                  # Update the Live...

[View in documentation](chat.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...platform import re import string import time from collections.abc import AsyncIterator from typing import Annotated...

[View in documentation](chat.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...ers chat <base_url> <model_id> max_new_tokens=100 do_sample=False eos_token_id=[1,2]`. "                     ...

[View in documentation](chat.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...rl> <model_id> max_new_tokens=100 do_sample=False eos_token_id=[1,2]`. "                     "If you're a new us...

[View in documentation](chat.py_docs.md)

### `example_error`

Occurrences: 4

Context: ...name]["text"]})             else:                 example_error = (                     f"Example {example_name} ...

[View in documentation](chat.py_docs.md)

### `example_name`

Occurrences: 10

Context: ...e") and len(user_input.split()) == 2:             example_name = user_input.split()[1]             if example_na...

[View in documentation](chat.py_docs.md)

### `examples_path`

Occurrences: 3

Context: ...ave chat history.")] = "./chat_history/",         examples_path: Annotated[Optional[str], typer.Option(help="Path...

[View in documentation](chat.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...le."""     os.makedirs(os.path.dirname(filename), exist_ok=True)     with open(filename, "w") as f:         ...

[View in documentation](chat.py_docs.md)

### `extra_body`

Occurrences: 1

Context: ...     model=self.model_id,                         extra_body={                             "generation_config"...

[View in documentation](chat.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...eneration_config)         return GenerationConfig.from_pretrained(dirname, filename)     else:         return Gener...

[View in documentation](chat.py_docs.md)

### `generate_flags`

Occurrences: 13

Context: ...space). Accepts the same flags and format as the `generate_flags` CLI argument. If you're a new user, check this b...

[View in documentation](chat.py_docs.md)

### `generate_flags_as_dict`

Occurrences: 8

Context: ...we:     # 1. Add quotes around each flag name     generate_flags_as_dict = {'"' + flag.split("=")[0] + '"': flag.split("="...

[View in documentation](chat.py_docs.md)

### `generate_flags_string`

Occurrences: 17

Context: ...Join the result into a comma separated string     generate_flags_string = ", ".join([f"{k}: {v}" for k, v in generate_fla...

[View in documentation](chat.py_docs.md)

### `generation_config`

Occurrences: 10

Context: ...")] = None,         # Generation settings         generation_config: Annotated[             Optional[str],           ...

[View in documentation](chat.py_docs.md)

### `get_username`

Occurrences: 2

Context: ...        self.user = user if user is not None else get_username()          # Load examples         if examples_pa...

[View in documentation](chat.py_docs.md)

### `handle_non_exit_user_commands`

Occurrences: 1

Context: ...---------------------     # User commands     def handle_non_exit_user_commands(         self,         user_input: str,         i...

[View in documentation](chat.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ional  import click import typer import yaml from huggingface_hub import AsyncInferenceClient, ChatCompletionStream...

[View in documentation](chat.py_docs.md)

### `input`

Occurrences: 8

Context: ...{{NAME}}` from the config and uses it as the user input. Available example names: `{"`, `".join(DEFAULT_E...

[View in documentation](chat.py_docs.md)

### `is_number`

Occurrences: 2

Context: ...()}      # 2. b. strings should be quoted     def is_number(s: str) -> bool:         # handle negative number...

[View in documentation](chat.py_docs.md)

### `is_rich_available`

Occurrences: 3

Context: ...t GenerationConfig from transformers.utils import is_rich_available   try:     import readline  # noqa importing this...

[View in documentation](chat.py_docs.md)

### `json`

Occurrences: 9

Context: ...itations under the License. import asyncio import json import os import platform import re import string...

[View in documentation](chat.py_docs.md)

### `llm_tutorial`

Occurrences: 2

Context: ...g guide: https://huggingface.co/docs/transformers/llm_tutorial#common-options - **!save {{SAVE_NAME}} (optional)...

[View in documentation](chat.py_docs.md)

### `load_generation_config`

Occurrences: 2

Context: ...r          # Generation settings         config = load_generation_config(generation_config)         config.update(do_sampl...

[View in documentation](chat.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...Example: `transformers chat <base_url> <model_id> max_new_tokens=100 do_sample=False eos_token_id=[1,2]`. "       ...

[View in documentation](chat.py_docs.md)

### `model_id`

Occurrences: 20

Context: ..."""   class RichInterface:     def __init__(self, model_id: str, user_id: str):         self._console = Cons...

[View in documentation](chat.py_docs.md)

### `model_output`

Occurrences: 2

Context: ...    },                     )                      model_output = await interface.stream_output(stream)          ...

[View in documentation](chat.py_docs.md)

### `new_chat_history`

Occurrences: 4

Context: ...    if user_input == "!clear":             chat = new_chat_history(self.system_prompt)             interface.clear()...

[View in documentation](chat.py_docs.md)

### `new_generate_flags`

Occurrences: 10

Context: ...at as             # `generate_flags`)             new_generate_flags = user_input[4:].strip()             new_generate...

[View in documentation](chat.py_docs.md)

### `overrides`

Occurrences: 1

Context: ...command can no longer starts a server. This class overrides the default error message     to provide a more h...

[View in documentation](chat.py_docs.md)

### `parse_args`

Occurrences: 2

Context: ...may be used to the old behavior.     """      def parse_args(self, ctx, args):         try:             return...

[View in documentation](chat.py_docs.md)

### `parse_generate_flags`

Occurrences: 4

Context: ...6)  # some default values         config.update(**parse_generate_flags(generate_flags))         self.config = config    ...

[View in documentation](chat.py_docs.md)

### `platform`

Occurrences: 3

Context: ...ense. import asyncio import json import os import platform import re import string import time from collecti...

[View in documentation](chat.py_docs.md)

### `print_color`

Occurrences: 9

Context: ...\n{text}")         self._console.print()      def print_color(self, text: str, color: str):         """Prints t...

[View in documentation](chat.py_docs.md)

### `print_help`

Occurrences: 6

Context: ...}]{text}")         self._console.print()      def print_help(self, minimal: bool = False):         """Prints t...

[View in documentation](chat.py_docs.md)

### `print_status`

Occurrences: 3

Context: ...P_STRING))         self._console.print()      def print_status(self, config: GenerationConfig):         """Print...

[View in documentation](chat.py_docs.md)

### `print_user_message`

Occurrences: 3

Context: ...onsole."""         self._console.clear()      def print_user_message(self, text: str):         """Prints a user messag...

[View in documentation](chat.py_docs.md)

### `processed_generate_flags`

Occurrences: 2

Context: ..._flags_string.replace("=", ":")      try:         processed_generate_flags = json.loads(generate_flags_string)     except js...

[View in documentation](chat.py_docs.md)

### `pw_name`

Occurrences: 1

Context: ...   else:         return pwd.getpwuid(os.getuid()).pw_name   if __name__ == "__main__":     Chat(model_id="m...

[View in documentation](chat.py_docs.md)

### `readline`

Occurrences: 4

Context: ....utils import is_rich_available   try:     import readline  # noqa importing this enables GNU readline capab...

[View in documentation](chat.py_docs.md)

### `refresh_per_second`

Occurrences: 1

Context: ..._id}>:")         with Live(console=self._console, refresh_per_second=4) as live:             text = ""             asy...

[View in documentation](chat.py_docs.md)

### `rich.console`

Occurrences: 1

Context: ...     import pwd  if is_rich_available():     from rich.console import Console     from rich.live import Live    ...

[View in documentation](chat.py_docs.md)

### `rich.live`

Occurrences: 1

Context: ...():     from rich.console import Console     from rich.live import Live     from rich.markdown import Markdow...

[View in documentation](chat.py_docs.md)

### `rich.markdown`

Occurrences: 1

Context: ...t Console     from rich.live import Live     from rich.markdown import Markdown  ALLOWED_KEY_CHARS = set(string.a...

[View in documentation](chat.py_docs.md)

### `safe_load`

Occurrences: 1

Context: ..._path) as f:                 self.examples = yaml.safe_load(f)         else:             self.examples = DEFA...

[View in documentation](chat.py_docs.md)

### `save_chat`

Occurrences: 3

Context: ...m-%d_%H-%M-%S')}.json")             )             save_chat(filename=filename, chat=chat, settings=self.setti...

[View in documentation](chat.py_docs.md)

### `save_folder`

Occurrences: 5

Context: ...er.Option(help="System prompt.")] = None,         save_folder: Annotated[str, typer.Option(help="Folder to save...

[View in documentation](chat.py_docs.md)

### `split_input`

Occurrences: 6

Context: ...ve") and len(user_input.split()) < 2:             split_input = user_input.split()             filename = (    ...

[View in documentation](chat.py_docs.md)

### `stream_output`

Occurrences: 2

Context: ..._id         self.user_id = user_id      async def stream_output(self, stream: AsyncIterator[ChatCompletionStreamO...

[View in documentation](chat.py_docs.md)

### `string`

Occurrences: 12

Context: ...t json import os import platform import re import string import time from collections.abc import AsyncIter...

[View in documentation](chat.py_docs.md)

### `system_prompt`

Occurrences: 9

Context: ...current user's name."),         ] = None,         system_prompt: Annotated[Optional[str], typer.Option(help="Syst...

[View in documentation](chat.py_docs.md)

### `time`

Occurrences: 3

Context: ...os import platform import re import string import time from collections.abc import AsyncIterator from ty...

[View in documentation](chat.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ..._url, "model_id": model_id, "config": self.config.to_dict()}          # User settings         self.user = u...

[View in documentation](chat.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...                      "generation_config": config.to_json_string(),                             "model": self.mode...

[View in documentation](chat.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...InferenceClient, ChatCompletionStreamOutput  from transformers import GenerationConfig from transformers.utils i...

[View in documentation](chat.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...t  from transformers import GenerationConfig from transformers.utils import is_rich_available   try:     import readli...

[View in documentation](chat.py_docs.md)

### `typer`

Occurrences: 12

Context: ...g import Annotated, Optional  import click import typer import yaml from huggingface_hub import AsyncInfe...

[View in documentation](chat.py_docs.md)

### `typing`

Occurrences: 1

Context: ...me from collections.abc import AsyncIterator from typing import Annotated, Optional  import click import t...

[View in documentation](chat.py_docs.md)

### `user`

Occurrences: 21

Context: ...**: closes the interface """   # Printed when the user types `help` in the chat session HELP_STRING = f"...

[View in documentation](chat.py_docs.md)

### `user_id`

Occurrences: 6

Context: ...hInterface:     def __init__(self, model_id: str, user_id: str):         self._console = Console()         ...

[View in documentation](chat.py_docs.md)

### `user_input`

Occurrences: 29

Context: ...dle_non_exit_user_commands(         self,         user_input: str,         interface: RichInterface,         e...

[View in documentation](chat.py_docs.md)

### `valid_command`

Occurrences: 3

Context: ...config (e.g. set a new flag).         """         valid_command = True          if user_input == "!clear":       ...

[View in documentation](chat.py_docs.md)

### `x_end`

Occurrences: 1

Context: ...er an arbitrary "             "interval [x_start, x_end]."         ),     },     "helicopter": {"text": "...

[View in documentation](chat.py_docs.md)

### `x_start`

Occurrences: 1

Context: ...ically over an arbitrary "             "interval [x_start, x_end]."         ),     },     "helicopter": {"t...

[View in documentation](chat.py_docs.md)

### `yaml`

Occurrences: 4

Context: ...tated, Optional  import click import typer import yaml from huggingface_hub import AsyncInferenceClient,...

[View in documentation](chat.py_docs.md)

