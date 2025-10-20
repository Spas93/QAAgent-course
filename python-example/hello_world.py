from openai import OpenAI

# Initialize the client
client = OpenAI()

def hello_world():
    # Create a chat completion
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": "Say Hello World!"}
        ]
    )
    print(completion.choices[0].message.content)

if __name__ == "__main__":
    hello_world()