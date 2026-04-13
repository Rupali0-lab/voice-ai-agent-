# Voice-to-Action AI Agent
## Architecture
1. **Audio Input:** Streamlit Mic / File Upload.
2. **STT:** Whisper-large-v3 (via Groq API) for instant transcription.
3. **Intent Engine:** Local Llama 3.2:1b (via Ollama) classifies commands.
4. **Tool Layer:** Local Python `os` and `LLM` modules for file/text tasks.
5. **Safety Layer:** Human-in-the-loop confirmation before disk writes.

## Features
- **Code Gen:** Writes and saves Python scripts locally.
- **Summarization:** Condensed text processing.
- **File Ops:** Automated file creation in `/output` sandbox.
- **General Chat:** Conversational LLM mode.
- **Memory:** Recent history tracking.

## Hardware Workaround
**The Problem:** Running local Whisper on 8GB RAM/Standard GPU caused 10s+ lag.  
**The Solution:** Offloaded STT to **Groq Cloud API**. This ensures sub-second response times while keeping the "Brain" (LLM) fully local via Ollama.

## ⚙️ Setup Instructions
1. **Install Dependencies:** `pip install -r requirements.txt`
2. **Setup LLM:** Install Ollama and run `ollama pull llama3.2:1b`.
3. **API Key:** Set `GROQ_API_KEY` in the environment or `app.py`.
4. **Launch:** `streamlit run app.py`

**Developed by:** Rupali Raj  
**College:** St. Xavier’s College, Mumbai  
