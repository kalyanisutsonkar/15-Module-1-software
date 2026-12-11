import os

import streamlit as st

from components.helpers import render_html
from components.styles import load_all_styles, load_theme_css
from config import LOGO_PATH
from views.evolving import render as render_module1


st.set_page_config(
    page_title="CRISP Module 1 — Human Health Risk Assessment",
    page_icon=LOGO_PATH if LOGO_PATH and os.path.exists(LOGO_PATH) else "🌱",
    layout="wide",
    initial_sidebar_state="collapsed",
)

load_all_styles()
st.session_state.dark_mode = False
load_theme_css(False)

# Open the Module 1 engine immediately. This standalone app has no navbar,
# sign-in flow, welcome popup, or disclaimer gate.
st.session_state.software_launched = True
st.session_state.terms_accepted = True
st.session_state.active_crisp_module = "Module 1"
render_module1()

render_html("""
<div style="width:100%;display:flex;justify-content:flex-end;padding:12px 14px 6px;margin-top:10px;color:#6B7280;text-align:right;line-height:1.35;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;">
  <div><div style="font-size:.82rem;">CRISP Module 1 | Release: Beta</div><div style="font-size:.41rem;">CSIR-NEERI, Nagpur | NIT Calicut</div></div>
</div>
""")
