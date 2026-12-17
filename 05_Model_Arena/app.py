"""
05_Model_Arena/app.py
---------------------
The Model Arena as a WEB PAGE: one question, 3 answers side by side, and you vote
for the best one. Built with Streamlit, like CampusBot.

This file is the LOGIC. The look is in design.py, style.css and .streamlit/config.toml.

Before running: install the libraries and create your .env file (see README.md)

Run:  streamlit run app.py   (it opens http://localhost:8501 in your browser)
"""

import streamlit as st   # builds the web page with pure Python
from config import MODELS, MAX_QUESTION, PRIVACY, NO_KEY, get_client, ask_model
from design import FOLDER, race_track, model_head

st.set_page_config(page_title="Model Arena", page_icon=str(FOLDER / "icons" / "favicon.svg"),
                   layout="wide")
st.html(FOLDER / "style.css")  # load our colours and sizes

# Streamlit re-runs this whole script after EVERY click.
# st.session_state is the memory that survives (until you reload the page).
if "scores" not in st.session_state:
    st.session_state.scores = {model["id"]: 0 for model in MODELS}  # everybody starts at 0
    st.session_state.results = None   # the 3 answers to the last question
    st.session_state.voted = None     # the model you voted for: only one vote per question


def vote(model_id):
    """Runs when a vote button is clicked, just before the page is drawn again."""
    st.session_state.scores[model_id] += 1
    st.session_state.voted = model_id


# st.empty() keeps a place on the page, so we can redraw the track after the race
track = st.empty()
track.html(race_track(st.session_state.results))

client = get_client()
if client is None:
    st.error(NO_KEY, icon=":material/key_off:")
    st.stop()  # nothing below this line runs without a key

# 1. The question box. A form waits for the button before it sends anything.
with st.form("question_form"):
    question = st.text_area("Your question", max_chars=MAX_QUESTION).strip()
    st.caption(f":material/lock: {PRIVACY}")
    sent = st.form_submit_button("Start the race", type="primary", icon=":material/flag:")

# 2. Ask every model and keep the results in memory
if sent and not question:
    st.info("Write a question first.", icon=":material/edit:")
elif sent:
    track.html(race_track())  # runners go back to the start
    with st.spinner("The models are answering..."):
        st.session_state.results = [ask_model(client, model, question) for model in MODELS]
    st.session_state.question = question
    st.session_state.voted = None
    track.html(race_track(st.session_state.results))

# 3. Show the answers side by side, one column per model
if st.session_state.results:
    st.header("Answers")
    st.text(st.session_state.question)
    columns = st.container(key="answers").columns(len(MODELS), gap=None)
    for number, model in enumerate(MODELS):
        result = st.session_state.results[number]
        with columns[number]:
            if result["error"]:
                st.html(model_head(model, "No answer"))
                st.error(result["error"], icon=":material/error:")  # the others still work
                continue
            st.html(model_head(model, f"{result['seconds']:.2f} seconds, {result['tokens']} tokens"))
            st.write(result["answer"])
            mine = st.session_state.voted == model["id"]
            st.button("Your vote" if mine else "Best answer", key=model["id"],
                      icon=":material/check:" if mine else ":material/thumb_up:",
                      on_click=vote, args=(model["id"],), width="stretch",
                      disabled=st.session_state.voted is not None)

# 4. The scoreboard
st.header("Votes")
for column, model in zip(st.container(key="votes").columns(len(MODELS), gap=None), MODELS):
    column.html(model_head(model, votes=st.session_state.scores[model["id"]]))
