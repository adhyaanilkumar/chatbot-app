import openai
import dotenv
import os

dotenv.load_dotenv()
client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
conversation_history = [{"role": "system", "content": "You are a helpful assistant."}]

def chat(user_input):
    conversation_history.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(model="gpt-4o-mini", messages=conversation_history, temperature=0.7)
    conversation_history.append({"role": "assistant", "content": response.choices[0].message.content})
    return response.choices[0].message.content

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        response = chat(user_input)
        print("Bot: ", response)
