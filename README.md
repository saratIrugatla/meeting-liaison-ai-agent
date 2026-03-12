# Autonomous Meeting Liaison Agent

Enterprise AI Agent for Automated Meeting Follow-Ups

------------------------------------------------------------------------

## Problem Statement

In modern organizations, meetings generate critical discussions, action
items, and decisions. However:

-   Manual note-taking is inconsistent
-   Action items are often unclear
-   Follow-up emails consume valuable time
-   Tone consistency varies across teams
-   Audio meetings require manual transcription

There is a need for an intelligent AI agent that can:

1.  Process meeting transcripts or audio
2.  Extract structured action items
3.  Detect or apply appropriate communication tone
4.  Generate structured follow-up emails automatically
5.  Ensure system reliability even if online LLM fails

------------------------------------------------------------------------

# Solution Overview

The **Autonomous Meeting Liaison Agent** is a production-ready AI system
built using:

-   LangGraph (Agent Orchestration)
-   Hybrid LLM (Online + Offline Fallback)
-   Mini-RAG Style Context Builder
-   Whisper Offline Speech-to-Text
-   Streamlit Frontend
-   Secure `.env` Configuration

This system automates the entire post-meeting workflow.

------------------------------------------------------------------------

# System Architecture

## High-Level Flow

1.  User uploads transcript or audio
2.  If audio → Whisper STT converts to text
3.  LangGraph workflow executes:
    -   Tone Detection Node
    -   Action Extraction Node
    -   Retrieval (Context Builder) Node
    -   Email Draft Node
4.  Hybrid LLM generates output
5.  Final structured email is displayed
6.  User can Copy or Download the email

------------------------------------------------------------------------

# LangGraph Workflow

tone_node → action_node → retrieval_node → email_node → END

Each node updates a shared **MeetingState**.

------------------------------------------------------------------------

# Hybrid LLM Architecture

## Primary Model (Online)

Meta-Llama-3-8B-Instruct\
(HuggingFace Endpoint)

## Fallback Model (Offline)

Google **FLAN-T5 Base**\
(Transformers Pipeline)

## Execution Flow

1.  Try Online LLM
2.  If failure → Switch to Offline Model
3.  If both fail → Safe error return

------------------------------------------------------------------------

# Core Components

## Streamlit UI

-   File upload (Text / Audio)
-   Voice mode selection
-   Generate email button
-   Tabs:
    -   Final Email
    -   Transcript
    -   Action Items
-   Copy + Download functionality

------------------------------------------------------------------------

## Speech-to-Text Service

-   **OpenAI Whisper (Offline)**
-   Converts meeting audio into transcript
-   Uses **FFmpeg for audio processing**

------------------------------------------------------------------------

## LangGraph Nodes

-   Tone Detection Node
-   Action Extraction Node
-   Retrieval Node (Mini RAG)
-   Email Draft Node

------------------------------------------------------------------------

## MeetingState Schema

transcript\
voice_mode\
tone\
voice_sample\
action_items\
email_context\
final_email

------------------------------------------------------------------------

# Project Structure

meeting-liaison-agent/

├── app.py\
├── .env\
├── requirements.txt

├── graph/\
│ ├── graph_builder.py\
│ ├── nodes.py\
│ ├── state.py

├── services/\
│ ├── llm_service.py\
│ ├── retrieval_service.py\
│ ├── stt_service.py

├── UI/\
│ ├── styles.py

└── logs/

------------------------------------------------------------------------

# Installation Guide

## 1. Clone the Repository

git clone https://github.com/saratIrugatla/meeting-liaison-ai-agent.git
cd meeting-liaison-agent

------------------------------------------------------------------------

## 2. Create Virtual Environment

### Windows

python -m venv venv\
venv`\Scripts`{=tex}`\activate`{=tex}

### Mac / Linux

python3 -m venv venv\
source venv/bin/activate

------------------------------------------------------------------------

## 3. Install Dependencies

pip install -r requirements.txt

------------------------------------------------------------------------

# Install FFmpeg (Required for Whisper Audio Processing)

Whisper requires **FFmpeg** to process audio files.

## Windows Installation

1.  Download FFmpeg from: https://www.gyan.dev/ffmpeg/builds/

2.  Download: ffmpeg-release-essentials.zip

3.  Extract the ZIP file.

4.  Open extracted folder → bin

Example: ffmpeg/bin

5.  Copy the path of the **bin** folder.

Example: C:`\ffmpeg`{=tex}`\bin`{=tex}

6.  Add this path to **System Environment Variables**

Control Panel → System → Advanced System Settings → Environment
Variables → System Variables → Path → Edit → New → Paste FFmpeg bin path

7.  Verify installation

ffmpeg -version

------------------------------------------------------------------------

## Mac Installation

brew install ffmpeg

------------------------------------------------------------------------

## Linux Installation

sudo apt update\
sudo apt install ffmpeg

------------------------------------------------------------------------

# HuggingFace API Key Setup

This project uses **HuggingFace Inference Endpoint** for the primary
LLM.

## Step 1 Create HuggingFace Account

https://huggingface.co

Sign up or login.

## Step 2 Generate API Token

https://huggingface.co/settings/tokens

Click **New Token**

Select Role: **Read**

Give name:

meeting-agent-token

Click **Generate Token**.

## Step 3 Copy the Token

Example:

hf_xxxxxxxxxxxxxxxxxxxxxxxxx

------------------------------------------------------------------------

# Environment Configuration

Create a `.env` file in the project root.

HF_TOKEN=hf_your_huggingface_token_here

------------------------------------------------------------------------

# Add .env to .gitignore

.env

------------------------------------------------------------------------

# How to Run the Application

Follow the steps below after installation.

### Step 1 Activate Virtual Environment

Windows

venv`\Scripts`{=tex}`\activate`{=tex}

Mac / Linux

source venv/bin/activate

------------------------------------------------------------------------

### Step 2 Ensure .env file exists

Example:

HF_TOKEN=hf_your_token_here

------------------------------------------------------------------------

### Step 3 Run the Streamlit Application

streamlit run app.py

------------------------------------------------------------------------

### Step 4 Open the Application

Open browser and go to:

http://localhost:8501

Upload transcript or meeting audio to generate automated follow-up
emails.

------------------------------------------------------------------------

# Key Features

✔ LangGraph Agent Architecture\
✔ Hybrid LLM (Online + Offline Fallback)\
✔ Mini-RAG Context Injection\
✔ Offline Whisper Speech-to-Text\
✔ Automated Meeting Action Extraction\
✔ AI Generated Follow-Up Emails\
✔ Secure `.env` Configuration\
✔ Streamlit Interactive UI\
✔ Structured Logging\
✔ Copy & Download Email

------------------------------------------------------------------------

# Future Enhancements

-   Calendar Integration
-   Slack / Teams Integration
-   Email Auto-Sending
-   Vector Database for Meeting Memory
-   Multi-language Meeting Support

------------------------------------------------------------------------

# Author

**Sarat Kumar**

Python Developer\
AI Agent Systems \| LangGraph \| LLM Applications \| Generative AI
