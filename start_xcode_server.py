#!/usr/bin/env python

# Example usage:
# ./start_xcode_server.py --model mlx-community/gemma-4-e4b-it-4bit --port 8080

import sys
from mlx_lm import server, utils

# Save a reference to the real load_model function
original_load_model = utils.load_model

# Wrap load_model to force strict=False regardless of what the caller requests
def lazy_load_patch(model_path, lazy=False, model_config=None, strict=False):
    # Hardcode strict to False to bypass the Gemma 4 weight validation error
    return original_load_model(model_path, lazy=lazy, model_config=model_config, strict=False)

# Overwrite it globally in the utils module
utils.load_model = lazy_load_patch

if __name__ == "__main__":
    server.main()