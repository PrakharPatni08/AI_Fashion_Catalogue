# Python 3.10 Compatibility Configuration
# This file ensures optimal performance with Python 3.10

import sys
import warnings

# Ensure Python 3.10+
if sys.version_info < (3, 10):
    raise RuntimeError("This application requires Python 3.10 or higher")

# Suppress specific warnings for cleaner output
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=UserWarning, module="transformers")
warnings.filterwarnings("ignore", category=UserWarning, module="diffusers")

# Performance optimizations for Python 3.10
import os
os.environ["TOKENIZERS_PARALLELISM"] = "false"  # Avoid tokenizer warnings
os.environ["TRANSFORMERS_VERBOSITY"] = "error"  # Reduce transformers logs

# Memory optimization
import gc
gc.set_threshold(700, 10, 10)  # Optimized garbage collection

print("✅ Python 3.10 configuration loaded successfully")
