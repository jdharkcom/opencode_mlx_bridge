# opencode_mlx_bridge

## Intro

The purpose of this project is to provide a minimal setup guide for getting local AI models to run in Xcode 27 beta as Agents.

## Install opencode

brew install opencode

mkdir .config/opencode

cp opencode_mlx_bridge/opencode.json .config/opencode

## Install mlx

pip install --upgrade mlx mlx-lm mlx-vlm

### Don't run mlx 

Meaning don't do this, or maybe you can try in case it's been patched:
mlx_lm.server --model mlx-community/gemma-4-e4b-it-4bit, which fails around the time of WWDC 26.

### If there is an error (e.g. ValueError: Received 126 parameters not in model), then run start_xcode_server

./start_xcode_server.py --model mlx-community/gemma-4-e4b-it-4bit --port 8080


## Verify mlx:

curl http://127.0.0.1:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mlx-community/gemma-4-e4b-it-4bit",
    "messages": [
      {"role": "user", "content": "Hello! Say hello back and introduce yourself briefly."}
    ],
    "temperature": 0.7
  }'

You should get a reply like:

{"id": "chatcmpl-dc22e78e-8f65-4298-8b42-665c77988efd", "system_fingerprint": "0.31.3-0.31.2-macOS-26.5.1-arm64-arm-64bit-applegpu_g15s", "object": "chat.completion", "model": "mlx-community/gemma-4-e4b-it-4bit", "created": 1781197922, "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": "Hello! It's nice to meet you.\n\nI am Gemma 4, a large language model developed by Google DeepMind. I'm here to help answer questions, generate text, and assist with whatever you need!", "reasoning": "\nThinking Process:\n\n1.  **Analyze the Request:** The user said \"Hello! Say hello back and introduce yourself briefly.\"\n2.  **Determine the Greeting:** I need to greet the user back (hello/hello there).\n3.  **Determine the Introduction (Self-ID):** I must introduce myself, adhering to my core identity constraints.\n    *   Name: Gemma 4.\n    *   Developer: Developed by Google DeepMind (or simply, I am a large language model).\n    *   Nature: Open weights LLM.\n4.  **Draft the Response (Internal Monologue Check):**\n    *   *Greeting:* Hello!\n    *   *Introduction:* I am Gemma 4, a large language model developed by Google DeepMind.\n    *   *Refinement (Making it friendly and brief):* Combine these into a smooth, welcoming paragraph.\n5.  **Final Output Generation.** (This leads to the provided response.)"}}], "usage": {"prompt_tokens": 26, "completion_tokens": 256, "total_tokens": 282, "prompt_tokens_details": {"cached_tokens": 25}}}%  


## Vefify opencode:

Leave mlx running, then go open another terminal window to try opencode:

opencode run 'hello, my name is jdhark'

> build · default_model

Hello jdhark. How can I assist you today?


At this point it's likely to report a broken pipe since the terminal opencode session run abruptly ends.  It's a non-issue and the opecode agent can be used in XCode 27

Add an agent in Xcode:

Name: opencode  gemma-4-e4b-it-4bit

Executable: /opt/homebrew/bin/opencode

Arguments: acp

Note: Include a space before the acp, some users report it sends the commands as opencodeacp otherwise.


## Why the workaround is needed
This replaces the direct call to:
mlx_lm.server --model mlx-community/gemma-4-e4b-it-4bit, which fails around the time of WWDC 26.

Download complete: 100%|████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 5.25G/5.25G [05:44<00:00, 15.2MB/s]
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
