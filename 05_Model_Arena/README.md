# 🏟️ 05 · Model Arena

Ask **one question** to **three AI models**, compare the answers, the speed and the tokens, then vote for the best one.

<p align="center"><img src="../assets/model_arena_race.png" alt="The Model Arena page: an orange banner, then a race track showing the response time of 3 AI models" width="90%"></p>

In [CampusBot](../04_CampusBot) the AI runs on your computer. Here it runs on [Groq](https://groq.com)'s computers, and your program talks to it through an **API**.

| | 04 CampusBot (local AI) | 05 Model Arena (cloud AI) |
|---|---|---|
| Where the AI runs | Your computer | Groq's computers |
| Internet | Only to download the model | Always |
| Secret key | No | Yes |
| Your questions | Stay on your computer | Are sent to a company in the USA |
| Model size | Small (3 billion parameters) | Bigger (20 to 120 billion) |

> 🔒 **Never type personal data** (names, addresses, phone numbers, passwords). Your questions leave your computer.

## Files

| File | Level | What you learn |
|---|:-:|---|
| [`1_hello_groq.py`](1_hello_groq.py) | ⭐ | Your first API call, with a secret key kept safe |
| [`2_compare_models.py`](2_compare_models.py) | ⭐⭐ | The same question to 3 models, with time and tokens |
| [`app.py`](app.py) | ⭐⭐⭐ | The full arena as a web page, with votes |
| [`config.py`](config.py) | | The models and settings shared by `2_compare_models.py` and `app.py` |
| [`design.py`](design.py), [`style.css`](style.css), [`icons/`](icons) | | The look of the web page: race track, colours and SVG icons |

## 1. Get a free key

1. Create an account on [console.groq.com](https://console.groq.com).
2. Open [API Keys](https://console.groq.com/keys) and click **Create API Key**.
3. Copy the key. You will paste it in the `.env` file in step 2.

A key is like a password: never put it in your code, a screenshot or GitHub. If someone sees it, delete it on the same page and create a new one.

## 2. Install

Start from the `AI-Python-Projects` folder.

**macOS**

```bash
cd 05_Model_Arena
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
open -e .env
```

**Windows (PowerShell)**

```powershell
cd 05_Model_Arena
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
notepad .env
```

Paste your key right after `GROQ_API_KEY=`, without spaces, and save the file. Git ignores `.env`, so the key stays on your computer.

## 3. Run

```bash
python 1_hello_groq.py
python 2_compare_models.py
streamlit run app.py
```

To quit: `q` + Enter in `2_compare_models.py`, `Ctrl+C` in the terminal for the web page.

<p align="center"><img src="../assets/model_arena_answers.png" alt="The 3 answers side by side with time and tokens, the vote buttons and the votes" width="90%"></p>

The votes are kept in memory only. They go back to 0 when you reload the page.

On the race track, the fastest model reaches the finish line. A model that took twice as long stops half way. Colours and fonts are in `style.css` and `.streamlit/config.toml` (restart the app after changing the second one).

## 🛠 Troubleshooting

| Message | Solution |
|---|---|
| `No Groq key found` | The file must be named exactly `.env`, be inside `05_Model_Arena`, and contain your key. |
| `Groq refused the key` or `AuthenticationError` | Copy the key again, or create a new one. |
| `Limit reached` or `RateLimitError` | The free plan limits requests and tokens per minute and per day. Wait a minute. If it continues, see [your limits](https://console.groq.com/settings/limits). |
| `This model does not exist any more` | Groq changes its models from time to time (Qwen is a *preview* model, so it can disappear quickly). Pick another one in the [model list](https://console.groq.com/docs/models) and change `config.py`. |
| `Could not reach Groq` or `APIConnectionError` | Check your internet. Some school networks block AI websites. |
| PowerShell refuses `Activate.ps1` | Run `Set-ExecutionPolicy -Scope Process RemoteSigned`, then try again. |

## 🚀 Challenges

1. ⭐ **New personality:** add a `system` message in `config.py` so that every model answers like a pirate. (Look at how CampusBot does it.)
2. ⭐⭐ **Fastest model:** at the end of `2_compare_models.py`, print the name of the model that answered first.
3. ⭐⭐ **Blind test:** in `app.py`, show "Model A, B, C" and reveal the real names only after the vote. Do the votes change?
4. ⭐⭐⭐ **Local vs cloud:** add CampusBot's Llama 3.2 (Ollama) as a 4th player. Is it slower? Is it worse?
