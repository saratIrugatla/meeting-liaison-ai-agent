from typing import TypedDict, Optional


class MeetingState(TypedDict):
    """
    State object that flows across LangGraph nodes
    """

    # Raw transcript (from text or STT)
    transcript: str

    # Voice configuration
    voice_mode: str
    tone: Optional[str]
    voice_sample: Optional[str]

    # Extracted data
    action_items: Optional[str]

    # Retrieval context (RAG equivalent)
    email_context: Optional[str]

    # Final generated output
    final_email: Optional[str]
