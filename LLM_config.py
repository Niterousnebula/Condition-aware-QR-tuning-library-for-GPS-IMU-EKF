r"""Configuration for the LLM builder (LLM.py). The budget is qrlib.config's (BUILD_ROUNDS, BUILD_K).

The model runs in a llama-server on this machine (OpenAI-compatible); main.py starts and stops
it (main.LLAMA_SERVER); for python -m qrlib on its own, start it first with
  llama-server.exe -m D:\Modelfile\Qwen_Qwen3.5-9B-Q4_K_M.gguf --alias qwen35-9b -c 16384 --port 8070 -np 8 --cache-ram 0
Qwen3.5-9B Q4 fits the 8 GB GPU (~13 s per round). gemma4-v2 Q8 (12.7 GB) does not fit, runs partly on the CPU
and takes ~3 min per round (--llm-url http://127.0.0.1:8080/v1/chat/completions --llm-model gemma-q8, server
started without -ngl).
"""
URL = "http://127.0.0.1:8070/v1/chat/completions"
MODEL = "qwen35-9b"
TIMEOUT_S = 1800              # per call; no speed limit, a busy GPU only makes the run slower
RETRIES = 2                  # then the call counts as an empty reply instead of stopping the run
THINKING = False             # hidden "thinking" off (Qwen3.5 thinks for 3,000+ tokens); the reply still reasons
TEMPERATURE = 0.8
TOP_P = 0.95
MAX_NEW_TOKENS = 900         # a few sentences of reasoning + K settings; generation stops after the JSON
HISTORY = 12                 # best settings shown back to the model
# The proposer (LLM.py Proposer):
TEMP_END = 0.3               # explore, then refine: temperature falls from TEMPERATURE to this over the rounds
# trust region in the later rounds (after TR_START of them), around the best:
TR_START, TR_RADIUS0 = 0.5, 0.5          # half-width 0.5 decades at first,
TR_SHRINK, TR_MIN = 0.5, 0.05            # halved every round down to 0.05;
TR_LOCAL_SHARE = 0.5         # half of those rounds' proposals are local Gaussian steps (sd = half-width / 2)
WIDE_START = 0.5             # share of round 1 spread over the whole box by a Latin hypercube (BO's opening),
                             # so the model also sees settings far from THETA0 before it proposes; the rest it proposes
COAST_SHOW = 3               # coasting drift (slow loop) of the best 3 candidates shown in the prompt each round
