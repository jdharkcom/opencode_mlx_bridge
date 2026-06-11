# opencode_mlx_bridge

A minimal setup guide for running local MLX models as Xcode 27 beta Agents through `opencode`.

## Overview

This project helps configure a local MLX language model so it can be used from Xcode 27 beta as an Agent.

The current workaround uses a custom startup script because directly running `mlx_lm.server` with some models may fail with a model-parameter mismatch.

## Prerequisites

This guide assumes you have:

- Homebrew installed
- Python available through your preferred environment
- Xcode 27 beta installed
- Apple Silicon Mac

## Install opencode

Install `opencode` with Homebrew:

```bash
brew install opencode
```

Create the opencode config directory:

```bash
mkdir -p ~/.config/opencode
```

Copy the provided configuration file:

```bash
cp opencode_mlx_bridge/opencode.json ~/.config/opencode/
```

## Install MLX

Install or upgrade the required MLX packages:

```bash
pip install --upgrade mlx mlx-lm mlx-vlm
```

## Start the MLX server

Do **not** use the direct `mlx_lm.server` command for this setup if you hit the known model-loading issue.

This may fail:

```bash
mlx_lm.server --model mlx-community/gemma-4-e4b-it-4bit
```

Around WWDC 2026, this command was observed failing with an error like:

```text
ValueError: Received 126 parameters not in model
```

Instead, start the server using the provided script:

```bash
./start_xcode_server.py \
  --model mlx-community/gemma-4-e4b-it-4bit \
  --port 8080
```

Leave this server running.

## Verify MLX

In another terminal, test the local server with `curl`:

```bash
curl http://127.0.0.1:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mlx-community/gemma-4-e4b-it-4bit",
    "messages": [
      {
        "role": "user",
        "content": "Hello! Say hello back and introduce yourself briefly."
      }
    ],
    "temperature": 0.7
  }'
```

You should receive a JSON response containing a model-generated message, similar to:

```json
{
  "id": "chatcmpl-dc22e78e-8f65-4298-8b42-665c77988efd",
  "object": "chat.completion",
  "model": "mlx-community/gemma-4-e4b-it-4bit",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Hello! It's nice to meet you.\n\nI am Gemma 4, a large language model developed by Google DeepMind. I'm here to help answer questions, generate text, and assist with whatever you need!"
      }
    }
  ]
}
```

The exact response content and token counts may differ.

## Verify opencode

With the MLX server still running, open another terminal and run:

```bash
opencode run 'hello, my name is jdhark'
```

You should see output similar to:

```text
> build · default_model

Hello jdhark. How can I assist you today?
```

At this point, `opencode` may report a broken pipe because the terminal session ends abruptly. This appears to be harmless. The `opencode` agent can still be used from Xcode 27.

## Add the Agent in Xcode

In Xcode 27 beta, add a new Agent with the following settings:

```text
Name:       opencode gemma-4-e4b-it-4bit
Executable: /opt/homebrew/bin/opencode
Arguments:  acp
```

Important: include a space before `acp` in the arguments field. Some users report that Xcode otherwise sends the command as `opencodeacp`.

## Why the Workaround Is Needed

The workaround replaces the direct server command:

```bash
mlx_lm.server --model mlx-community/gemma-4-e4b-it-4bit
```

That command may fail while loading the model:

```text
Download complete: 100%|████████████████████████████████████████████████████████| 5.25G/5.25G [05:44<00:00, 15.2MB/s]
Exception in thread Thread-1 (_generate):
Traceback (most recent call last):
  File "/Users/jehark/.pyenv/versions/3.11.10/lib/python3.11/threading.py", line 1045, in _bootstrap_inner
    self.run()
  File "/Users/jehark/.pyenv/versions/3.11.10/lib/python3.11/threading.py", line 982, in run
    self._target(*self._args, **self._kwargs)
  File "/Users/jehark/.pyenv/versions/3.11.10/lib/python3.11/site-packages/mlx_lm/server.py", line 695, in _generate
    self.model_provider.load_default()
  File "/Users/jehark/.pyenv/versions/3.11.10/lib/python3.11/site-packages/mlx_lm/server.py", line 385, in load_default
    self.load("default_model", None, "default_model")
  File "/Users/jehark/.pyenv/versions/3.11.10/lib/python3.11/site-packages/mlx_lm/server.py", line 394, in load
    self._load(*model_key)
  File "/Users/jehark/.pyenv/versions/3.11.10/lib/python3.11/site-packages/mlx_lm/server.py", line 349, in _load
    model, tokenizer = load(
                       ^^^^^
  File "/Users/jehark/.pyenv/versions/3.11.10/lib/python3.11/site-packages/mlx_lm/utils.py", line 491, in load
    model, config = load_model(model_path, lazy, model_config=model_config)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/jehark/.pyenv/versions/3.11.10/lib/python3.11/site-packages/mlx_lm/utils.py", line 415, in load_model
    model.load_weights(list(weights.items()), strict=strict)
  File "/Users/jehark/.pyenv/versions/3.11.10/lib/python3.11/site-packages/mlx/nn/layers/base.py", line 185, in load_weights
    raise ValueError(
ValueError: Received 126 parameters not in model:
```

Using `start_xcode_server.py` avoids this issue for the Xcode Agent workflow.
