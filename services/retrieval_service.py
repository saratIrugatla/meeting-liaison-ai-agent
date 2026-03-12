import logging

logger = logging.getLogger(__name__)


class RetrievalService:
    """
    Lightweight RAG equivalent:
    Builds email style context based on voice mode
    """

    def __init__(self):
        logger.info("Initializing Retrieval Service")

        self.templates = {
            "Professional": """
            Write in a clear, structured, and concise professional tone.
            Use bullet points for action items.
            Keep it formal but balanced.
            """,

            "Friendly": """
            Write in a warm, collaborative tone.
            Use inclusive language like 'we' and 'team'.
            Keep it positive and supportive.
            """,

            "Executive": """
            Write in a crisp, high-level summary format.
            Focus on key deliverables and deadlines.
            Keep it concise and strategic.
            """,

            "Strict Managerial": """
            Write in a direct and accountability-focused tone.
            Clearly mention deadlines and responsible persons.
            Avoid unnecessary soft language.
            """
        }

    def build_context(self, voice_mode: str, tone: str = None, voice_sample: str = None) -> str:
        """
        Build style context dynamically
        """

        logger.info(f"Building context for voice_mode: {voice_mode}")

        # Manual tone selection
        if voice_mode == "Manual Tone Selection" and tone:
            logger.info("Using predefined tone template")
            return self.templates.get(tone, self.templates["Professional"])

        # Custom voice sample
        if voice_mode == "Custom Voice Sample" and voice_sample:
            logger.info("Using custom voice sample")
            return f"""
            Follow this email writing style strictly:

            {voice_sample}
            """

        # Auto detect tone (tone already detected by tone node)
        if voice_mode == "Auto Detect From Transcript" and tone:
            logger.info("Using auto-detected tone template")
            return self.templates.get(tone, self.templates["Professional"])

        # Default fallback
        logger.info("Using default professional template")
        return self.templates["Professional"]
