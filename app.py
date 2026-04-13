import streamlit as st
from streamlit_mic_recorder import mic_recorder
from groq import Groq
import ollama
import os

# --- 1.CONFIGURATION ---
GROQ_API_KEY = "Write API(gsk.....)"
client = Groq(api_key=GROQ_API_KEY)

st.set_page_config(page_title="Rupali Raj - AI Agent", layout="wide")
st.title("Voice-to-Action AI Agent")

# Safety Constraint
OUTPUT_DIR = "output"
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

# --- 2. SESSION STATE ---
if "history" not in st.session_state:
    st.session_state.history = []
if "generated_code" not in st.session_state:
    st.session_state.generated_code = ""

# --- 3. INTENT UNDERSTANDING (Local LLM) ---
def get_intents(text):
    prompt = f"Classify intent: create_file, write_code, summarize, chat. Text: '{text}'. Return only keywords, comma separated."
    try:
        response = ollama.generate(model="llama3.2:1b", prompt=prompt)
        raw = response['response'].lower()
        intents = []
        if "summarize" in raw: intents.append("summarize")
        if "code" in raw or "write" in raw: intents.append("write_code")
        if "file" in raw or "create" in raw: intents.append("create_file")
        return intents if intents else ["chat"]
    except:
        return ["chat"]

# --- 4. UI: SIDEBAR & INPUT ---
with st.sidebar:
    st.header("Session Memory")
    for chat in st.session_state.history[-5:]:
        st.caption(f"{chat}")

st.subheader("Input Command")
col1, col2 = st.columns(2)
audio_bytes = None

with col1:
    rec = mic_recorder(start_prompt="Record Live ", stop_prompt="Stop ⏹️", key="mic")
    if rec: audio_bytes = rec['bytes']

with col2:
    uploaded_audio = st.file_uploader("Upload Audio File", type=["wav", "mp3"])
    if uploaded_audio: audio_bytes = uploaded_audio.read()

# --- 5. EXECUTION PIPELINE ---
if audio_bytes:
    with open("temp.wav", "wb") as f:
        f.write(audio_bytes)

    try:
        # Step 1: Speech-to-Text
        with st.spinner("Transcribing..."):
            with open("temp.wav", "rb") as f:
                transcript = client.audio.transcriptions.create(
                    file=("temp.wav", f.read()),
                    model="whisper-large-v3",
                    response_format="text"
                )
        st.success(f"✅ Transcription: {transcript}")

        # Step 2: Intent Classification
        intents = get_intents(transcript)
        st.info(f"Intents: {', '.join(intents)}")

        st.divider()

        # Step 3: Tool Execution
        if "summarize" in intents:
            with st.spinner("Summarizing..."):
                res = ollama.generate(model="llama3.2:1b", prompt=f"Summarize this in one sentence: {transcript}")
                st.write("### Summary")
                st.success(res['response'])

        if "write_code" in intents:
            with st.spinner("Generating Code..."):
                res = ollama.generate(model="llama3.2:1b", prompt=f"Write ONLY Python code for: {transcript}. No talk.")
                st.session_state.generated_code = res['response']
                st.write("### Python Code")
                st.code(st.session_state.generated_code, language="python")

        if "create_file" in intents and st.session_state.generated_code:
            # Persistent Save Button
            if st.button("Confirm: Save to Output Folder"):
                file_path = os.path.join(OUTPUT_DIR, "generated_script.py")
                with open(file_path, "w") as f:
                    f.write(st.session_state.generated_code)
                st.success(f"Successfully saved to `{file_path}`")

        if intents == ["chat"]:
            res = ollama.generate(model="llama3.2:1b", prompt=transcript)
            st.write(res['response'])

        # Update History
        if transcript not in st.session_state.history:
            st.session_state.history.append(transcript)

    except Exception as e:
        st.error(f"Execution Error: {e}")
