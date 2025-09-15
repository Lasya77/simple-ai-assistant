# simple-ai-assistant

# James A.I – Personal Voice Assistant

Jarvis A.I is a Python-based personal assistant that interacts with the user via voice commands. It can open websites, tell the time, read emails from Gmail, and chat using OpenAI’s GPT model. The assistant supports speech recognition and text-to-speech for a fully interactive experience.

---

## Features

- **Voice Interaction**: Listens to user commands and responds using text-to-speech.
- **Open Websites**: Open YouTube, Google, Spotify, Wikipedia, and more via voice commands.
- **Time Announcements**: Announces the current system time.
- **Chat with OpenAI GPT-3**: Interactive AI chat with conversation memory.
- **Email Reading**: Connects to Gmail API to read the latest emails.
- **Chat Reset**: Clears chat history on command.
- **Quit Command**: Stops the assistant gracefully with a voice farewell.

---

## Prerequisites

- Python 3.10+
- Required Python packages:

```bash
pip install pyttsx3 openai speechrecognition google-api-python-client google-auth-httplib2 google-auth-oauthlib
