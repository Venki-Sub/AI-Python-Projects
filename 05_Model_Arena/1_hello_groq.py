"""
05_Model_Arena/1_hello_groq.py
------------------------------
Your first API call: send ONE question to an AI model on the internet, get ONE answer.

CampusBot (project 04) runs the AI on YOUR computer. Here the AI runs on Groq's
computers, and we talk to it through an API (= a door that programs can knock on).
To open the door you need a secret key, kept in the .env file, never in the code.

Before running:
    1. pip install -r requirements.txt
    2. Copy .env.example to .env and paste your Groq key in it (see README.md)

Run:  python 1_hello_groq.py
"""

import os                       # os: read the secret key from the environment
import sys                      # sys: stop the program with a message
from pathlib import Path        # Path: find the .env file next to this script
import groq                     # groq: the official Groq library
from dotenv import load_dotenv  # dotenv: loads the .env file

QUESTION = "Explain what an API is in two short sentences."  # change me!

# 1. Load the secret key (we never print it!)
load_dotenv(Path(__file__).with_name(".env"))
if not os.getenv("GROQ_API_KEY", "").strip():
    sys.exit("No Groq key found. Copy .env.example to .env and paste your key after GROQ_API_KEY=")

# 2. Create the client: it finds GROQ_API_KEY by itself
client = groq.Groq()

# 3. Send the question. The message format is the same as in CampusBot!
try:
    reply = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": QUESTION}],
        max_completion_tokens=1024,   # maximum length of the answer
        reasoning_effort="low",       # think only a little before answering = faster
    )
except groq.APIError as error:        # wrong key, no internet, limit reached...
    sys.exit(f"Groq could not answer ({type(error).__name__}). See Troubleshooting in README.md")

# 4. Show the answer
print("Question:", QUESTION)
print("Answer  :", reply.choices[0].message.content or "(empty answer, try again)")
