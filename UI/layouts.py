import streamlit as st

def render_header():
    st.markdown(
        """
        <h1 style='text-align: center;'>🤖 Autonomous Meeting Liaison Agent</h1>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <p style='text-align: center; font-size:18px; color:#555;'>
        This AI agent extracts action items from meeting transcripts 
        and generates personalized follow-up emails.
        </p>
        """,
        unsafe_allow_html=True
    )

    st.divider()



def create_input_voice_layout():
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📂 Meeting Input")
        input_type = st.radio(
            "Select Input Type",
            [
                "-- Select Input Type --",
                "Text Transcript (.txt)",
                "Audio File (.mp3 / .wav)"
            ]
        )

        uploaded_file = None

        if input_type == "Text Transcript (.txt)":
            uploaded_file = st.file_uploader(
                "Upload Transcript File",
                type=["txt"]
            )

        elif input_type == "Audio File (.mp3 / .wav)":
            uploaded_file = st.file_uploader(
                "Upload Audio File",
                type=["mp3", "wav"]
            )

    with col2:
        st.subheader("🎤 Voice Personalization")

        voice_mode = st.radio(
            "Select Voice Mode",
            [
                "-- Select Voice Mode --",
                "Manual Tone Selection",
                "Custom Voice Sample",
                "Auto Detect From Transcript"
            ]
        )

        tone = None
        voice_sample = None
        auto_detect = False

        if voice_mode == "Manual Tone Selection":
            tone = st.selectbox(
                "Select Tone",
                ["Professional", "Friendly", "Strict Managerial", "Executive"]
            )

        elif voice_mode == "Custom Voice Sample":
            voice_sample = st.text_area(
                "Paste your email writing style sample",
                height=120
            )

        elif voice_mode == "Auto Detect From Transcript":
            auto_detect = True
            st.info("System will detect tone automatically.")

    return input_type, uploaded_file, voice_mode, tone, voice_sample, auto_detect
