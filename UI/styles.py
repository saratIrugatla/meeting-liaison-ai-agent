import streamlit as st

def load_styles():
    st.markdown("""
    <style>

    /* Hide Streamlit default UI */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    [data-testid="stToolbar"] {display: none;}
    [data-testid="stDecoration"] {display: none;}

    body {
        font-family: "Segoe UI", sans-serif;
    }

    .block-container {
        padding-top: 1rem;
        padding-bottom: 0.5rem;
        max-width: 95%;
    }

    /* Header */
    .app-title {
        text-align: center;
        font-size: 28px;
        font-weight: 600;
        margin-bottom: 4px;
    }

    .app-subtitle {
        text-align: center;
        font-size: 14px;
        opacity: 0.7;
        margin-bottom: 10px;
    }

    /* Compact */
    .stRadio > div {
        gap: 5px;
    }

    div.stButton > button {
        height: 38px;
        font-weight: 600;
        border-radius: 6px;
        width: 100%;
    }

    /* Equal Tabs */
    button[data-baseweb="tab"] {
        width: 33.33% !important;
        text-align: center !important;
        font-weight: 600;
    }

    /* Email container */
    .email-box {
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 8px;
        padding: 15px;
        margin-top: 5px;
    }

    .copy-button {
        float: right;
        cursor: pointer;
        font-size: 13px;
        opacity: 0.8;
    }

    .step-status {
        font-size: 13px;
        margin-bottom: 3px;
        font-weight: 500;
    }

    </style>
    """, unsafe_allow_html=True)

