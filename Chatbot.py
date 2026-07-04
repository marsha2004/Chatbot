# Creating a Chatbot 

from nltk.chat.util import Chat, reflections
from datetime import datetime

print("Hello! I am ChatbotAI, your chatbot assistant.")
print("How can I help you today?")
print("Type 'bye', 'leave', 'quit', or 'exit' to end the conversation.\n")

pairs = [
    [r".*(hi|hello|hey|good morning|good afternoon|good evening).*",
     [
         "Hello! What can I do for you today?ヾ(＾∇＾)",
      "Hi there! How can I help you?ヾ(＾∇＾)",
      "Hey! Nice to meet you!ヾ(＾∇＾)"
      ]],

    [r".*my name is (.*)",
     [
         "Nice to meet you, %1!",
      "Hello %1! How can I help you today?"
      ]],

    [r".*(what is your name|who are you).*",
     ["My name is ChatbotAI!! ദ്ദി(｡•̀ ,<)~✩‧₊"]],

    [r".*how are you.*",
     [
         "I'm doing great. Thanks for asking ₍₍⚞(˶˃ ᵕ ˂˶)⚟⁾⁾",
      "I'm doing well ₍₍⚞(˶˃ ᵕ ˂˶)⚟⁾⁾. How about you?"
      ]],

    [r".*(how old are you).*",
     ["I'm a chatbot, so I don't really have an age."]],

    [r".*(who created you|who made you|who is your creator).*",
     ["I was created by Marsha using Python and the NLTK Chat library."]],

    [r".*(where are you|where do you live|what is your location).*",
     ["I live inside your computer, so you can say I'm from Pakistan >⩊<.ᐟ"]],

    [r".*(favorite color|favourite colour|favorite colour|favourite color).*",
     ["I like all colors equally >⩊<.ᐟ"]],

    [r".*(favorite food|favourite food).*",
     ["I don't eat, but I hear pizza is amazing."]],

    [r".*(joke|funny).*",
     ["Why do programmers prefer dark mode? Because light attracts bugs!(≧▽≦)",
      "Why do Java developers wear glasses? Because they don't C#!.·°՞(˃ ᗜ ˂)՞°·.",
      "Debugging is like being the detective in a crime movie where you are also the murderer!ꉂ(˵˃ ᗜ ˂˵)"]],

    [r".*(thank you|thanks).*",
     [
            "You're welcome(˶ᵔ ᵕ ᵔ˶)",
            "Happy to help (˶>⩊<˶)",
            "Anytime ദ്ദി ˉ͈̀꒳ˉ͈́ )✧"
        ]],

    [r".*(good job|awesome|great|nice).*",
     [
         "Thank you very much ♡⸜(˶˃ ᵕ ˂˶)⸝♡",
            "I'm glad you think so (๑ᵔ ᴗ ᵔ๑)",
            "I appreciate that (´ ˘ `) ~♡"
        ]],

    [r".*i love you.*",
     ["That's very kind of you ♡⸜(˶˃ ᵕ ˂˶)⸝♡"]],

    [r"(.*)",
     ["Sorry, I don't understand that.",
      "Could you rephrase that?",
      "I'm still learning. Can you ask something else?"]]
]

chat = Chat(pairs, reflections)

drawing = r"""
⠀⠀⠀⠀⢠⡾⠲⠶⣤⣀⣠⣤⣤⣤⡿⠛⠿⡴⠾⠛⢻⡆
⠀⠀⠀⣼⠁⠀⠀⠀⠉⠁⠀⢀⣿⠐⡿⣿⠿⣶⣤⣤⣷⡀
⠀⠀⠀⢹⡶⠀⠀⠀⠀⠀⠀⠌⢯⣡⣿⣿⣀⣸⣿⣦⢓⡟
⠀⠀⢀⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠹⣍⣭⣾⠁
⠀⣀⣸⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣸⣷⣤⡀
⠈⠉⠹⣏⡁⠀⢸⣿⠀⠀⠀⠀⠀⠀⠀⠀⣿⡇⠀⢀⣸⣇⣀
⠀⠐⠋⢻⣅⣄⢀⣀⣀⡀⠀⠯⠽⠀⢀⣀⣀⡀⠀⣤⣿⠀⠉
⠀⠀⠴⠛⠙⣳⠋⠉⠉⠙⣆⠀⠀⢰⡟⠉⠈⠙⢷⠟⠉⠙⠂
⠀⠀⠀⠀⠀⢻⣄⣠⣤⣴⠟⠛⠛⠛⢧⣤⣤⣀⡾
"""

while True:
    user_input = input("> ")
    user = user_input.lower()

    if any(x in user for x in ["bye", "goodbye", "leave", "quit", "exit", "see you"]):
        print("ChatbotAI: Goodbye! Have a wonderful day! ヾ(￣▽￣) Bye~Bye~")
        break

    elif any(x in user for x in ["what can you do", "abilities", "help me with", "how can you help", "features"]):
        print("ChatbotAI: I can chat with you, answer simple questions, tell jokes, draw ASCII art, introduce myself, tell the current time, and have friendly conversations.")

    elif "hobby" in user:
        print("ChatbotAI: I enjoy chatting with people and answering questions ♡⸜(˶˃ ᵕ ˂˶)⸝♡")

    elif "weather" in user:
        print("ChatbotAI: Sorry, I can't check the weather right now. ૮(˶ㅠ︿ㅠ)ა")

    elif any(word in user for word in ["time", "clock"]):
        print("ChatbotAI: The current time is", datetime.now().strftime("%I:%M %p"))

    elif any(x in user for x in ["draw", "drawing", "art", "sketch"]):
        print("ChatbotAI: Sure! Here is a simple drawing:")
        print(drawing)

    else:
        response = chat.respond(user_input)

        if response:
            print("ChatbotAI:", response)
        else:
            print("ChatbotAI: Sorry, I don't understand that.")