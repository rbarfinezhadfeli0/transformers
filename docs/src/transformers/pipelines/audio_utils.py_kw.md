# Keywords: audio_utils.py

**File**: `src/transformers/pipelines/audio_utils.py`
**Keywords extracted**: 37

---

## Keyword Index

### `FileNotFoundError`

Occurrences: 3

Context: ...= ffmpeg_process.communicate(bpayload)     except FileNotFoundError as error:         raise ValueError("ffmpeg was no...

[View in documentation](audio_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. import datetime import...

[View in documentation](audio_utils.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ... except FileNotFoundError as error:         raise ValueError("ffmpeg was not found but is required to load aud...

[View in documentation](audio_utils.py_docs.md)

### `_ffmpeg_stream`

Occurrences: 2

Context: ... chunk_length_s)) * size_of_sample     iterator = _ffmpeg_stream(ffmpeg_command, chunk_len)     for item in iterat...

[View in documentation](audio_utils.py_docs.md)

### `_get_microphone_name`

Occurrences: 2

Context: ...= "dshow"         input_ = ffmpeg_input_device or _get_microphone_name()      ffmpeg_additional_args = [] if ffmpeg_addi...

[View in documentation](audio_utils.py_docs.md)

### `audio_time`

Occurrences: 3

Context: ..._rate * stride_length_s[1])) * size_of_sample     audio_time = datetime.datetime.now()     delta = datetime.ti...

[View in documentation](audio_utils.py_docs.md)

### `chunk_bytes_iter`

Occurrences: 2

