# import webbrowser
# import pyttsx3
# import speech_recognition as sr
# from openai import OpenAI
# import requests
# from datetime import date

# def speak(text):
#     try:
#         engine = pyttsx3.init()
#         engine.setProperty("rate", 150)
#         engine.setProperty("volume", 1.0)
#         print(f"Jarvis: {text}")
#         engine.say(text)
#         engine.runAndWait()
#         engine.stop()
#     except Exception as e:
#         print(f"Speak error: {e}")

# def get_current_info(query):
#     try:
#         client = OpenAI(
#             base_url="https://integrate.api.nvidia.com/v1",
#             api_key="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",
#         )

#         today = date.today().strftime("%B %d, %Y")

#         completion = client.chat.completions.create(
#             model="meta/llama-3.1-8b-instruct",
#             messages=[
#                 {
#                     "role": "system",
#                     "content": f"""You are Jarvis, a smart virtual assistant like Alexa and Siri.
# Today's date is {today}.
# When asked about current leaders, prime ministers, presidents or any recent events:
# - Give your best answer based on available knowledge
# - Do NOT say knowledge cutoff
# - Do NOT say you cannot answer
# - Give a direct confident answer
# - Keep answers short and clear
# - If unsure, give the most recent information you know"""
#                 },
#                 {
#                     "role": "user",
#                     "content": query
#                 }
#             ]
#         )
#         return completion.choices[0].message.content

#     except Exception as e:
#         return f"Sorry, I could not process that. Error: {e}"

# def fetch_news():
#     try:
#         r = requests.get(
#             "https://newsdata.io/api/1/latest",
#             params={
#                 "apikey": "pub_f3039b2864bb4e96bff0716c15899003",
#                 "language": "en",
#                 "q": "top world news"
#             }
#         )
#         data = r.json()

#         if data["status"] == "success":
#             headlines = []
#             for article in data["results"][:10]:
#                 if article["title"]:
#                     headlines.append(article["title"])
#             return headlines
#         else:
#             return ["Could not fetch news right now"]

#     except Exception as e:
#         print(f"News fetch error: {e}")
#         return ["News fetch failed"]

# def read_news():
#     speak("Sure sir, fetching top world news for you right now")
#     headlines = fetch_news()

#     speak(f"Here are the top {len(headlines)} world news headlines")
#     print("\n========== TOP WORLD NEWS ==========")

#     for i, headline in enumerate(headlines):
#         print(f"{i+1}. {headline}")
#         speak(f"News number {i+1}")      
#         speak(headline)                  

#     speak("That is all the top world news for now sir")
#     print("=====================================\n")

# def processcommand(c):
#     if "open google" in c.lower():
#         speak("Opening Google")
#         webbrowser.open("https://www.google.com")

#     elif "open youtube" in c.lower():
#         speak("Opening YouTube")
#         webbrowser.open("https://www.youtube.com")

#     elif "open facebook" in c.lower():
#         speak("Opening Facebook")
#         webbrowser.open("https://www.facebook.com")

#     elif "open instagram" in c.lower():
#         speak("Opening Instagram")
#         webbrowser.open("https://www.instagram.com")

#     elif "open linkedin" in c.lower():
#         speak("Opening LinkedIn")
#         webbrowser.open("https://www.linkedin.com")

#     elif c.lower().startswith("play"):
#         song = c.lower().split(" ")[1]
#         speak(f"Playing {song}")
#         webbrowser.open(
#             f"https://www.youtube.com/results?search_query={song}"
#         )

#     elif "news" in c.lower():
#         read_news()

#     else:
#         speak("Let me find that for you")
#         output = get_current_info(c)
#         speak(output)

# if __name__ == "__main__":
#     speak("Initializing Jarvis")
#     try:
#         while True:
#             r = sr.Recognizer()
#             print("Recognizing....")
#             try:
#                 with sr.Microphone() as source:
#                     print("Listening....")
#                     audio = r.listen(
#                         source,
#                         timeout=2,
#                         phrase_time_limit=5
#                     )

#                 word = r.recognize_google(audio)
#                 print(f"Heard: {word}")

#                 if word.lower() == "jarvis":
#                     speak("Yes sir, how can I help?")
#                     with sr.Microphone() as source:
#                         print("Jarvis activated.....")
#                         audio = r.listen(
#                             source,
#                             timeout=5,
#                             phrase_time_limit=10
#                         )
#                         command = r.recognize_google(audio)
#                         print(f"You said: {command}")
#                         processcommand(command)

