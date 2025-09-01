# app.py
import streamlit as st
import speech_recognition as sr

from chatbot import SimpleChatbot

# ---------- Streamlit page setup ----------
st.set_page_config(page_title="Speech Chatbot", page_icon="🗣️", layout="centered")
st.title("🗣️ Speech-Enabled Chatbot")
st.write("Type or speak to chat. Your microphone input is transcribed locally and sent to a tiny NLTK chatbot.")

# ---------- Load corpus (from upload or local file) ----------
st.sidebar.header("Knowledge Base")
corpus_file = st.sidebar.file_uploader("Upload a .txt corpus (optional)", type=["txt"])

if corpus_file:
    corpus_text = corpus_file.read().decode("utf-8", errors="ignore")
else:
    # Fallback to bundled corpus.txt
    try:
        with open("corpus.txt", "r", encoding="utf-8") as f:
            corpus_text = f.read()
    except FileNotFoundError:
        corpus_text = "Hello! I have no corpus.txt yet. Please upload a text file in the sidebar."

# Create chatbot over the corpus
bot = SimpleChatbot(corpus_text)

# ---------- Conversation state ----------
if "history" not in st.session_state:
    st.session_state.history = []  # list of (role, text)

def render_history():
    for role, msg in st.session_state.history[-12:]:
        if role == "user":
            st.chat_message("user").write(msg)
        else:
            st.chat_message("assistant").write(msg)

# ---------- UI mode selector ----------
mode = st.radio("Choose input mode:", ["Text", "Voice (microphone)"])
render_history()

# ---------- Text mode ----------
if mode == "Text":
    prompt = st.chat_input("Type your message…")
    if prompt:
        st.session_state.history.append(("user", prompt))
        reply = bot.reply(prompt)
        st.session_state.history.append(("assistant", reply))
        st.rerun()

# ---------- Voice mode ----------
else:
    st.info("Click **Start listening** then speak clearly near your microphone. Recording stops automatically when silence is detected.")
    engine = st.selectbox("Recognition engine", ["Google Web Speech (free)"], index=0)

    if st.button("🎙️ Start listening", type="primary"):
        r = sr.Recognizer()
        try:
            with st.spinner("Listening… (grant mic permission if prompted)"):
                with sr.Microphone() as source:
                    # Helps with background noise
                    r.adjust_for_ambient_noise(source, duration=0.6)
                    audio = r.listen(source, timeout=8, phrase_time_limit=12)

                # Recognize speech
                if engine.startswith("Google"):
                    text = r.recognize_google(audio)
                else:
                    text = r.recognize_google(audio)

            st.success("Heard: " + text)
            st.session_state.history.append(("user", text))
            reply = bot.reply(text)
            st.session_state.history.append(("assistant", reply))
            st.rerun()

        except sr.WaitTimeoutError:
            st.error("No speech detected in time. Try again.")
        except sr.UnknownValueError:
            st.error("Sorry, I couldn't understand the audio.")
        except sr.RequestError as e:
            st.error(f"Recognizer request failed: {e}")
        except OSError as e:
            # Common when no default microphone is available
            st.error(f"Microphone error: {e}. Check that a mic is connected and allowed.")
