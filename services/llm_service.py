import logging
import os
from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.messages import HumanMessage
from transformers import pipeline


# ======================================================
# LOAD ENV VARIABLES
# ======================================================
"""
Loads environment variables from .env file.
HF_TOKEN should be stored securely inside .env.
"""
load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")


# ======================================================
# LOGGER CONFIGURATION
# ======================================================
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


# ======================================================
# MODEL CONFIGURATION
# ======================================================
ONLINE_MODEL = "meta-llama/Meta-Llama-3-8B-Instruct"
OFFLINE_MODEL = "google/flan-t5-base"


# ======================================================
# LLM SERVICE CLASS
# ======================================================
class LLMService:
    """
    Hybrid LLM Service

    Execution Priority:
    1️⃣ Online HuggingFace Endpoint
    2️⃣ Offline Transformers Pipeline

    Ensures:
    - High availability
    - Automatic fallback
    - No single point of failure
    """

    def __init__(self):
        """
        Initialize online and offline models.
        """

        self.online_llm = None
        self.offline_llm = None

        logger.info("===== INITIALIZING LLM SERVICE =====")

        # --------------------------------------------------
        # ONLINE MODEL SETUP
        # --------------------------------------------------
        try:
            if HF_TOKEN:
                logger.info("HF_TOKEN detected. Initializing ONLINE model")

                hf_endpoint = HuggingFaceEndpoint(
                    repo_id=ONLINE_MODEL,
                    huggingfacehub_api_token=HF_TOKEN,
                    temperature=0.3,
                    max_new_tokens=512,
                )

                self.online_llm = ChatHuggingFace(llm=hf_endpoint)

                logger.info("ONLINE LLM READY")

            else:
                logger.warning("HF_TOKEN not found. Online model skipped.")

        except Exception:
            logger.exception("ONLINE LLM INITIALIZATION FAILED")

        # --------------------------------------------------
        # OFFLINE MODEL SETUP
        # --------------------------------------------------
        try:
            logger.info("Loading OFFLINE model (Transformers Pipeline)")

            self.offline_llm = pipeline(
                "text2text-generation",
                model=OFFLINE_MODEL,
                max_new_tokens=512
            )

            logger.info("OFFLINE LLM READY")

        except Exception:
            logger.exception("OFFLINE LLM INITIALIZATION FAILED")

    # ======================================================
    # GENERATE METHOD
    # ======================================================
    def generate(self, prompt: str) -> str:
        """
        Generate response using hybrid LLM approach.

        Flow:
        1️⃣ Try Online
        2️⃣ Fallback to Offline
        3️⃣ If both fail → return failure message
        """

        logger.info("===== LLM GENERATION STARTED =====")

        if not prompt:
            logger.error("Empty prompt received")
            return "Invalid prompt provided."

        # --------------------------------------------------
        # TRY ONLINE FIRST
        # --------------------------------------------------
        if self.online_llm:
            try:
                logger.info("Using ONLINE LLM")

                response = self.online_llm.invoke(
                    [HumanMessage(content=prompt)]
                )

                logger.info("ONLINE RESPONSE GENERATED SUCCESSFULLY")

                return f"[ONLINE RESPONSE]\n{response.content}"

            except Exception:
                logger.exception("ONLINE LLM FAILED → Switching to OFFLINE")

        # --------------------------------------------------
        # FALLBACK TO OFFLINE
        # --------------------------------------------------
        if self.offline_llm:
            try:
                logger.info("Using OFFLINE LLM")

                response = self.offline_llm(prompt)

                logger.info("OFFLINE RESPONSE GENERATED SUCCESSFULLY")

                return f"[OFFLINE RESPONSE]\n{response[0]['generated_text']}"

            except Exception:
                logger.exception("OFFLINE LLM FAILED")

        # --------------------------------------------------
        # BOTH FAILED
        # --------------------------------------------------
        logger.critical("BOTH ONLINE AND OFFLINE LLM FAILED")

        return "LLM processing failed."