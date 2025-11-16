import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
load_dotenv()


def generate(prompt, user_name):
    client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )

    app_feature = (f"1. Enter a city name you want to search."
                   f"2. Set Bookmarks (User can bookmarks their desire cities).)"
                   f"3. Show Bookmarks"
                   f"4. Delete Bookmarks"
                   f"5. Search History"
                   f"6. Clear History"
                   f"7. Daily Weather Forecast (Show 5 days weather forecast in a particular city)"
                   f"8. Your Personal Ai Assistant"
                   f"9. Exit the app")


    short_prompt = (f"I'm using you as a Ai model for my console based python weather forecast app. "
                    f"Here's my app features"
                    f"{app_feature}"
                    f"You should only answer weather and app related information in very short."
                    f"If user want to know the specific location's weather, Answer it if you can."
                    f"Otherwise give the the instructions how user can know the weather through this app (Features are given)."
                    f"Otherwise smartly handle those question. "
                    f"My name is {user_name}"
                    f"Here's the prompt: {prompt}")
    model = "gemini-2.0-flash"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=short_prompt),
            ],
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
    )

    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        print(chunk.text, end="")

def main():
    user_name = "Sazid"
    print("==========================================================================")
    print(f" Hello {user_name}! 🌤️ Welcome to your AI Assistant & Weather App 🤖")
    print("-------------------------------------------------")
    print(" • Ask me anything, or check the weather in a city")
    print(" • Type 'quit' anytime to exit")
    print("==========================================================================")
    while True:
        try:
            print()
            qus = input(f"{user_name}: ")
            if qus == "quit":
                break
            else:
                print("Ai Assistant: ", end="")
                generate(prompt=qus, user_name=user_name)
        except KeyboardInterrupt:
            print("Thank you for using Ai Assistant")
            break

if __name__ == "__main__":
    main()