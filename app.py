import streamlit as st
import time
import logging
import os
from UI.styles import load_styles
from graph.graph_builder import build_graph
from services.stt_service import STTService


# ======================================================
# LOGGER CONFIGURATION (Console + File)
# ======================================================

# Create logs folder if not exists
os.makedirs("logs", exist_ok=True)

# Get ROOT logger
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Prevent duplicate logs (important for Streamlit reload)
if not logger.handlers:

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(filename)s:%(lineno)d | %(message)s"
    )

    # Console Handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # File Handler → logs/app.log
    file_handler = logging.FileHandler("logs/app.log", mode="a")
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

logger.info("Streamlit Application Initialized")


# ---------------- CONFIG ----------------
st.set_page_config(layout="wide")
load_styles()
graph_app = build_graph()
logger.info("Graph workflow initialized")


# ---------------- SESSION STATE ----------------

# Session State Initialization
#
# Maintains:
# - Final result
# - Transcript
# - Processing status


if "result" not in st.session_state:
    st.session_state.result = None

if "transcript" not in st.session_state:
    st.session_state.transcript = None

if "processed" not in st.session_state:
    st.session_state.processed = False


# ---------------- SAFE CSS (NO GLOBAL OVERRIDE) ----------------
st.markdown("""
<style>
.block-container {
    padding-top: 1rem;
}

h1 {
    font-size: 26px !important;
}

/* Scroll only inside right panel */
.right-panel {
    max-height: 75vh;
    overflow-y: auto;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------
st.markdown(
    """
    <h1 style='text-align:center;'>Autonomous Meeting Liaison Agent</h1>
    <p style='text-align:center; color:gray; font-size:14px;'>
        Enterprise AI Agent for Automated Meeting Follow-Ups
    </p>
    <hr>
    """,
    unsafe_allow_html=True
)


# ---------------- LAYOUT ----------------
left, right = st.columns([4,6], gap="large")


# ======================================================
# LEFT PANEL
# ======================================================
with left:

    st.subheader("Input")

    input_type = st.radio(
        "Select Input Type",
        ["Text Transcript (.txt)", "Audio File (.mp3 / .wav)"],
        horizontal=True
    )

    if input_type == "Text Transcript (.txt)":
        uploaded_file = st.file_uploader("Upload Transcript", type=["txt"])
    else:
        uploaded_file = st.file_uploader("Upload Audio File", type=["mp3", "wav"])

    st.subheader("Voice Mode")

    voice_mode = st.radio(
        "",
        ["Manual Tone Selection", "Custom Voice Sample", "Auto Detect From Transcript"]
    )

    tone = None
    voice_sample = None

    if voice_mode == "Manual Tone Selection":
        tone = st.selectbox(
            "Tone",
            ["Professional", "Executive", "Friendly", "Strict Managerial"]
        )

    elif voice_mode == "Custom Voice Sample":
        voice_sample = st.text_area("Provide Email Style Sample", height=80)

    generate = st.button("Generate Email", use_container_width=True)

    # ======================================================
    # GENERATE EMAIL PROCESS
    # ======================================================
    if generate and uploaded_file:

        logger.info("Generate Email button clicked")
        logger.info(f"Input type selected: {input_type}")
        logger.info(f"Voice mode selected: {voice_mode}")

        # -------- GET TRANSCRIPT --------
        if input_type == "Text Transcript (.txt)":
            transcript = uploaded_file.read().decode("utf-8")
            logger.info("Transcript file uploaded successfully")
        else:
            logger.info("Audio file uploaded. Starting transcription...")
            stt = STTService()
            transcript = stt.transcribe(uploaded_file.getvalue())
            logger.info("Transcription completed successfully")

        progress = st.progress(0)

        initial_state = {
            "transcript": transcript,
            "voice_mode": voice_mode,
            "tone": tone,
            "voice_sample": voice_sample,
            "action_items": None,
            "email_context": None,
            "final_email": None
        }

        logger.debug(f"Initial state keys: {list(initial_state.keys())}")

        progress.progress(50)
        time.sleep(0.3)

        logger.info("Invoking LangGraph workflow...")
        result = graph_app.invoke(initial_state)
        logger.info("Workflow execution completed successfully")

        progress.progress(100)
        time.sleep(0.3)
        progress.empty()

        st.session_state.result = result
        st.session_state.transcript = transcript
        st.session_state.processed = True

        logger.info("Session state updated with workflow results")


# ======================================================
# RIGHT PANEL
# ======================================================
with right:

    st.markdown("<div class='right-panel'>", unsafe_allow_html=True)

    tab_email, tab_transcript, tab_actions = st.tabs(
        ["Final Email", "Transcript", "Action Items"]
    )

    if st.session_state.processed:

        logger.info("Rendering output tabs")

        result = st.session_state.result
        transcript = st.session_state.transcript
        clean_email = result["final_email"].replace("[ONLINE RESPONSE]", "")

        logger.debug("Final email prepared for display")

        # ================= FINAL EMAIL TAB =================
        with tab_email:

            # """
            # Displays generated email.
            # Includes:
            # - Native copy button (Streamlit st.code)
            # - Download button
            # """

            plain_email = clean_email.replace("**", "").replace("*", "")

            st.code(clean_email, language=None, height=500)

            # ---------------- DOWNLOAD BUTTON ----------------
            st.download_button(
                label="Download Email (.txt)",
                data=plain_email,
                file_name="meeting_followup_email.txt",
                mime="text/plain",
                use_container_width=True
            )

            logger.info("Download button rendered for final email")

        # ================= TRANSCRIPT TAB =================
        with tab_transcript:
            logger.debug("Displaying transcript tab")
            st.text_area("", transcript, height=500)

        # ================= ACTION TAB =================
        with tab_actions:
            logger.debug("Displaying action items tab")
            st.text_area("", result["action_items"], height=500)

    else:
        with tab_email:
            st.info("Generate email to see output.")

    st.markdown("</div>", unsafe_allow_html=True)