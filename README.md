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

🗝️ API Configuration
🔹 Gemini AI API Key

1. Create or get your Gemini API Key.
2. Replace your key inside the code:
  ```bash
genai.configure(api_key="YOUR_GEMINI_API_KEY")
```
🔹 NewsAPI Key

1. Visit https://newsapi.org/ and create an account.
2. Get your API key.
3. Replace the key in the code:
   ```bash
   newsapi = "YOUR_NEWS_API_KEY"
   ```

🎵 Music List Setup

Create a file named musicList.py in the same directory:
```bash
music = {
    "believer": "https://www.youtube.com/watch?v=7wtfhZwyrcc",
    "shapeofyou": "https://www.youtube.com/watch?v=JGwWNGJdvx8"
}
```
🗣️ How to Use

Run the program:
```bash
python main.py
```
2. Wait for it to say “Initializing Alexa...”

3. Say “Alexa” to wake it up.

4. Give your command, such as:

“Open Google”

“Play believer”

“Tell me the news”

“Who is Albert Einstein?”

“Open YouTube”
