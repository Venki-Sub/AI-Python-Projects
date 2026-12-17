"""
05_Model_Arena/design.py
------------------------
The drawings of the web page: small functions that return HTML for app.py.
The colours and sizes are in style.css, the shapes are SVG files in the icons folder.

SVG = an image written as text ("draw a circle here"), so it stays sharp at any size.

Do not run this file: app.py imports it.
"""

import base64               # base64: put an image inside a web page
from pathlib import Path    # Path: find the files next to this script
from config import MODELS   # the models, with the icon of each one

FOLDER = Path(__file__).parent


def icon(model):
    """Return the SVG drawing of a model as an <img> tag.
    Streamlit removes <svg> tags for safety, so we put the file inside the image address,
    written in base64 (= any file turned into plain letters and numbers)."""
    data = base64.b64encode((FOLDER / "icons" / model["icon"]).read_bytes()).decode()
    return f'<img src="data:image/svg+xml;base64,{data}" width="40" height="40" alt="">'


def race_track(results=None):
    """The orange banner and the track. Without results, the 3 runners wait at the start."""
    times = [r["seconds"] for r in results or [] if not r["error"]]
    lanes = ""
    for number, model in enumerate(MODELS):
        distance, text, size = 0, "Ready", "small"
        if results and results[number]["error"]:
            text = "Did not finish"
        elif results:
            # The fastest model gets 1 (finish line). Twice as slow gets 0.5 (half way).
            seconds = results[number]["seconds"]
            distance, text, size = min(times) / seconds, f"{seconds:.2f} s", ""
        lanes += f"""
        <div class="lane">
          <span class="lane-name">{model["name"]}</span>
          <div class="road"><span class="runner" style="--distance:{distance:.3f}">{icon(model)}</span></div>
          <span class="lane-result {size}">{text}</span>
        </div>"""
    note = ('<p class="track-note">This is where each model was when the fastest one finished.</p>'
            if times else "")
    return f"""
    <div class="banner"><div class="banner-text">
      <h1 class="banner-title">Model<br>Arena</h1>
      <p class="banner-intro">Ask one question. Three AI models race to answer it, and you choose the best answer.</p>
    </div></div>
    <div>{lanes}</div>{note}"""


def model_head(model, facts="", votes=None):
    """The icon and name of a model, with a line of facts or a number of votes."""
    facts = f'<div class="model-facts">{facts}</div>' if facts else ""
    votes = f'<span class="votes">{votes}</span>' if votes is not None else ""
    return f"""<div class="model-head">{icon(model)}
      <div><div class="model-name">{model["name"]}</div>{facts}</div>{votes}</div>"""