Context: ...tetime.timedelta(seconds=chunk_s)     for item in chunk_bytes_iter(microphone, chunk_len, stride=(stride_left, strid...

[View in documentation](audio_utils.py_docs.md)

### `chunk_len`

Occurrences: 15

Context: ...fmpeg_command.extend(ffmpeg_additional_args)      chunk_len = int(round(sampling_rate * chunk_length_s)) * si...

[View in documentation](audio_utils.py_docs.md)

### `chunk_length_s`

Occurrences: 11

Context: ...ef ffmpeg_microphone(     sampling_rate: int,     chunk_length_s: float,     format_for_conversion: str = "f32le",...

[View in documentation](audio_utils.py_docs.md)

### `chunk_s`

Occurrences: 4

Context: ...   """     if stream_chunk_s is not None:         chunk_s = stream_chunk_s     else:         chunk_s = chun...

[View in documentation](audio_utils.py_docs.md)

### `datetime`

Occurrences: 6

Context: ...The HuggingFace Team. All rights reserved. import datetime import platform import subprocess  import numpy a...

[View in documentation](audio_utils.py_docs.md)

### `error`

Occurrences: 4

Context: ...unicate(bpayload)     except FileNotFoundError as error:         raise ValueError("ffmpeg was not found b...

[View in documentation](audio_utils.py_docs.md)

### `ffmpeg_additional_args`

Occurrences: 11

Context: ...,     ffmpeg_input_device: str | None = None,     ffmpeg_additional_args: list[str] | None = None, ):     """     Helper f...

[View in documentation](audio_utils.py_docs.md)

### `ffmpeg_command`

Occurrences: 7

Context: ... ac = "1"     format_for_conversion = "f32le"     ffmpeg_command = [         "ffmpeg",         "-i",         "pipe...

[View in documentation](audio_utils.py_docs.md)

### `ffmpeg_devices`

Occurrences: 2

Context: ...true", "-f", "dshow", "-i", ""]      try:         ffmpeg_devices = subprocess.run(command, text=True, stderr=subpr...

[View in documentation](audio_utils.py_docs.md)

### `ffmpeg_input_device`

Occurrences: 11

Context: ...at,     format_for_conversion: str = "f32le",     ffmpeg_input_device: str | None = None,     ffmpeg_additional_args: l...

[View in documentation](audio_utils.py_docs.md)

### `ffmpeg_microphone`

Occurrences: 2

Context: ...the audio file."         )     return audio   def ffmpeg_microphone(     sampling_rate: int,     chunk_length_s: floa...

[View in documentation](audio_utils.py_docs.md)

### `ffmpeg_microphone_live`

Occurrences: 1

Context: ...   for item in iterator:         yield item   def ffmpeg_microphone_live(     sampling_rate: int,     chunk_length_s: floa...

[View in documentation](audio_utils.py_docs.md)

### `ffmpeg_process`

Occurrences: 4

Context: ...stdin=subprocess.PIPE, stdout=subprocess.PIPE) as ffmpeg_process:             output_stream = ffmpeg_process.commu...

[View in documentation](audio_utils.py_docs.md)

### `ffmpeg_read`

Occurrences: 1

Context: ...tform import subprocess  import numpy as np   def ffmpeg_read(bpayload: bytes, sampling_rate: int) -> np.ndarra...

[View in documentation](audio_utils.py_docs.md)

### `filename`

Occurrences: 2

Context: ...ot found but is required to load audio files from filename") from error     out_bytes = output_stream[0]    ...

[View in documentation](audio_utils.py_docs.md)

### `format_for_conversion`

Occurrences: 15

Context: ... """     ar = f"{sampling_rate}"     ac = "1"     format_for_conversion = "f32le"     ffmpeg_command = [         "ffmpeg"...

[View in documentation](audio_utils.py_docs.md)

### `hide_banner`

Occurrences: 2

Context: ...   "-f",         format_for_conversion,         "-hide_banner",         "-loglevel",         "quiet",         "...

[View in documentation](audio_utils.py_docs.md)

### `list_devices`

Occurrences: 1

Context: ...e in Windows .     """     command = ["ffmpeg", "-list_devices", "true", "-f", "dshow", "-i", ""]      try:     ...

[View in documentation](audio_utils.py_docs.md)

### `microphone_lines`

Occurrences: 3

Context: ...stderr=subprocess.PIPE, encoding="utf-8")         microphone_lines = [line for line in ffmpeg_devices.stderr.splitli...

[View in documentation](audio_utils.py_docs.md)

### `microphone_name`

Occurrences: 3

Context: ...n line]          if microphone_lines:             microphone_name = microphone_lines[0].split('"')[1]             p...

[View in documentation](audio_utils.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...atetime import platform import subprocess  import numpy as np   def ffmpeg_read(bpayload: bytes, sampling...

[View in documentation](audio_utils.py_docs.md)

### `out_bytes`

Occurrences: 2

Context: ...o load audio files from filename") from error     out_bytes = output_stream[0]     audio = np.frombuffer(out_...

[View in documentation](audio_utils.py_docs.md)

### `output_stream`

Occurrences: 2

Context: ...t=subprocess.PIPE) as ffmpeg_process:             output_stream = ffmpeg_process.communicate(bpayload)     except...

[View in documentation](audio_utils.py_docs.md)

### `platform`

Occurrences: 2

Context: ...Team. All rights reserved. import datetime import platform import subprocess  import numpy as np   def ffmpe...

[View in documentation](audio_utils.py_docs.md)

### `sampling_rate`

Occurrences: 20

Context: ...rt numpy as np   def ffmpeg_read(bpayload: bytes, sampling_rate: int) -> np.ndarray:     """     Helper function ...

[View in documentation](audio_utils.py_docs.md)

### `size_of_sample`

Occurrences: 11

Context: ...    `int(round(sampling_rate * chunk_length_s)) * size_of_sample`.     """     ar = f"{sampling_rate}"     ac = "1...

[View in documentation](audio_utils.py_docs.md)

### `stream_chunk_s`

Occurrences: 5

Context: ...ampling_rate: int,     chunk_length_s: float,     stream_chunk_s: int | None = None,     stride_length_s: tuple[fl...

[View in documentation](audio_utils.py_docs.md)

### `stride_left`

Occurrences: 8

Context: ...ength_s = [stride_length_s, stride_length_s]      stride_left = int(round(sampling_rate * stride_length_s[0])) ...

[View in documentation](audio_utils.py_docs.md)

### `stride_length_s`

Occurrences: 11

Context: ...float,     stream_chunk_s: int | None = None,     stride_length_s: tuple[float, float] | float | None = None,     f...

[View in documentation](audio_utils.py_docs.md)

### `stride_right`

Occurrences: 7

Context: ..._rate * stride_length_s[0])) * size_of_sample     stride_right = int(round(sampling_rate * stride_length_s[1])) ...

[View in documentation](audio_utils.py_docs.md)

### `subprocess`

Occurrences: 8

Context: ... reserved. import datetime import platform import subprocess  import numpy as np   def ffmpeg_read(bpayload: b...

[View in documentation](audio_utils.py_docs.md)

