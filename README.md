# 🎙️ Alexa_SpeechRecognition

A Python-based **Voice Assistant** project that uses **Speech Recognition**, **Gemini AI**, **Text-to-Speech**, and **Web Automation** to perform tasks like playing music, fetching news, and answering user queries — all through voice commands!

---

## 🚀 Features

✅ **Voice Activation with Wake Word** – Say **“Alexa”** to activate the assistant.  
✅ **Speech Recognition** – Understands and processes your voice commands.  
✅ **Gemini AI Integration** – Uses Google’s **Gemini API** for intelligent responses.  
✅ **Text-to-Speech (TTS)** – Converts AI or system responses into natural spoken audio.  
✅ **News Updates** – Fetches top headlines using **NewsAPI**.  
✅ **Music Playback** – Opens pre-configured music links from `musicList.py`.  
✅ **Web Automation** – Opens popular websites like Google, YouTube, Facebook, etc.

---

## 🧩 Tech Stack

- **Python 3.8+**
- **Libraries Used:**
  - `speech_recognition` – For listening and recognizing speech  
  - `pyttsx3` / `gTTS` – For converting text to speech  
  - `pygame` – For playing audio files  
  - `webbrowser` – To open websites  
  - `requests` – For fetching live news  
  - `google-generativeai` – For Gemini AI integration

---

## ⚙️ Setup Instructions

### 1️⃣ Clone this repository

```bash
git clone https://github.com/yourusername/Alexa_SpeechRecognition.git
cd Alexa_SpeechRecognition
```

### 2. Install dependencies
```bash
pip install speechrecognition pyttsx3 pygame gtts requests google-generativeai
```
### 3. 💡 You may also need to install pyaudio:
```bash
pip install pyaudio
```

🗝️ API Configuration
🔹 Gemini AI API Key

Go to Google AI Studio
Create or get your Gemini API Key
Replace your key inside the code:
