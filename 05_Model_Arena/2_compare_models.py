"""
05_Model_Arena/2_compare_models.py
----------------------------------
Ask the SAME question to 3 AI models and compare their answers, speed and tokens.

A token is a small piece of text (about 4 letters in English). AI companies count
tokens to set their prices and limits, so fewer tokens = cheaper.

Before running: install the libraries and create your .env file (see README.md)

Run:  python 2_compare_models.py   (type q + Enter to quit)
"""

import sys                                    # sys: stop the program with a message
from config import (MODELS, MAX_QUESTION, PRIVACY, NO_KEY,   # our settings...
                    get_client, ask_model)                   # ...and our 2 functions

client = get_client()
if client is None:
    sys.exit(NO_KEY)

print("Note:", PRIVACY)

while True:
    question = input("\nYour question (q to quit): ").strip()
    if question.lower() in ("q", "quit", "exit"):
        break
    if not question:
        continue  # nothing typed: ask again
    if len(question) > MAX_QUESTION:
        print(f"Too long: {len(question)} characters, the maximum is {MAX_QUESTION}.")
        continue

    # One model after the other, so they do not slow each other down
    for model in MODELS:
        print(f"\n=== {model['name']} ===")
        result = ask_model(client, model, question)
        if result["error"]:
            print("Oops:", result["error"])
        else:
            print(result["answer"])
            print(f"--- {result['seconds']:.2f} seconds | {result['tokens']} tokens")
