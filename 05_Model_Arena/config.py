"""
05_Model_Arena/config.py
------------------------
The settings and the 2 functions shared by 2_compare_models.py and app.py.
Writing them once means: change a model here, and both programs change.

Do not run this file: the other scripts import it.
"""

import os                       # os: read the secret key from the environment
import time                     # time: measure how long each model takes
from pathlib import Path        # Path: find the .env file next to this script
import groq                     # groq: the official Groq library
from dotenv import load_dotenv  # dotenv: loads the .env file

# The 3 models in the arena. Full list: https://console.groq.com/docs/models
# These models can "think" before they answer. Thinking uses time and tokens, so we keep
# it small. The allowed values depend on the model: gpt-oss cannot turn it off completely.
# The icon is a drawing in the icons folder, used by the web page.
MODELS = [
    {"id": "openai/gpt-oss-20b", "name": "GPT-OSS 20B", "icon": "circle.svg", "reasoning": "low"},
    {"id": "openai/gpt-oss-120b", "name": "GPT-OSS 120B", "icon": "diamond.svg", "reasoning": "low"},
    {"id": "qwen/qwen3.8-27b", "name": "Qwen 3.8 27B", "icon": "steps.svg", "reasoning": "none"},
]

MAX_QUESTION = 500   # longest question, in characters
MAX_TOKENS = 1024    # longest answer, in tokens (1 token = about 4 letters in English)
TIMEOUT = 30         # stop waiting for a model after 30 seconds

PRIVACY = ("Do not type personal data (names, addresses, passwords...): "
           "your question is sent to Groq, a company in the USA.")
NO_KEY = ("No Groq key found. Copy .env.example to .env and paste your key "
          "after GROQ_API_KEY= (see README.md).")


def get_client():
    """Load the secret key and return a Groq client, or None if there is no key."""
    load_dotenv(Path(__file__).with_name(".env"))
    if not os.getenv("GROQ_API_KEY", "").strip():
        return None
    # max_retries=0: no hidden second try, so the time we measure is honest
    return groq.Groq(timeout=TIMEOUT, max_retries=0)


def ask_model(client, model, question):
    """Ask one model. Always returns a dictionary, even if the model fails,
    so one broken model never stops the others."""
    result = {"answer": None, "error": None, "seconds": 0.0, "tokens": 0}
    start = time.perf_counter()  # start the stopwatch
    try:
        reply = client.chat.completions.create(
            model=model["id"],
            messages=[{"role": "user", "content": question}],
            max_completion_tokens=MAX_TOKENS,
            reasoning_effort=model["reasoning"],
        )
        result["answer"] = (reply.choices[0].message.content or "").strip()
        if reply.usage:          # tokens = question + thinking + answer
            result["tokens"] = reply.usage.total_tokens
        if not result["answer"]:
            result["error"] = "This model sent an empty answer. Try again or change the question."
    # From the most precise error to the most general one
    except groq.RateLimitError:          # code 429
        result["error"] = "Limit reached for this model. Wait a minute and try again."
    except groq.AuthenticationError:     # code 401
        result["error"] = "Groq refused the key. Check GROQ_API_KEY in your .env file."
    except groq.NotFoundError:           # code 404
        result["error"] = "This model does not exist any more. Choose another one in config.py."
    except groq.APIConnectionError:      # no internet, or too slow
        result["error"] = "Could not reach Groq in time. Check your internet connection."
    except groq.APIError:                # everything else
        result["error"] = "This model has a problem right now. Try again later."
    result["seconds"] = time.perf_counter() - start  # stop the stopwatch
    return result
