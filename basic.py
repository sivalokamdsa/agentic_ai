from anthropic import Anthropic
from dotenv import load_dotenv
load_dotenv()


client = Anthropic()  # reads ANTHROPIC_API_KEY automatically
user_input = input("Enter the query: ")

message = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": user_input}
    ],
)

reply = ""
for block in message.content:
    if block.type == "text":
        reply += block.text

print(reply)

# reply = "".join(
#     block.text for block in message.content if block.type == "text")
# print(reply)
