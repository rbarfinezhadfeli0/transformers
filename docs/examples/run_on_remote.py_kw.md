# Keywords: run_on_remote.py

**File**: `examples/run_on_remote.py`
**Keywords extracted**: 27

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...herwise, use default values     parser = argparse.ArgumentParser()     parser.add_argument("--user", type=str, def...

[View in documentation](run_on_remote.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_on_remote.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...or args.provider != "cheapest":             raise ValueError("Cannot specify both BYO and on-demand cluster ar...

[View in documentation](run_on_remote.py_docs.md)

### `add_argument`

Occurrences: 7

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--user", type=str, default="ubuntu")     parser....

[View in documentation](run_on_remote.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import shlex  import runhouse as rh   if __name__...

[View in documentation](run_on_remote.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...h_train_gpu(num_epochs = 3, lr = 2e-5, seed = 42, batch_size = 16     #                  stream_logs=True) ...

[View in documentation](run_on_remote.py_docs.md)

### `example_dir`

Occurrences: 2

Context: ...gs.provider, use_spot=args.use_spot         )     example_dir = args.example.rsplit("/", 1)[0]      # Set up re...

[View in documentation](run_on_remote.py_docs.md)

### `install_packages`

Occurrences: 1

Context: ...)[0]      # Set up remote environment     cluster.install_packages(["pip:./"])  # Installs transformers from local s...

[View in documentation](run_on_remote.py_docs.md)

### `instance_type`

Occurrences: 1

Context: ...ster = rh.cluster(             name="rh-cluster", instance_type=args.instance, provider=args.provider, use_spot=a...

[View in documentation](run_on_remote.py_docs.md)

### `key_path`

Occurrences: 4

Context: ...   # If user passes --user <user> --host <host> --key_path <key_path> <example> <args>, fill them in as BYO ...

[View in documentation](run_on_remote.py_docs.md)

### `launch_train_gpu`

Occurrences: 2

Context: ...m', 'scipy', 'scikit-learn', 'tensorboard']     # launch_train_gpu = rh.function(fn=train,     #                    ...

[View in documentation](run_on_remote.py_docs.md)

### `local`

Occurrences: 1

Context: ...ackages(["pip:./"])  # Installs transformers from local source     # Note transformers is copied into the...

[View in documentation](run_on_remote.py_docs.md)

### `my_script`

Occurrences: 1

Context: ...especially if there's no wrapper CLI):     # from my_script... import train     # reqs = ['pip:./', 'torch', ...

[View in documentation](run_on_remote.py_docs.md)

### `num_epochs`

Occurrences: 1

Context: ...ke we would to a function:     # launch_train_gpu(num_epochs = 3, lr = 2e-5, seed = 42, batch_size = 16     # ...

[View in documentation](run_on_remote.py_docs.md)

### `parse_known_args`

Occurrences: 1

Context: ...on/run_generation.py")     args, unknown = parser.parse_known_args()     if args.host != "localhost":         if arg...

[View in documentation](run_on_remote.py_docs.md)

### `run_generation`

Occurrences: 1

Context: ...mple", type=str, default="pytorch/text-generation/run_generation.py")     args, unknown = parser.parse_known_args(...

[View in documentation](run_on_remote.py_docs.md)

### `runhouse`

Occurrences: 2

Context: ...he License.  import argparse import shlex  import runhouse as rh   if __name__ == "__main__":     # Refer to...

[View in documentation](run_on_remote.py_docs.md)

### `shlex`

Occurrences: 2

Context: ...ations under the License.  import argparse import shlex  import runhouse as rh   if __name__ == "__main__...

[View in documentation](run_on_remote.py_docs.md)

### `ssh_creds`

Occurrences: 1

Context: ...(             name="rh-cluster", ips=[args.host], ssh_creds={"ssh_user": args.user, "ssh_private_key": args.k...

[View in documentation](run_on_remote.py_docs.md)

### `ssh_private_key`

Occurrences: 1

Context: ...s=[args.host], ssh_creds={"ssh_user": args.user, "ssh_private_key": args.key_path}         )     else:         clus...

[View in documentation](run_on_remote.py_docs.md)

### `ssh_user`

Occurrences: 1

Context: ...  name="rh-cluster", ips=[args.host], ssh_creds={"ssh_user": args.user, "ssh_private_key": args.key_path}   ...

[View in documentation](run_on_remote.py_docs.md)

### `stream_logs`

Occurrences: 1

Context: ...seed = 42, batch_size = 16     #                  stream_logs=True) ...

[View in documentation](run_on_remote.py_docs.md)

### `there`

Occurrences: 2

Context: ...ory on the remote machine, so we can install from there     cluster.run([f"pip install -r transformers/ex...

[View in documentation](run_on_remote.py_docs.md)

### `train`

Occurrences: 2

Context: ...s no wrapper CLI):     # from my_script... import train     # reqs = ['pip:./', 'torch', 'datasets', 'acc...

[View in documentation](run_on_remote.py_docs.md)

### `train_bert_glue`

Occurrences: 1

Context: ...=reqs,     #                                name='train_bert_glue')     #     # We can pass in arguments just like ...

[View in documentation](run_on_remote.py_docs.md)

### `use_spot`

Occurrences: 3

Context: ...r, default="cheapest")     parser.add_argument("--use_spot", type=bool, default=False)     parser.add_argume...

[View in documentation](run_on_remote.py_docs.md)

