# Speech‑Enabled Chatbot (Streamlit + SpeechRecognition)


This app combines a simple NLTK TF‑IDF chatbot with microphone speech‑to‑text using the SpeechRecognition library. It runs locally via Streamlit.


## Run
```bash
pip install -r requirements.txt
streamlit run app.py

## ❓ FAQ

**Q1: How do I run the project?**  
A1: Install the requirements, then run:
```bash
streamlit run app.py


This opens the app at `http://localhost:8501`.

---

**Q2: Do I need internet?**  
A2: Not for Text mode. Voice transcription (Google Speech Recognition) needs internet.

---

**Q3: How do I change what the bot knows?**  
A3: Edit `corpus.txt` or upload a `.txt` file from the left sidebar while the app is running.

---

**Q4: My microphone isn’t working—what should I check?**  
A4: Ensure your mic is connected and set as the default input in Windows settings, and allow microphone access when prompted. If issues persist, use **Text** mode.

---

**Q5: What Python version is recommended?**  
A5: Python 3.9 or higher.
