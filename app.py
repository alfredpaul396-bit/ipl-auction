import json
import pathlib
import re

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="IPL Auction Room", layout="wide")

# Let the game fill the page
st.markdown(
    """<style>
    .block-container {padding: 0.5rem 0.5rem 0 0.5rem; max-width: 100%;}
    header, footer, #MainMenu {visibility: hidden;}
    </style>""",
    unsafe_allow_html=True,
)

html = pathlib.Path(__file__).with_name("ipl_auction.html").read_text(encoding="utf-8")

# Invite links look like https://<your-app>.streamlit.app/?game=abcde
code = re.sub(r"[^a-z0-9]", "", str(st.query_params.get("game", "")).lower())[:5]
host = ""
try:
    host = re.sub(r"[^A-Za-z0-9.\-:]", "", st.context.headers.get("host", "") or "")
except Exception:
    pass
base_url = f"https://{host}/" if host else ""

settings = f"<script>window.IPL_BASE_URL={json.dumps(base_url)};window.IPL_JOIN_CODE={json.dumps(code)};</script>"
html = html.replace("<head>", "<head>" + settings, 1)

components.html(html, height=1600, scrolling=True)