#             except sr.WaitTimeoutError:
#                 print("Still listening...")

#             except sr.UnknownValueError:
#                 print("Could not understand, please repeat")

#             except sr.RequestError as e:
#                 print(f"API error: {e}")

#             except Exception as e:
#                 print(f"Error: {e}")

#     except KeyboardInterrupt:
#         print("\nJarvis shutting down. Goodbye!")
#         speak("Goodbye sir!")

import webbrowser
import pyttsx3
import speech_recognition as sr
import musiclibary 
from openai import OpenAI
import requests

recognizer = sr.Recognizer()                # fixed spelling
engine = pyttsx3.init()  
newsaip_key ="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"                   # fixed spelling

def speak(text):
    engine.say(text)                        # fixed spelling
    engine.runAndWait()                     # fixed spelling

def aiprocess(command):                     # command parameter
    client = OpenAI(
        base_url="https://integrate.api.nvidia.com/v1",
        api_key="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",
    )

    completion = client.chat.completions.create(
        model="meta/llama-3.1-8b-instruct",
        messages=[
            {
                "role": "system",
                "content": "You are a virtual assistant named Jarvis, skilled in general tasks like Alexa, Siri and Google."
            },
            {
                "role": "user",
                "content": command           # Bug 1 fixed — use command
            }
        ]
    )
    return completion.choices[0].message.content

def fetch_news():
    try:
        r = requests.get(
            "https://newsdata.io/api/1/latest",
            params={
                "apikey": "pub_f3039b2864bb4e96bff0716c15899003",
                "language": "en",
                "q": "top world news"
            }
        )
        data = r.json()

        if data["status"] == "success":
            headlines = []
            for article in data["results"][:10]:
                if article["title"]:
                    headlines.append(article["title"])
            return headlines
        else:
            return ["Could not fetch news right now"]

    except Exception as e:
        print(f"News Error: {e}")
        return ["News fetch failed"]

def read_news():
    speak("Sure sir, fetching top world news for you right now")
    headlines = fetch_news()
    speak(f"Here are the top {len(headlines)} world news headlines")
    print("\n========== TOP WORLD NEWS ==========")
    for i, headline in enumerate(headlines):
        print(f"{i+1}. {headline}")
        speak(f"News {i+1}. {headline}")
    speak("That is all the top news for now sir")
    print("=====================================\n")



def processcommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://www.google.com")
    elif "open youtube" in c.lower():        # Bug 2 fixed — space added
        webbrowser.open("https://www.youtube.com")
    elif "open facebook" in c.lower():       # Bug 2 fixed
        webbrowser.open("https://www.facebook.com")
    elif "open instagram" in c.lower():      # Bug 2 fixed
        webbrowser.open("https://www.instagram.com")
    elif "open linkedin" in c.lower():       # Bug 4 fixed — correct spelling
        webbrowser.open("https://www.linkedin.com")
    elif c.lower().startswith("play"):      
        song = c.lower().split(" ")[1]
        link = musiclibary.music[song]
        webbrowser.open(link)

    elif "news" in c.lower():
        read_news()

    else:
        output = aiprocess(c)
        speak(output)

    

if __name__ == "__main__":
    speak("Initializing Jarvis....")         # Bug 8 fixed — spelling
    while True:
        r = sr.Recognizer()
        print("Recognizing....")             # fixed spelling
        try:
            with sr.Microphone() as source:
                print("Listening....")
                # listening for wake word
                audio = r.listen(           # Bug 5 fixed — inside with block
                    source,
                    timeout=2,
                    phrase_time_limit=5     # Bug 9 fixed — 5 sec
                )

            word = r.recognize_google(audio) # Bug 6 fixed — r.recognize_google

            if word.lower() == "jarvis":
                speak("Yes, how can I help?")
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis activated.....")  # fixed spelling
                    audio = r.listen(source,
                                     timeout=5,
                                     phrase_time_limit=10)
                    command = r.recognize_google(audio) 
                    processcommand(command)          

        except Exception as e:
            print("Error: {0}".format(e))
        except KeyboardInterrupt:
            print("\nJarvis shutting down. Goodbye!")
            speak("Goodbye!")