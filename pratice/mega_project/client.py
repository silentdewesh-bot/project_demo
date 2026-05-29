from openai import OpenAI

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",  # Bug 2 fixed
    api_key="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",
)

completion = client.chat.completions.create(
    model="meta/llama-3.1-8b-instruct",              # Bug 3 fixed
    messages=[
        {
            "role": "system",
            "content": "You are a virtual assistant named Jarvis, skilled in general tasks like Alexa, Siri and Google."  # Bug 4 fixed
        },
        {
            "role": "user",
            "content": "who is balen of nepal?"
        }
    ]
)

print(completion.choices[0].message.content)         # Bug 5 fixed





# "news" in c.lower():
#     speak("Fetching top news for you sir")
    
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
#             print("\n===== TOP NEWS =====")
            
#             for i, article in enumerate(data["results"][:5]):
#                 headline = article["title"]
#                 print(f"{i+1}. {headline}")        
#                 speak(headline)                    
#         else:
#             speak("Could not fetch news")

#     except Exception as e:
#         print(f"Error: {e}")
#         speak("News fetch failed")
