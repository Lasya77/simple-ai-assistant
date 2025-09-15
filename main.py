import os
import pyttsx3
import datetime
import webbrowser
import openai
import random
import speech_recognition as sr
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle  # To save Gmail API credentials
from config import apikey

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Chat string for OpenAI
chatStr = ""

# Scopes for Gmail API
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

# Text-to-speech function
def say(text):
    engine.say(text)
    engine.runAndWait()

# Gmail API function to read the latest emails
def get_latest_emails(max_results=5):
    creds = None
    # Check if we have previously saved credentials
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)

    # Authenticate if credentials are not available or invalid
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)

        # Save credentials for future use
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)

    try:
        # Build the Gmail API service
        service = build('gmail', 'v1', credentials=creds)

        # Fetch the latest emails
        results = service.users().messages().list(userId='me', maxResults=max_results).execute()
        messages = results.get('messages', [])

        if not messages:
            say("You have no new emails.")
            return []

        emails = []
        for msg in messages:
            msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
            payload = msg_data.get('payload', {})
            headers = payload.get('headers', [])
            subject = next((header['value'] for header in headers if header['name'] == 'Subject'), "No Subject")
            sender = next((header['value'] for header in headers if header['name'] == 'From'), "Unknown Sender")
            snippet = msg_data.get('snippet', "")

            email_info = f"From: {sender}, Subject: {subject}, Snippet: {snippet}"
            emails.append(email_info)

        return emails

    except Exception as e:
        print(f"An error occurred: {e}")
        say("Sorry, I couldn't fetch your emails.")
        return []

# Chat with OpenAI
def chat(query):
    global chatStr
    openai.api_key = apikey
    chatStr += f"User: {query}\nJarvis: "
    try:
        response = openai.Completion.create(
            model="text-davinci-003",
            prompt=chatStr,
            temperature=0.7,
            max_tokens=256,
            top_p=1,
            frequency_penalty=0,
            presence_penalty=0
        )
        reply = response["choices"][0]["text"].strip()
        say(reply)
        chatStr += f"{reply}\n"
        return reply
    except Exception as e:
        print("Error communicating with OpenAI:", e)
        say("Sorry, I encountered an error.")
        return "Error occurred."

# Speech recognition function
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(f"User said: {query}")
            return query
        except Exception as e:
            print("Error recognizing speech:", e)
            say("Sorry, I couldn't understand that.")
            return "Error occurred."

# Main program
if __name__ == '__main__':
    print('Welcome to Jarvis A.I')
    say("Welcome to Jarvis A.I")
    while True:
        query = takeCommand().lower()

        if "open youtube" in query:
            say("Opening YouTube...")
            webbrowser.open("https://www.youtube.com")


        elif "open google" in query:
            say("Opening Google...")
            webbrowser.open("https://www.google.com")

        elif "open spotify" in query:
            say("Opening spotify...")
            webbrowser.open("https://open.spotify.com/user/31cv67jqmi6fo3fpxz2ynqbe6ume?si=ba478ad569d44e73")

        elif "open wikipedia" in query:
            say("Opening Wikipedia...")
            webbrowser.open("https://www.wikipedia.com")

        elif "what is the time" in query:
            now = datetime.datetime.now()
            time = now.strftime("%H:%M")
            say(f"The time is {time}")

        elif "reset chat" in query:
            chatStr = ""
            say("Chat history has been reset.")

        elif "jarvis quit" in query:
            say("Goodbye!")
            exit()

        elif "read my emails" in query:
            say("Checking your emails...")
            emails = get_latest_emails()
            if emails:
                for email in emails:
                    say(email)

        else:
            chat(query)
