import logging
import re

from services.llm_service import LLMService
from services.retrieval_service import RetrievalService
from graph.state import MeetingState


logger = logging.getLogger(__name__)

llm_service = LLMService()
retrieval_service = RetrievalService()


# -----------------------------------------
# 1️⃣ Tone Detection Node
# -----------------------------------------
def tone_node(state: MeetingState) -> MeetingState:

    logger.info("Entering Tone Node")

    if state["voice_mode"] == "Auto Detect From Transcript":

        prompt = f"""
        Analyze the tone of the following meeting transcript.

        Choose one:
        - Professional
        - Friendly
        - Executive
        - Strict Managerial

        Transcript:
        {state["transcript"]}
        """

        detected_tone = llm_service.generate(prompt)

        # Basic cleanup
        detected_tone = detected_tone.strip()

        logger.info(f"Detected Tone: {detected_tone}")

        state["tone"] = detected_tone

    else:
        logger.info("Tone detection skipped (manual or custom mode)")

    return state


# -----------------------------------------
# 2️⃣ Action Extraction Node
# -----------------------------------------
def action_node(state: MeetingState) -> MeetingState:

    logger.info("Entering Action Extraction Node")

    prompt = f"""
    Extract clear action items from the meeting transcript.

    Format:
    - Person
    - Task
    - Deadline (if mentioned)

    Transcript:
    {state["transcript"]}
    """

    action_items = llm_service.generate(prompt)

    state["action_items"] = action_items.strip()

    logger.info("Action items extracted")

    return state


# -----------------------------------------
# 3️⃣ Retrieval Node (Mini RAG Equivalent)
# -----------------------------------------
def retrieval_node(state: MeetingState) -> MeetingState:

    logger.info("Entering Retrieval Node")

    context = retrieval_service.build_context(
        voice_mode=state["voice_mode"],
        tone=state.get("tone"),
        voice_sample=state.get("voice_sample")
    )

    state["email_context"] = context

    logger.info("Email context built")

    return state


# -----------------------------------------
# 4️⃣ Email Draft Node
# -----------------------------------------
def email_node(state: MeetingState) -> MeetingState:

    logger.info("Entering Email Draft Node")

    prompt = f"""
    {state["email_context"]}

    Based on the following action items, draft a professional follow-up email.

    Action Items:
    {state["action_items"]}

    Keep it structured and clear.
    
    IMPORTANT:
    - Use plain text only.
    - Do NOT use markdown.
    - Do NOT use *, **, or bold formatting.
    - Use hyphen (-) for bullet points if required.
    """

    final_email = llm_service.generate(prompt)

    # Clean markdown if any remains
    final_email = re.sub(r"\*\*(.*?)\*\*", r"\1", final_email)
    final_email = re.sub(r"\* ", "- ", final_email)

    state["final_email"] = final_email.strip()

    logger.info("Final email generated")

    return state
